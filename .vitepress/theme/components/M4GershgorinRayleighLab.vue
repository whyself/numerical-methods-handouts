<script setup lang="ts">
import { ref, computed } from 'vue'

type PresetKey = 'spd' | 'indef' | 'nonsym'

const preset = ref<PresetKey>('spd')
const coupling = ref(1.0)
const thetaDeg = ref(35)

interface Mat3Info {
  label: string
  note: string
  symmetric: boolean
  base: number[][]
}

const presets: Record<PresetKey, Mat3Info> = {
  spd: {
    label: 'L7 P17 正定三对角阵',
    note: '课件 L7 P17 原例：严格对角占优且对角元为正，三个圆盘落在 [1,5]，直接断定 A ⪰ I ≻ 0！试着增大耦合系数 ε 看圆盘扩张。',
    symmetric: true,
    base: [
      [4, -1, 0],
      [-1, 3, -1],
      [0, -1, 2]
    ]
  },
  indef: {
    label: '不定实对称阵',
    note: '圆盘跨越原点，特征值一正一负一正。拖动下方角度 θ 观察 Rayleigh 商 R_A(x) 如何在 [λ_min, λ_max] 间波动并验证残差误差界。',
    symmetric: true,
    base: [
      [3.5, 1.2, 0.4],
      [1.2, 0.5, -1.1],
      [0.4, -1.1, -1.5]
    ]
  },
  nonsym: {
    label: '非对称复特征值阵',
    note: '非对称矩阵可能出现共轭复特征值（紫点偏离实轴），但 Gershgorin 定理在复平面依然严格成立：每个特征值必落在某个复圆盘内！',
    symmetric: false,
    base: [
      [2.8, 1.4, 0.2],
      [-1.4, 2.8, 0.3],
      [0.0, 0.2, -0.8]
    ]
  }
}

const mat = computed<number[][]>(() => {
  const b = presets[preset.value].base
  const c = coupling.value
  return b.map((row, i) => row.map((v, j) => (i === j ? v : v * c)))
})

// Gershgorin disks: center = a_ii, radius = sum_{j!=i} |a_ij|
const disks = computed(() => {
  const A = mat.value
  return A.map((row, i) => {
    const center = row[i]
    let radius = 0
    for (let j = 0; j < 3; j++) if (j !== i) radius += Math.abs(row[j])
    return { i: i + 1, center, radius }
  })
})

// Solve cubic characteristic polynomial det(λI - A) = λ³ - c2 λ² + c1 λ - c0 = 0
interface Complex {
  re: number
  im: number
}

function solveCubicRealOrComplex(A: number[][]): Complex[] {
  const a00 = A[0][0], a01 = A[0][1], a02 = A[0][2]
  const a10 = A[1][0], a11 = A[1][1], a12 = A[1][2]
  const a20 = A[2][0], a21 = A[2][1], a22 = A[2][2]

  const tr = a00 + a11 + a22
  const m01 = a00 * a11 - a01 * a10
  const m02 = a00 * a22 - a02 * a20
  const m12 = a11 * a22 - a12 * a21
  const c1 = m01 + m02 + m12
  const det =
    a00 * (a11 * a22 - a12 * a21) -
    a01 * (a10 * a22 - a12 * a20) +
    a02 * (a10 * a21 - a11 * a20)

  // λ³ + b λ² + c λ + d = 0
  const b = -tr
  const c = c1
  const d = -det

  // Depressed cubic t³ + p t + q = 0 where λ = t - b/3
  const p = c - (b * b) / 3
  const q = (2 * b * b * b) / 27 - (b * c) / 3 + d
  const disc = (q * q) / 4 + (p * p * p) / 27
  const shift = -b / 3

  const cbrt = (x: number) => (x < 0 ? -Math.pow(-x, 1 / 3) : Math.pow(x, 1 / 3))

  if (disc <= 1e-10) {
    // 3 real roots
    const r = Math.sqrt(Math.max(0, -(p * p * p) / 27))
    if (r < 1e-12) {
      return [
        { re: shift, im: 0 },
        { re: shift, im: 0 },
        { re: shift, im: 0 }
      ]
    }
    const cosPhi = Math.max(-1, Math.min(1, -q / (2 * r)))
    const phi = Math.acos(cosPhi)
    const m = 2 * Math.sqrt(Math.max(0, -p / 3))
    const roots = [
      m * Math.cos(phi / 3) + shift,
      m * Math.cos((phi + 2 * Math.PI) / 3) + shift,
      m * Math.cos((phi + 4 * Math.PI) / 3) + shift
    ].sort((x, y) => x - y)
    return roots.map(re => ({ re, im: 0 }))
  } else {
    const s = Math.sqrt(disc)
    const u = cbrt(-q / 2 + s)
    const v = cbrt(-q / 2 - s)
    const realRoot = u + v + shift
    const rePart = -(u + v) / 2 + shift
    const imPart = ((u - v) * Math.sqrt(3)) / 2
    return [
      { re: realRoot, im: 0 },
      { re: rePart, im: imPart },
      { re: rePart, im: -imPart }
    ]
  }
}

const eigs = computed(() => solveCubicRealOrComplex(mat.value))

const allRealPositive = computed(() => {
  if (!presets[preset.value].symmetric) return false
  return eigs.value.every(z => z.re > 1e-9)
})

const gershgorinGuaranteesPD = computed(() => {
  if (!presets[preset.value].symmetric) return false
  return disks.value.every(d => d.center - d.radius > 0)
})

// Coordinate mapping for Complex Plane SVG (320 x 230)
const domainBounds = computed(() => {
  let minX = -2.5, maxX = 6.2
  for (const d of disks.value) {
    minX = Math.min(minX, d.center - d.radius - 0.6)
    maxX = Math.max(maxX, d.center + d.radius + 0.6)
  }
  const span = Math.max(6, maxX - minX)
  const midX = (minX + maxX) / 2
  return { minX: midX - span / 2, maxX: midX + span / 2, span }
})

function cxMap(re: number) {
  const { minX, span } = domainBounds.value
  return 24 + ((re - minX) / span) * 272
}

function cyMap(im: number) {
  const { span } = domainBounds.value
  const pxPerUnit = 272 / span
  return 115 - im * pxPerUnit
}

function rMap(r: number) {
  const { span } = domainBounds.value
  return (r / span) * 272
}

// Rayleigh Quotient slice along unit circle x(θ) = (cos θ, sin θ, 0.35 sin 2θ) normalized
function unitProbe(deg: number): [number, number, number] {
  const rad = (deg * Math.PI) / 180
  const a = Math.cos(rad)
  const b = Math.sin(rad)
  const c = 0.45 * Math.sin(2 * rad)
  const nrm = Math.hypot(a, b, c)
  return [a / nrm, b / nrm, c / nrm]
}

function evalRayleigh(deg: number) {
  const A = mat.value
  const x = unitProbe(deg)
  const Ax = [
    A[0][0] * x[0] + A[0][1] * x[1] + A[0][2] * x[2],
    A[1][0] * x[0] + A[1][1] * x[1] + A[1][2] * x[2],
    A[2][0] * x[0] + A[2][1] * x[1] + A[2][2] * x[2]
  ]
  const mu = x[0] * Ax[0] + x[1] * Ax[1] + x[2] * Ax[2]
  const r = [Ax[0] - mu * x[0], Ax[1] - mu * x[1], Ax[2] - mu * x[2]]
  const resNorm = Math.hypot(r[0], r[1], r[2])
  return { mu, resNorm }
}

const curRayleigh = computed(() => evalRayleigh(thetaDeg.value))

const minEigDist = computed(() => {
  const mu = curRayleigh.value.mu
  return Math.min(...eigs.value.map(z => Math.hypot(z.re - mu, z.im)))
})

const rayleighCurve = computed(() => {
  const pts: { deg: number; mu: number }[] = []
  for (let d = 0; d <= 180; d += 3) {
    pts.push({ deg: d, mu: evalRayleigh(d).mu })
  }
  const realEigs = eigs.value.map(z => z.re)
  const yMin = Math.min(...realEigs, ...pts.map(p => p.mu)) - 0.6
  const yMax = Math.max(...realEigs, ...pts.map(p => p.mu)) + 0.6
  const mapX = (deg: number) => 30 + (deg / 180) * 265
  const mapY = (val: number) => 176 - ((val - yMin) / Math.max(1e-6, yMax - yMin)) * 144
  const poly = pts.map(p => `${mapX(p.deg).toFixed(1)},${mapY(p.mu).toFixed(1)}`).join(' ')
  return { poly, yMin, yMax, mapX, mapY }
})

const diskColors = ['var(--prin)', 'var(--accent)', 'var(--ex)']

function switchPreset(p: PresetKey) {
  preset.value = p
  coupling.value = 1.0
}
</script>

<template>
  <Widget title="Gershgorin 圆盘定位与 Rayleigh 商极值实验室（L7 P15–20, P30）">
    <p class="widget-note">{{ presets[preset].note }}</p>

    <div class="ctrl">
      <div class="seg">
        <button type="button" :class="{ on: preset === 'spd' }" @click="switchPreset('spd')">L7 P17 正定阵</button>
        <button type="button" :class="{ on: preset === 'indef' }" @click="switchPreset('indef')">不定对称阵</button>
        <button type="button" :class="{ on: preset === 'nonsym' }" @click="switchPreset('nonsym')">非对称复谱阵</button>
      </div>
      <label>
        非对角耦合 ε = <b>{{ coupling.toFixed(2) }}</b>
        <input type="range" min="0" max="2.0" step="0.05" v-model.number="coupling" />
      </label>
    </div>

    <div class="stats">
      <div class="stat">
        <b :class="gershgorinGuaranteesPD ? 'ok-c' : allRealPositive ? '' : 'bad-c'">
          {{ !presets[preset].symmetric ? '非对称阵' : gershgorinGuaranteesPD ? '圆盘直接判正定' : allRealPositive ? '正定(但圆盘过0)' : '非正定' }}
        </b>
        <span>Gershgorin 充分条件判定</span>
      </div>
      <div class="stat">
        <b style="color:var(--accent);">{{ curRayleigh.mu.toFixed(3) }}</b>
        <span>当前 Rayleigh 商 R_A(x)</span>
      </div>
      <div class="stat">
        <b style="color:var(--prin);">{{ minEigDist.toFixed(3) }}</b>
        <span>最近特征值距 min|λⱼ−μ|</span>
      </div>
      <div class="stat">
        <b class="ok-c">{{ curRayleigh.resNorm.toFixed(3) }}</b>
        <span>残差范数 ‖Ax−μx‖₂</span>
      </div>
    </div>

    <div class="two-col" style="display:grid; grid-template-columns: 1.05fr 1fr; gap: 14px; align-items: start; margin-top: 8px;">
      <!-- Left: Gershgorin Disks in Complex Plane -->
      <div style="background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px; padding:8px 10px;">
        <div style="font-size:12.5px; color:var(--ink-3); margin-bottom:4px;">
          复平面 Gershgorin 圆盘 D₁, D₂, D₃ 与精确特征值（实心点）
        </div>
        <svg viewBox="0 0 320 220" style="width:100%; height:220px;">
          <!-- Imaginary axis (Re=0) -->
          <line :x1="cxMap(0)" y1="12" :x2="cxMap(0)" y2="206" style="stroke: var(--warn); stroke-width:1.2; stroke-dasharray:4,3; opacity:0.6;" />
          <text :x="cxMap(0) + 4" y="22" font-size="10" style="fill: var(--warn);">Re=0</text>
          <!-- Real axis (Im=0) -->
          <line x1="14" y1="115" x2="308" y2="115" style="stroke: var(--line); stroke-width:1.6;" />
          <text x="292" y="109" font-size="10" style="fill: var(--ink-3);">Re z</text>

          <!-- Gershgorin Disks -->
          <g v-for="(d, idx) in disks" :key="'dk'+idx">
            <circle
              :cx="cxMap(d.center)"
              cy="115"
              :r="Math.max(2.5, rMap(d.radius))"
              :style="{
                fill: diskColors[idx],
                fillOpacity: 0.14,
                stroke: diskColors[idx],
                strokeWidth: 1.8
              }"
            />
            <!-- Center tick -->
            <circle :cx="cxMap(d.center)" cy="115" r="2.8" :style="{ fill: diskColors[idx] }" />
            <text
              :x="cxMap(d.center)"
              :y="idx === 1 ? 131 : 104"
              text-anchor="middle"
              font-size="10"
              font-weight="700"
              :style="{ fill: diskColors[idx] }"
            >
              a{{ d.i }}{{ d.i }}={{ d.center.toFixed(1) }} (R={{ d.radius.toFixed(1) }})
            </text>
          </g>

          <!-- Exact Eigenvalues -->
          <g v-for="(z, idx) in eigs" :key="'eig'+idx">
            <circle
              :cx="cxMap(z.re)"
              :cy="cyMap(z.im)"
              r="5.2"
              style="fill: var(--exam); stroke: var(--vp-c-bg); stroke-width:1.6;"
            />
            <text
              :x="cxMap(z.re)"
              :y="cyMap(z.im) + (z.im >= 0 ? -9 : 16)"
              text-anchor="middle"
              font-size="10"
              font-weight="700"
              style="fill: var(--exam);"
            >
              {{ Math.abs(z.im) < 1e-3 ? z.re.toFixed(2) : `${z.re.toFixed(1)}${z.im > 0 ? '+' : ''}${z.im.toFixed(1)}i` }}
            </text>
          </g>
        </svg>
      </div>

      <!-- Right: Rayleigh Quotient Curve & Residual Bound -->
      <div style="background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px; padding:8px 10px;">
        <div style="font-size:12.5px; color:var(--ink-3); margin-bottom:4px; display:flex; justify-content:space-between; align-items:center;">
          <span>Rayleigh 商曲线 R_A(x(θ)) 夹在 [λ_min, λ_max]</span>
        </div>
        <svg viewBox="0 0 315 192" style="width:100%; height:192px;">
          <!-- Horizontal lines for real eigenvalues -->
          <g v-for="(z, idx) in eigs.filter(e => Math.abs(e.im) < 1e-3)" :key="'hl'+idx">
            <line
              x1="30"
              :y1="rayleighCurve.mapY(z.re)"
              x2="296"
              :y2="rayleighCurve.mapY(z.re)"
              style="stroke: var(--exam); stroke-width:1.2; stroke-dasharray:4,4; opacity:0.65;"
            />
            <text x="6" :y="rayleighCurve.mapY(z.re) + 3" font-size="9.5" style="fill: var(--exam);">
              {{ z.re.toFixed(1) }}
            </text>
          </g>
          <!-- Axes -->
          <line x1="30" y1="176" x2="298" y2="176" style="stroke: var(--line); stroke-width:1.4;" />
          <line x1="30" y1="24" x2="30" y2="176" style="stroke: var(--line); stroke-width:1.4;" />
          <text x="276" y="188" font-size="10" style="fill: var(--ink-3);">θ (°)</text>

          <!-- Curve -->
          <polyline
            :points="rayleighCurve.poly"
            fill="none"
            style="stroke: var(--accent); stroke-width:2.4;"
          />
          <!-- Current point & residual band -->
          <line
            :x1="rayleighCurve.mapX(thetaDeg)"
            :y1="Math.max(24, rayleighCurve.mapY(curRayleigh.mu + curRayleigh.resNorm))"
            :x2="rayleighCurve.mapX(thetaDeg)"
            :y2="Math.min(176, rayleighCurve.mapY(curRayleigh.mu - curRayleigh.resNorm))"
            style="stroke: var(--ex); stroke-width:3; opacity:0.45;"
          />
          <circle
            :cx="rayleighCurve.mapX(thetaDeg)"
            :cy="rayleighCurve.mapY(curRayleigh.mu)"
            r="5.2"
            style="fill: var(--accent); stroke: var(--vp-c-bg); stroke-width:1.5;"
          />
        </svg>
        <div class="ctrl" style="margin:4px 0 0;">
          <label style="width:100%;">
            试探方向角 θ = <b>{{ thetaDeg }}°</b>
            <input type="range" min="0" max="180" step="1" v-model.number="thetaDeg" style="flex:1;" />
          </label>
        </div>
      </div>
    </div>
  </Widget>
</template>
