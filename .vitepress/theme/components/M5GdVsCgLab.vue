<script setup lang="ts">
import { ref, computed } from 'vue'

const kappa = ref(10)
const angleDeg = ref(25)
const startAngleDeg = ref(152)
const maxSteps = ref(8)
const showRichardson = ref(true)

type Vec2 = [number, number]

function dot(u: Vec2, v: Vec2) {
  return u[0] * v[0] + u[1] * v[1]
}

const sim = computed(() => {
  const th = (angleDeg.value * Math.PI) / 180
  const c = Math.cos(th)
  const s = Math.sin(th)
  const l1 = 1.0
  const l2 = kappa.value

  // A = R diag(l1, l2) R^T
  const a00 = l1 * c * c + l2 * s * s
  const a01 = (l1 - l2) * c * s
  const a11 = l1 * s * s + l2 * c * c

  const matVec = (v: Vec2): Vec2 => [a00 * v[0] + a01 * v[1], a01 * v[0] + a11 * v[1]]
  const aNorm = (v: Vec2) => {
    const Av = matVec(v)
    return Math.sqrt(Math.max(0, dot(v, Av)))
  }

  // Starting point on a fixed energy contour so it always fits cleanly inside SVG
  const phi = (startAngleDeg.value * Math.PI) / 180
  const targetEnergy = 5.0 // 0.5 * x^T A x = 5 => x^T A x = 10
  const rx0 = Math.sqrt((2 * targetEnergy) / l1)
  const ry0 = Math.sqrt((2 * targetEnergy) / l2)
  const local0: Vec2 = [rx0 * Math.cos(phi), ry0 * Math.sin(phi)]
  const x0: Vec2 = [c * local0[0] - s * local0[1], s * local0[0] + c * local0[1]]

  // 1. Optimal fixed-step Richardson: alpha* = 2 / (l1 + l2)
  const alphaRich = 2 / (l1 + l2)
  const richPts: Vec2[] = [x0]
  let xr: Vec2 = [x0[0], x0[1]]
  for (let k = 0; k < 12; k++) {
    const g = matVec(xr)
    xr = [xr[0] - alphaRich * g[0], xr[1] - alphaRich * g[1]]
    richPts.push(xr)
  }

  // 2. Exact Steepest Descent: alpha_k = (g^T g) / (g^T A g)
  const sdPts: Vec2[] = [x0]
  let xs: Vec2 = [x0[0], x0[1]]
  for (let k = 0; k < 12; k++) {
    const g = matVec(xs)
    const Ag = matVec(g)
    const denom = dot(g, Ag)
    if (denom < 1e-12) {
      sdPts.push(xs)
      continue
    }
    const alpha = dot(g, g) / denom
    xs = [xs[0] - alpha * g[0], xs[1] - alpha * g[1]]
    sdPts.push(xs)
  }

  // 3. Conjugate Gradient (converges in <= 2 steps in R^2!)
  const cgPts: Vec2[] = [x0]
  const cgDirs: Vec2[] = []
  let xc: Vec2 = [x0[0], x0[1]]
  let r: Vec2 = [-matVec(xc)[0], -matVec(xc)[1]]
  let d: Vec2 = [r[0], r[1]]
  for (let k = 0; k < 2; k++) {
    const Ad = matVec(d)
    const denom = dot(d, Ad)
    if (denom < 1e-12) {
      cgPts.push(xc)
      break
    }
    cgDirs.push([d[0], d[1]])
    const alpha = dot(r, r) / denom
    xc = [xc[0] + alpha * d[0], xc[1] + alpha * d[1]]
    const rNew: Vec2 = [r[0] - alpha * Ad[0], r[1] - alpha * Ad[1]]
    const beta = dot(rNew, rNew) / Math.max(dot(r, r), 1e-15)
    d = [rNew[0] + beta * d[0], rNew[1] + beta * d[1]]
    r = rNew
    cgPts.push(xc)
  }

  // Verify A-conjugacy d0^T A d1
  let conjugacy = 0
  if (cgDirs.length >= 2) {
    const Ad1 = matVec(cgDirs[1])
    conjugacy = Math.abs(dot(cgDirs[0], Ad1)) / (aNorm(cgDirs[0]) * aNorm(cgDirs[1]) + 1e-12)
  }

  // Contours
  const levels = [0.25, 0.9, 2.0, 3.4, 5.0]
  const contours = levels.map((lv) => {
    const rx = Math.sqrt((2 * lv) / l1)
    const ry = Math.sqrt((2 * lv) / l2)
    const pts: string[] = []
    for (let i = 0; i <= 96; i++) {
      const t = (i / 96) * 2 * Math.PI
      const lx = rx * Math.cos(t)
      const ly = ry * Math.sin(t)
      const wx = c * lx - s * ly
      const wy = s * lx + c * ly
      pts.push(`${toX(wx).toFixed(1)},${toY(wy).toFixed(1)}`)
    }
    return pts.join(' ')
  })

  const kShow = maxSteps.value
  const richErr = aNorm(richPts[Math.min(kShow, richPts.length - 1)])
  const sdErr = aNorm(sdPts[Math.min(kShow, sdPts.length - 1)])
  const cgErr = aNorm(cgPts[Math.min(kShow, cgPts.length - 1)])

  const rhoRich = (l2 - l1) / (l2 + l1)
  const rhoCg = (Math.sqrt(l2) - Math.sqrt(l1)) / (Math.sqrt(l2) + Math.sqrt(l1))

  return {
    richPts: richPts.slice(0, kShow + 1),
    sdPts: sdPts.slice(0, kShow + 1),
    cgPts: cgPts.slice(0, Math.min(kShow + 1, cgPts.length)),
    contours,
    richErr,
    sdErr,
    cgErr,
    conjugacy,
    rhoRich,
    rhoCg,
    initErr: aNorm(x0),
  }
})

// Map math coordinates [-3.8, 3.8] x [-2.5, 2.5] to SVG 580 x 320
function toX(x: number) {
  return 290 + x * 72
}
function toY(y: number) {
  return 160 - y * 60
}

function polyStr(pts: Vec2[]) {
  return pts.map((p) => `${toX(p[0]).toFixed(1)},${toY(p[1]).toFixed(1)}`).join(' ')
}
</script>

<template>
  <Widget title="2D 椭球山谷实验室：Richardson / 最速下降锯齿 vs 共轭梯度 2 步直达">
    <p class="widget-note">
      拖动条件数 κ = λ₂/λ₁ 把等高线拉成狭长峡谷：观察最速下降法（橙红）如何因相邻步欧氏正交 (gₖ₊₁ ⊥ gₖ) 而反复撞壁锯齿，而共轭梯度法（翡翠绿）仅用第 1 步与第 2 步 A-共轭方向 d₁ᵀAd₀ = 0 就精准命中谷底 x*！
    </p>

    <div class="ctrl">
      <label>
        条件数 κ = {{ kappa }}
        <input type="range" min="1" max="25" step="1" v-model.number="kappa" style="width:120px">
      </label>
      <label>
        椭圆倾角 {{ angleDeg }}°
        <input type="range" min="0" max="75" step="5" v-model.number="angleDeg" style="width:110px">
      </label>
      <label>
        起点方位 {{ startAngleDeg }}°
        <input type="range" min="0" max="355" step="5" v-model.number="startAngleDeg" style="width:110px">
      </label>
      <label>
        迭代步数 k = {{ maxSteps }}
        <input type="range" min="0" max="12" step="1" v-model.number="maxSteps" style="width:105px">
      </label>
      <label style="cursor:pointer;">
        <input type="checkbox" v-model="showRichardson"> 显示最优 Richardson
      </label>
    </div>

    <svg viewBox="0 0 580 320" style="width:100%; background:var(--vp-c-bg); border:1px solid var(--line); border-radius:10px;">
      <!-- Axes -->
      <line x1="20" y1="160" x2="560" y2="160" style="stroke:var(--line-2); stroke-width:1.2;" />
      <line x1="290" y1="16" x2="290" y2="304" style="stroke:var(--line-2); stroke-width:1.2;" />

      <!-- Elliptical level sets -->
      <polyline
        v-for="(pts, i) in sim.contours"
        :key="'c'+i"
        :points="pts"
        fill="none"
        :style="{ stroke: 'var(--prin)', strokeWidth: i === 4 ? 1.5 : 1.1, strokeOpacity: 0.25 + i * 0.08 }"
      />

      <!-- Richardson trajectory -->
      <g v-if="showRichardson">
        <polyline
          :points="polyStr(sim.richPts)"
          fill="none"
          stroke-dasharray="5,4"
          style="stroke:var(--exam); stroke-width:2; stroke-opacity:0.8;"
        />
        <circle
          v-for="(p, i) in sim.richPts.slice(1)"
          :key="'r'+i"
          :cx="toX(p[0])"
          :cy="toY(p[1])"
          r="3.2"
          style="fill:var(--exam);"
        />
      </g>

      <!-- Steepest Descent trajectory -->
      <polyline
        :points="polyStr(sim.sdPts)"
        fill="none"
        style="stroke:var(--accent); stroke-width:2.5;"
      />
      <circle
        v-for="(p, i) in sim.sdPts.slice(1)"
        :key="'s'+i"
        :cx="toX(p[0])"
        :cy="toY(p[1])"
        r="4"
        style="fill:var(--accent); stroke:var(--paper); stroke-width:1.2;"
      />

      <!-- Conjugate Gradient trajectory (2 steps!) -->
      <polyline
        :points="polyStr(sim.cgPts)"
        fill="none"
        style="stroke:var(--ex); stroke-width:3.4;"
      />
      <circle
        v-for="(p, i) in sim.cgPts.slice(1)"
        :key="'cg'+i"
        :cx="toX(p[0])"
        :cy="toY(p[1])"
        r="5.2"
        style="fill:var(--ex); stroke:var(--paper); stroke-width:1.8;"
      />

      <!-- x0 and x* -->
      <circle :cx="toX(sim.sdPts[0][0])" :cy="toY(sim.sdPts[0][1])" r="6" style="fill:var(--ink); stroke:var(--paper); stroke-width:2;" />
      <text :x="toX(sim.sdPts[0][0]) - 10" :y="toY(sim.sdPts[0][1]) - 10" font-size="12" font-weight="700" style="fill:var(--ink);">x₀</text>

      <circle :cx="toX(0)" :cy="toY(0)" r="6" style="fill:var(--ex); stroke:var(--paper); stroke-width:2;" />
      <text :x="toX(0) + 10" :y="toY(0) + 16" font-size="12.5" font-weight="700" style="fill:var(--ex);">x*</text>

      <!-- Legend inside SVG top-left -->
      <g transform="translate(14, 18)">
        <rect x="0" y="0" width="215" height="66" rx="8" style="fill:var(--paper); fill-opacity:0.9; stroke:var(--line); stroke-width:1;" />
        <line x1="10" y1="16" x2="32" y2="16" style="stroke:var(--ex); stroke-width:3.2;" />
        <text x="40" y="20" font-size="11.5" font-weight="700" style="fill:var(--ex);">共轭梯度 CG（2 步直达）</text>
        <line x1="10" y1="35" x2="32" y2="35" style="stroke:var(--accent); stroke-width:2.5;" />
        <text x="40" y="39" font-size="11.5" font-weight="600" style="fill:var(--accent);">精确最速下降 SD（锯齿）</text>
        <line x1="10" y1="53" x2="32" y2="53" stroke-dasharray="4,3" style="stroke:var(--exam); stroke-width:2;" />
        <text x="40" y="57" font-size="11.5" style="fill:var(--exam);">最优 Richardson（固定步长）</text>
      </g>
    </svg>

    <div class="stats">
      <div class="stat">
        <b class="ok-c">{{ sim.cgErr.toFixed(4) }}</b>
        <span>CG 第 {{ Math.min(maxSteps, 2) }} 步 ‖x−x*‖_A</span>
      </div>
      <div class="stat">
        <b class="bad-c">{{ sim.sdErr.toFixed(4) }}</b>
        <span>最速下降第 {{ maxSteps }} 步 ‖x−x*‖_A</span>
      </div>
      <div class="stat" v-if="showRichardson">
        <b style="color:var(--exam)">{{ sim.richErr.toFixed(4) }}</b>
        <span>Richardson 第 {{ maxSteps }} 步</span>
      </div>
      <div class="stat">
        <b>{{ sim.rhoRich.toFixed(3) }} vs {{ sim.rhoCg.toFixed(3) }}</b>
        <span>理论收缩率 (κ−1)/(κ+1) vs (√κ−1)/(√κ+1)</span>
      </div>
      <div class="stat">
        <b class="ok-c">{{ sim.conjugacy.toExponential(1) }}</b>
        <span>归一化共轭检验 |d₀ᵀAd₁|</span>
      </div>
    </div>
  </Widget>
</template>
