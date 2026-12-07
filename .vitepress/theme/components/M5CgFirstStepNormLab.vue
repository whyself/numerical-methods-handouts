<script setup lang="ts">
import { ref, computed } from 'vue'

type PresetKey = 'ill' | 'rotated' | 'eigen'

const preset = ref<PresetKey>('ill')
const alphaSlider = ref(0.32)

interface CaseDef {
  label: string
  // 2x2 SPD matrix A = [[a00, a01], [a01, a11]]
  A: [[number, number], [number, number]]
  // True solution x* (unknown to the algorithm!)
  xStar: [number, number]
  alphaMin: number
  alphaMax: number
  note: string
}

const cases: Record<PresetKey, CaseDef> = {
  ill: {
    label: '病态对角矩阵 A = diag(1, 9)',
    A: [
      [1, 0],
      [0, 9],
    ],
    xStar: [2.4, 0.55],
    alphaMin: -0.05,
    alphaMax: 1.05,
    note: 'A-范数把纵轴拉伸了 √9 = 3 倍！因此沿射线 span{b} 最小化 ‖αb−x*‖_A 时，最优步长 α_A 明显偏小，以避免在陡峭方向产生巨大能量误差；而 2-范数垂足 α₂ 则更偏向平缓方向。',
  },
  rotated: {
    label: '非对角 SPD 矩阵（倾斜椭球）',
    A: [
      [5, 3],
      [3, 4],
    ],
    xStar: [1.8, -0.9],
    alphaMin: -0.05,
    alphaMax: 0.75,
    note: '即使 A 非对角，只要对称正定，A-范数最优解仍是闭式 α_A = (bᵀb)/(bᵀAb)——完全不需要知道 x*！而 2-范数最优解 α₂ = (bᵀx*)/(bᵀb) 必须提前知道未知真解 x*。',
  },
  eigen: {
    label: '特例：b 是 A 的特征向量',
    A: [
      [2, 0],
      [0, 8],
    ],
    xStar: [2.2, 0.0],
    alphaMin: -0.05,
    alphaMax: 1.0,
    note: '当 b 恰好是 A 的特征向量（此处 x* = (2.2, 0)ᵀ 沿第一主轴）时，x* 本身就落在 span{b} 上！两种范数的最优步长恰好重合，α_A = α₂ = 1/λ₁ = 0.5，一步即达真解。',
  },
}

const cur = computed(() => cases[preset.value])

function mv(A: [[number, number], [number, number]], v: [number, number]): [number, number] {
  return [A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1]]
}

function dot(u: [number, number], v: [number, number]) {
  return u[0] * v[0] + u[1] * v[1]
}

const calc = computed(() => {
  const { A, xStar } = cur.value
  const b = mv(A, xStar)
  const bb = dot(b, b)
  const Ab = mv(A, b)
  const bAb = dot(b, Ab)
  const bx = dot(b, xStar)

  const alphaA = bb / bAb
  const alpha2 = bx / bb

  const xA: [number, number] = [alphaA * b[0], alphaA * b[1]]
  const x2: [number, number] = [alpha2 * b[0], alpha2 * b[1]]
  const xCur: [number, number] = [alphaSlider.value * b[0], alphaSlider.value * b[1]]

  const errA = (v: [number, number]) => {
    const d: [number, number] = [v[0] - xStar[0], v[1] - xStar[1]]
    return Math.sqrt(Math.max(0, dot(d, mv(A, d))))
  }
  const err2 = (v: [number, number]) => {
    const d: [number, number] = [v[0] - xStar[0], v[1] - xStar[1]]
    return Math.sqrt(dot(d, d))
  }

  // Curves over [alphaMin, alphaMax]
  const N = 80
  const { alphaMin, alphaMax } = cur.value
  const samplesA: { a: number; y: number }[] = []
  const samples2: { a: number; y: number }[] = []
  let maxYA = 1e-6
  let maxY2 = 1e-6
  for (let i = 0; i <= N; i++) {
    const a = alphaMin + (i / N) * (alphaMax - alphaMin)
    const pt: [number, number] = [a * b[0], a * b[1]]
    const yA = errA(pt) ** 2
    const y2 = err2(pt) ** 2
    samplesA.push({ a, y: yA })
    samples2.push({ a, y: y2 })
    if (yA > maxYA) maxYA = yA
    if (y2 > maxY2) maxY2 = y2
  }

  // Build A-norm ellipse centered at xStar passing through xA (tangent to span{b}!)
  const dA: [number, number] = [xA[0] - xStar[0], xA[1] - xStar[1]]
  const radA2 = dot(dA, mv(A, dA))
  // Eigen-decomposition of 2x2 symmetric A for ellipse drawing
  const tr = A[0][0] + A[1][1]
  const det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
  const disc = Math.sqrt(Math.max(0, (tr * tr) / 4 - det))
  const lam1 = tr / 2 - disc
  const lam2 = tr / 2 + disc
  const theta = Math.abs(A[0][1]) < 1e-12 ? (A[0][0] <= A[1][1] ? 0 : Math.PI / 2) : Math.atan2(lam1 - A[0][0], A[0][1])

  const ellPts: [number, number][] = []
  if (radA2 > 1e-8) {
    const r1 = Math.sqrt(radA2 / lam1)
    const r2 = Math.sqrt(radA2 / lam2)
    for (let i = 0; i <= 72; i++) {
      const t = (i / 72) * 2 * Math.PI
      const lx = r1 * Math.cos(t)
      const ly = r2 * Math.sin(t)
      ellPts.push([
        xStar[0] + lx * Math.cos(theta) - ly * Math.sin(theta),
        xStar[1] + lx * Math.sin(theta) + ly * Math.cos(theta),
      ])
    }
  }

  // 2-norm circle centered at xStar passing through x2 (tangent to span{b}!)
  const rad2 = err2(x2)
  const cirPts: [number, number][] = []
  if (rad2 > 1e-5) {
    for (let i = 0; i <= 72; i++) {
      const t = (i / 72) * 2 * Math.PI
      cirPts.push([xStar[0] + rad2 * Math.cos(t), xStar[1] + rad2 * Math.sin(t)])
    }
  }

  return {
    b,
    alphaA,
    alpha2,
    xA,
    x2,
    xCur,
    curErrA: errA(xCur),
    curErr2: err2(xCur),
    minErrA: errA(xA),
    minErr2: err2(x2),
    samplesA,
    samples2,
    maxYA,
    maxY2,
    ellPts,
    cirPts,
  }
})

function setPreset(k: PresetKey) {
  preset.value = k
  const c = cases[k]
  const b = mv(c.A, c.xStar)
  alphaSlider.value = Number((dot(b, b) / dot(b, mv(c.A, b))).toFixed(3))
}

// Geometry panel mapping: show origin, xStar, xA, x2 nicely
const geoScale = computed(() => {
  const { xStar } = cur.value
  const { xA, x2 } = calc.value
  const xs = [0, xStar[0], xA[0], x2[0]]
  const ys = [0, xStar[1], xA[1], x2[1]]
  const minX = Math.min(...xs) - 1.1
  const maxX = Math.max(...xs) + 1.1
  const minY = Math.min(...ys) - 1.1
  const maxY = Math.max(...ys) + 1.1
  const span = Math.max(maxX - minX, maxY - minY, 3.0)
  const cx = (minX + maxX) / 2
  const cy = (minY + maxY) / 2
  return { cx, cy, s: 210 / span }
})

function gx(x: number) {
  return 135 + (x - geoScale.value.cx) * geoScale.value.s
}
function gy(y: number) {
  return 135 - (y - geoScale.value.cy) * geoScale.value.s
}

function ptsToPoly(pts: [number, number][]) {
  return pts.map((p) => `${gx(p[0]).toFixed(1)},${gy(p[1]).toFixed(1)}`).join(' ')
}

// Curve panel mapping (270 x 250)
function cxMap(a: number) {
  const { alphaMin, alphaMax } = cur.value
  return 32 + ((a - alphaMin) / (alphaMax - alphaMin)) * 224
}
function cyMap(yNorm: number) {
  return 214 - Math.min(1, yNorm) * 176
}
</script>

<template>
  <Widget title="共轭梯度第一步实验室（HW5 问题 #2：A-范数 vs 2-范数最优投影）">
    <p class="widget-note">{{ cur.note }}</p>

    <div class="ctrl">
      <div class="seg">
        <button type="button" :class="{ on: preset === 'ill' }" @click="setPreset('ill')">病态对角 A=diag(1,9)</button>
        <button type="button" :class="{ on: preset === 'rotated' }" @click="setPreset('rotated')">非对角 SPD</button>
        <button type="button" :class="{ on: preset === 'eigen' }" @click="setPreset('eigen')">特征向量特例</button>
      </div>
    </div>

    <div class="ctrl">
      <label>
        调节步长 α = {{ alphaSlider.toFixed(3) }}（点 x = αb）
        <input type="range" :min="cur.alphaMin" :max="cur.alphaMax" step="0.005" v-model.number="alphaSlider" style="width:170px">
      </label>
      <button type="button" class="btn primary" @click="alphaSlider = Number(calc.alphaA.toFixed(4))">跳至 A-范数最优 α_A</button>
      <button type="button" class="btn" @click="alphaSlider = Number(calc.alpha2.toFixed(4))">跳至 2-范数最优 α₂</button>
    </div>

    <div class="two-col" style="display:grid; grid-template-columns: 1fr 1fr; gap:12px; margin-top:8px;">
      <!-- Left: 2D geometric projection onto span{b} -->
      <svg viewBox="0 0 270 250" style="width:100%; background:var(--vp-c-bg); border:1px solid var(--line); border-radius:10px;">
        <text x="12" y="18" font-size="11.5" font-weight="700" style="fill:var(--ink-2);">几何视图：直线 span{b} 上的两种相切</text>
        <!-- Origin axes -->
        <line x1="10" :y1="gy(0)" x2="260" :y2="gy(0)" style="stroke:var(--line-2); stroke-width:1;" />
        <line :x1="gx(0)" y1="24" :x2="gx(0)" y2="240" style="stroke:var(--line-2); stroke-width:1;" />

        <!-- Line span{b} -->
        <line
          :x1="gx(-0.4 * calc.b[0])"
          :y1="gy(-0.4 * calc.b[1])"
          :x2="gx(1.25 * calc.b[0])"
          :y2="gy(1.25 * calc.b[1])"
          style="stroke:var(--ink-3); stroke-width:1.6; stroke-dasharray:4,3;"
        />

        <!-- A-norm ellipse centered at x* tangent at xA -->
        <polyline
          v-if="calc.ellPts.length"
          :points="ptsToPoly(calc.ellPts)"
          fill="none"
          style="stroke:var(--ex); stroke-width:1.8; stroke-opacity:0.8;"
        />
        <!-- 2-norm circle centered at x* tangent at x2 -->
        <polyline
          v-if="calc.cirPts.length"
          :points="ptsToPoly(calc.cirPts)"
          fill="none"
          stroke-dasharray="4,3"
          style="stroke:var(--accent); stroke-width:1.6; stroke-opacity:0.8;"
        />

        <!-- Error segments from x* -->
        <line :x1="gx(cur.xStar[0])" :y1="gy(cur.xStar[1])" :x2="gx(calc.xA[0])" :y2="gy(calc.xA[1])" style="stroke:var(--ex); stroke-width:1.5;" />
        <line :x1="gx(cur.xStar[0])" :y1="gy(cur.xStar[1])" :x2="gx(calc.x2[0])" :y2="gy(calc.x2[1])" style="stroke:var(--accent); stroke-width:1.5;" />

        <!-- Points -->
        <circle :cx="gx(0)" :cy="gy(0)" r="3.5" style="fill:var(--ink-3);" />
        <circle :cx="gx(cur.xStar[0])" :cy="gy(cur.xStar[1])" r="5" style="fill:var(--prin); stroke:var(--paper); stroke-width:1.5;" />
        <text :x="gx(cur.xStar[0]) + 7" :y="gy(cur.xStar[1]) - 6" font-size="11.5" font-weight="700" style="fill:var(--prin);">x*</text>

        <circle :cx="gx(calc.xA[0])" :cy="gy(calc.xA[1])" r="5" style="fill:var(--ex); stroke:var(--paper); stroke-width:1.5;" />
        <text :x="gx(calc.xA[0]) - 26" :y="gy(calc.xA[1]) + 16" font-size="10.5" font-weight="700" style="fill:var(--ex);">x₁(A)</text>

        <circle :cx="gx(calc.x2[0])" :cy="gy(calc.x2[1])" r="5" style="fill:var(--accent); stroke:var(--paper); stroke-width:1.5;" />
        <text :x="gx(calc.x2[0]) + 6" :y="gy(calc.x2[1]) + 15" font-size="10.5" font-weight="700" style="fill:var(--accent);">x₁(2)</text>

        <!-- Current slider point -->
        <circle :cx="gx(calc.xCur[0])" :cy="gy(calc.xCur[1])" r="4.5" style="fill:var(--hw); stroke:var(--paper); stroke-width:1.5;" />
      </svg>

      <!-- Right: Normalized error curves vs alpha -->
      <svg viewBox="0 0 270 250" style="width:100%; background:var(--vp-c-bg); border:1px solid var(--line); border-radius:10px;">
        <text x="12" y="18" font-size="11.5" font-weight="700" style="fill:var(--ink-2);">归一化误差曲线：‖αb−x*‖² 随 α 变化</text>
        <line x1="32" y1="214" x2="258" y2="214" style="stroke:var(--line); stroke-width:1.4;" />
        <line x1="32" y1="34" x2="32" y2="214" style="stroke:var(--line); stroke-width:1.4;" />
        <text x="242" y="232" font-size="11" style="fill:var(--ink-3);">α</text>

        <!-- A-norm^2 curve -->
        <polyline
          :points="calc.samplesA.map(p => `${cxMap(p.a).toFixed(1)},${cyMap(p.y / calc.maxYA).toFixed(1)}`).join(' ')"
          fill="none"
          style="stroke:var(--ex); stroke-width:2.4;"
        />
        <!-- 2-norm^2 curve -->
        <polyline
          :points="calc.samples2.map(p => `${cxMap(p.a).toFixed(1)},${cyMap(p.y / calc.maxY2).toFixed(1)}`).join(' ')"
          fill="none"
          stroke-dasharray="5,3"
          style="stroke:var(--accent); stroke-width:2.2;"
        />

        <!-- Vertical markers for alphaA, alpha2, current alpha -->
        <line :x1="cxMap(calc.alphaA)" y1="38" :x2="cxMap(calc.alphaA)" y2="214" style="stroke:var(--ex); stroke-width:1.2; stroke-opacity:0.6;" />
        <line :x1="cxMap(calc.alpha2)" y1="38" :x2="cxMap(calc.alpha2)" y2="214" style="stroke:var(--accent); stroke-width:1.2; stroke-opacity:0.6;" />
        <line :x1="cxMap(alphaSlider)" y1="34" :x2="cxMap(alphaSlider)" y2="214" style="stroke:var(--hw); stroke-width:2;" />

        <text :x="cxMap(calc.alphaA)" y="232" text-anchor="middle" font-size="10.5" font-weight="700" style="fill:var(--ex);">α_A</text>
        <text :x="cxMap(calc.alpha2)" y="244" text-anchor="middle" font-size="10.5" font-weight="700" style="fill:var(--accent);">α₂</text>

        <!-- Legend -->
        <g transform="translate(132, 34)">
          <line x1="0" y1="8" x2="18" y2="8" style="stroke:var(--ex); stroke-width:2.4;" />
          <text x="22" y="12" font-size="10.5" font-weight="700" style="fill:var(--ex);">‖αb−x*‖²_A (可算)</text>
          <line x1="0" y1="24" x2="18" y2="24" stroke-dasharray="4,2" style="stroke:var(--accent); stroke-width:2.2;" />
          <text x="22" y="28" font-size="10.5" font-weight="700" style="fill:var(--accent);">‖αb−x*‖²₂ (需知 x*)</text>
        </g>
      </svg>
    </div>

    <div class="stats">
      <div class="stat">
        <b class="ok-c">α_A = {{ calc.alphaA.toFixed(4) }}</b>
        <span>(bᵀb)/(bᵀAb) · 无需真解 x*</span>
      </div>
      <div class="stat">
        <b class="bad-c">α₂ = {{ calc.alpha2.toFixed(4) }}</b>
        <span>(bᵀx*)/(bᵀb) · 依赖未知 x*</span>
      </div>
      <div class="stat">
        <b :class="Math.abs(calc.curErrA - calc.minErrA) < 0.02 ? 'ok-c' : ''">{{ calc.curErrA.toFixed(4) }}</b>
        <span>当前 ‖αb−x*‖_A（最小 {{ calc.minErrA.toFixed(3) }}）</span>
      </div>
      <div class="stat">
        <b :class="Math.abs(calc.curErr2 - calc.minErr2) < 0.02 ? 'ok-c' : ''">{{ calc.curErr2.toFixed(4) }}</b>
        <span>当前 ‖αb−x*‖₂（最小 {{ calc.minErr2.toFixed(3) }}）</span>
      </div>
    </div>
  </Widget>
</template>
