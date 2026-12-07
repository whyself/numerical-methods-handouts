<script setup lang="ts">
import { ref, computed } from 'vue'

type FnKey = 'runge' | 'abs' | 'cos4'
type ModeKey = 'both' | 'eq' | 'cheb'

const fnKey = ref<FnKey>('runge')
const mode = ref<ModeKey>('both')
const nNodes = ref(11)

const fnMeta: Record<FnKey, { name: string; expr: string; note: string; fn: (x: number) => number; yMin: number; yMax: number }> = {
  runge: {
    name: 'Runge 函数',
    expr: 'f(x) = 1 / (1 + 25x²)',
    note: '经典 Runge 现象：等距节点下随着次数 n 升高，区间两端误差不降反爆（n=11 时最大误差约 1.92）；改用 Chebyshev 节点后误差骤降至 0.11 且随 n 指数收敛！',
    fn: (x: number) => 1 / (1 + 25 * x * x),
    yMin: -0.6,
    yMax: 2.2,
  },
  abs: {
    name: '尖点函数 |x|',
    expr: 'f(x) = |x|',
    note: '在 x=0 处不可导：等距高次插值同样在边界剧烈震荡发散；而 Chebyshev 插值仍以 O(1/n) 速度稳健一致收敛到 |x|！',
    fn: (x: number) => Math.abs(x),
    yMin: -0.3,
    yMax: 1.5,
  },
  cos4: {
    name: '光滑高频波',
    expr: 'f(x) = cos(4x)',
    note: '对解析整函数，两种节点最终都会收敛，但 Chebyshev 节点的节点多项式 |ωₙ(x)| 振幅压缩至 2¹⁻ⁿ，同次数下精度仍远胜等距节点。',
    fn: (x: number) => Math.cos(4 * x),
    yMin: -1.35,
    yMax: 1.35,
  },
}

function getEqNodes(n: number): number[] {
  if (n <= 1) return [0]
  return Array.from({ length: n }, (_, i) => -1 + (2 * i) / (n - 1))
}

function getChebNodes(n: number): number[] {
  return Array.from({ length: n }, (_, i) => Math.cos(((2 * i + 1) * Math.PI) / (2 * n)))
}

// Barycentric weights for stable Lagrange interpolation
function baryWeights(xs: number[]): number[] {
  const n = xs.length
  const w = new Array(n).fill(1)
  for (let j = 0; j < n; j++) {
    let prod = 1
    for (let k = 0; k < n; k++) {
      if (k !== j) prod *= xs[j] - xs[k]
    }
    w[j] = 1 / prod
  }
  return w
}

function evalBary(x: number, xs: number[], ys: number[], w: number[]): number {
  for (let j = 0; j < xs.length; j++) {
    if (Math.abs(x - xs[j]) < 1e-12) return ys[j]
  }
  let num = 0
  let den = 0
  for (let j = 0; j < xs.length; j++) {
    const t = w[j] / (x - xs[j])
    num += t * ys[j]
    den += t
  }
  return num / den
}

function evalOmega(x: number, xs: number[]): number {
  let p = 1
  for (let j = 0; j < xs.length; j++) p *= x - xs[j]
  return Math.abs(p)
}

const SAMPLE_COUNT = 241
const xsGrid = Array.from({ length: SAMPLE_COUNT }, (_, i) => -1 + (2 * i) / (SAMPLE_COUNT - 1))

const sim = computed(() => {
  const meta = fnMeta[fnKey.value]
  const f = meta.fn
  const n = nNodes.value

  const eqX = getEqNodes(n)
  const eqY = eqX.map(f)
  const eqW = baryWeights(eqX)

  const chX = getChebNodes(n)
  const chY = chX.map(f)
  const chW = baryWeights(chX)

  const trueVals: number[] = []
  const eqVals: number[] = []
  const chVals: number[] = []
  const eqOmegas: number[] = []
  const chOmegas: number[] = []

  let maxErrEq = 0
  let maxErrCh = 0
  let maxOmegaEq = 0
  let maxOmegaCh = 0

  for (let i = 0; i < SAMPLE_COUNT; i++) {
    const x = xsGrid[i]
    const fv = f(x)
    const ev = evalBary(x, eqX, eqY, eqW)
    const cv = evalBary(x, chX, chY, chW)
    const eo = evalOmega(x, eqX)
    const co = evalOmega(x, chX)

    trueVals.push(fv)
    eqVals.push(ev)
    chVals.push(cv)
    eqOmegas.push(eo)
    chOmegas.push(co)

    const e1 = Math.abs(fv - ev)
    const e2 = Math.abs(fv - cv)
    if (e1 > maxErrEq) maxErrEq = e1
    if (e2 > maxErrCh) maxErrCh = e2
    if (eo > maxOmegaEq) maxOmegaEq = eo
    if (co > maxOmegaCh) maxOmegaCh = co
  }

  return {
    meta,
    eqX,
    eqY,
    chX,
    chY,
    trueVals,
    eqVals,
    chVals,
    eqOmegas,
    chOmegas,
    maxErrEq,
    maxErrCh,
    maxOmegaEq,
    maxOmegaCh,
    theoryOmegaCh: Math.pow(2, 1 - n),
  }
})

// SVG helpers for left plot (360 x 230)
const W1 = 360
const H1 = 230
const padL = 34
const padR = 14
const padT = 16
const padB = 26

function mapX1(x: number): number {
  return padL + ((x + 1) / 2) * (W1 - padL - padR)
}

function mapY1(y: number, yMin: number, yMax: number): number {
  const clamped = Math.max(yMin - 0.35, Math.min(yMax + 0.35, y))
  return padT + ((yMax - clamped) / (yMax - yMin)) * (H1 - padT - padB)
}

function toPolyline(vals: number[], yMin: number, yMax: number): string {
  return xsGrid
    .map((x, i) => `${mapX1(x).toFixed(1)},${mapY1(vals[i], yMin, yMax).toFixed(1)}`)
    .join(' ')
}

// SVG helpers for right plot |omega_n(x)| (300 x 230)
const W2 = 300
const H2 = 230
function mapX2(x: number): number {
  return 34 + ((x + 1) / 2) * (W2 - 48)
}
function mapY2(val: number, maxVal: number): number {
  const safeMax = Math.max(maxVal, 1e-12)
  return 18 + (1 - val / safeMax) * (H2 - 44)
}
function toOmegaLine(vals: number[], maxVal: number): string {
  return xsGrid
    .map((x, i) => `${mapX2(x).toFixed(1)},${mapY2(vals[i], maxVal).toFixed(1)}`)
    .join(' ')
}

const omegaPlotMax = computed(() => {
  if (mode.value === 'cheb') return sim.value.maxOmegaCh * 1.15
  return Math.max(sim.value.maxOmegaEq, sim.value.maxOmegaCh) * 1.12
})

function fmtSci(v: number): string {
  if (v === 0) return '0'
  if (v >= 0.01 && v < 1000) return v.toFixed(3)
  return v.toExponential(2)
}
</script>

<template>
  <Widget title="Runge 现象与 Chebyshev 节点交互实验室（左：插值曲线对比 · 右：节点因子 |ωₙ(x)|）">
    <p class="widget-note">{{ sim.meta.note }}</p>

    <div class="ctrl">
      <div class="seg">
        <button type="button" :class="{ on: fnKey === 'runge' }" @click="fnKey = 'runge'">Runge 1/(1+25x²)</button>
        <button type="button" :class="{ on: fnKey === 'abs' }" @click="fnKey = 'abs'">尖点 |x|</button>
        <button type="button" :class="{ on: fnKey === 'cos4' }" @click="fnKey = 'cos4'">高频 cos(4x)</button>
      </div>
      <div class="seg">
        <button type="button" :class="{ on: mode === 'both' }" @click="mode = 'both'">同屏对比</button>
        <button type="button" :class="{ on: mode === 'eq' }" @click="mode = 'eq'">仅等距节点</button>
        <button type="button" :class="{ on: mode === 'cheb' }" @click="mode = 'cheb'">仅 Chebyshev</button>
      </div>
    </div>

    <div class="ctrl">
      <label>
        插值节点数 n = <b>{{ nNodes }}</b>（次数 ≤ {{ nNodes - 1 }}）
        <input type="range" min="3" max="19" step="1" v-model.number="nNodes" />
      </label>
      <button class="btn" type="button" @click="nNodes = 5">n = 5</button>
      <button class="btn" type="button" @click="nNodes = 11">n = 11（课件例）</button>
      <button class="btn" type="button" @click="nNodes = 17">n = 17（极端对比）</button>
    </div>

    <div class="stats">
      <div class="stat">
        <b class="bad-c">{{ fmtSci(sim.maxErrEq) }}</b>
        <span>等距最大误差 ‖f−Pₑq‖∞</span>
      </div>
      <div class="stat">
        <b class="ok-c">{{ fmtSci(sim.maxErrCh) }}</b>
        <span>Chebyshev 误差 ‖f−P_ch‖∞</span>
      </div>
      <div class="stat">
        <b>{{ fmtSci(sim.maxOmegaEq) }}</b>
        <span>等距 max |ωₙ(x)|</span>
      </div>
      <div class="stat">
        <b class="ok-c">{{ fmtSci(sim.theoryOmegaCh) }}</b>
        <span>Chebyshev 2¹⁻ⁿ</span>
      </div>
    </div>

    <div class="two-col" style="display:grid; grid-template-columns: 1.18fr 1fr; gap: 14px; margin-top: 10px;">
      <div style="background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px; padding:10px;">
        <div style="font-size:12.5px; color:var(--ink-3); margin-bottom:4px; display:flex; justify-content:space-between; flex-wrap:wrap; gap:6px;">
          <span>目标函数 {{ sim.meta.expr }} 与插值多项式</span>
          <span>
            <span style="color:var(--ink-3)">— 真值</span> ·
            <span style="color:var(--warn)">— 等距</span> ·
            <span style="color:var(--ex)">— Chebyshev</span>
          </span>
        </div>
        <svg :viewBox="`0 0 ${W1} ${H1}`" style="width:100%; height:auto; display:block;">
          <defs>
            <clipPath id="m2-clip-left">
              <rect :x="padL" :y="padT" :width="W1 - padL - padR" :height="H1 - padT - padB" />
            </clipPath>
          </defs>
          <!-- axes -->
          <line :x1="padL" :y1="mapY1(0, sim.meta.yMin, sim.meta.yMax)" :x2="W1 - padR" :y2="mapY1(0, sim.meta.yMin, sim.meta.yMax)" style="stroke: var(--line); stroke-width:1.2;" />
          <line :x1="mapX1(0)" :y1="padT" :x2="mapX1(0)" :y2="H1 - padB" style="stroke: var(--line); stroke-width:1.2;" />
          <rect :x="padL" :y="padT" :width="W1 - padL - padR" :height="H1 - padT - padB" fill="none" style="stroke: var(--line); stroke-width:1;" />

          <g clip-path="url(#m2-clip-left)">
            <!-- true function -->
            <polyline :points="toPolyline(sim.trueVals, sim.meta.yMin, sim.meta.yMax)" fill="none" style="stroke: var(--ink-3); stroke-width:2.2; stroke-dasharray: 4 3;" />
            <!-- equidistant -->
            <polyline v-if="mode !== 'cheb'" :points="toPolyline(sim.eqVals, sim.meta.yMin, sim.meta.yMax)" fill="none" style="stroke: var(--warn); stroke-width:2.3;" />
            <!-- chebyshev -->
            <polyline v-if="mode !== 'eq'" :points="toPolyline(sim.chVals, sim.meta.yMin, sim.meta.yMax)" fill="none" style="stroke: var(--ex); stroke-width:2.5;" />

            <!-- nodes -->
            <circle
              v-if="mode !== 'cheb'"
              v-for="(x, i) in sim.eqX"
              :key="'eq'+i"
              :cx="mapX1(x)"
              :cy="mapY1(sim.eqY[i], sim.meta.yMin, sim.meta.yMax)"
              r="3.2"
              style="fill: var(--warn); stroke: var(--vp-c-bg); stroke-width:1;"
            />
            <circle
              v-if="mode !== 'eq'"
              v-for="(x, i) in sim.chX"
              :key="'ch'+i"
              :cx="mapX1(x)"
              :cy="mapY1(sim.chY[i], sim.meta.yMin, sim.meta.yMax)"
              r="3.2"
              style="fill: var(--ex); stroke: var(--vp-c-bg); stroke-width:1;"
            />
          </g>

          <!-- ticks -->
          <text :x="mapX1(-1)" :y="H1 - 8" text-anchor="middle" font-size="10.5" style="fill:var(--ink-3);">-1</text>
          <text :x="mapX1(0)" :y="H1 - 8" text-anchor="middle" font-size="10.5" style="fill:var(--ink-3);">0</text>
          <text :x="mapX1(1)" :y="H1 - 8" text-anchor="middle" font-size="10.5" style="fill:var(--ink-3);">+1</text>
          <text :x="padL - 5" :y="padT + 8" text-anchor="end" font-size="10" style="fill:var(--ink-3);">{{ sim.meta.yMax.toFixed(1) }}</text>
          <text :x="padL - 5" :y="H1 - padB" text-anchor="end" font-size="10" style="fill:var(--ink-3);">{{ sim.meta.yMin.toFixed(1) }}</text>
        </svg>
      </div>

      <div style="background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px; padding:10px;">
        <div style="font-size:12.5px; color:var(--ink-3); margin-bottom:4px; display:flex; justify-content:space-between; flex-wrap:wrap; gap:6px;">
          <span>节点误差因子 |ωₙ(x)| = ∏|x−xⱼ|</span>
          <span style="color:var(--ex)">峰被等幅压平至 2¹⁻ⁿ</span>
        </div>
        <svg :viewBox="`0 0 ${W2} ${H2}`" style="width:100%; height:auto; display:block;">
          <line x1="34" :y1="H2 - 26" :x2="W2 - 14" :y2="H2 - 26" style="stroke: var(--line); stroke-width:1.2;" />
          <line :x1="mapX2(0)" y1="18" :x2="mapX2(0)" :y2="H2 - 26" style="stroke: var(--line); stroke-width:1;" />
          <!-- 2^(1-n) reference ceiling -->
          <line
            x1="34"
            :x2="W2 - 14"
            :y1="mapY2(sim.theoryOmegaCh, omegaPlotMax)"
            :y2="mapY2(sim.theoryOmegaCh, omegaPlotMax)"
            style="stroke: var(--ex); stroke-width:1.2; stroke-dasharray: 4 3; opacity: 0.7;"
          />
          <polyline v-if="mode !== 'cheb'" :points="toOmegaLine(sim.eqOmegas, omegaPlotMax)" fill="none" style="stroke: var(--warn); stroke-width:2.2;" />
          <polyline v-if="mode !== 'eq'" :points="toOmegaLine(sim.chOmegas, omegaPlotMax)" fill="none" style="stroke: var(--ex); stroke-width:2.4;" />

          <!-- node ticks on axis -->
          <circle v-if="mode !== 'eq'" v-for="(x, i) in sim.chX" :key="'oc'+i" :cx="mapX2(x)" :cy="H2 - 26" r="2.6" style="fill:var(--ex);" />

          <text :x="mapX2(-1)" :y="H2 - 8" text-anchor="middle" font-size="10.5" style="fill:var(--ink-3);">-1</text>
          <text :x="mapX2(0)" :y="H2 - 8" text-anchor="middle" font-size="10.5" style="fill:var(--ink-3);">0</text>
          <text :x="mapX2(1)" :y="H2 - 8" text-anchor="middle" font-size="10.5" style="fill:var(--ink-3);">+1</text>
          <text x="30" y="24" text-anchor="end" font-size="9.5" style="fill:var(--ink-3);">{{ fmtSci(omegaPlotMax) }}</text>
          <text x="30" :y="H2 - 23" text-anchor="end" font-size="10" style="fill:var(--ink-3);">0</text>
        </svg>
      </div>
    </div>
  </Widget>
</template>
