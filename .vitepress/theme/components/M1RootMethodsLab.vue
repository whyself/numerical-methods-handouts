<script setup lang="ts">
import { ref, computed } from 'vue'

type PresetKey = 'sqrt2' | 'triple' | 'cycle2' | 'exp3x'

interface RootPreset {
  title: string
  formula: string
  f: (x: number) => number
  df: (x: number) => number
  root: number
  rootLabel: string
  xMin: number
  xMax: number
  yMin: number
  yMax: number
  bisectInit: [number, number]
  defaultX0: number
  x0Min: number
  x0Max: number
  x0Step: number
  note: string
}

const presets: Record<PresetKey, RootPreset> = {
  sqrt2: {
    title: '巴比伦开方 x² − 2',
    formula: 'f(x) = x² − 2',
    f: (x) => x * x - 2,
    df: (x) => 2 * x,
    root: Math.SQRT2,
    rootLabel: '√2 ≈ 1.414214',
    xMin: 0.5,
    xMax: 3.1,
    yMin: -2.2,
    yMax: 6.8,
    bisectInit: [1.0, 2.6],
    defaultX0: 2.6,
    x0Min: 0.8,
    x0Max: 2.9,
    x0Step: 0.05,
    note: '简单根（f′(√2) = 2√2 ≠ 0）：牛顿法呈二次收敛（每步正确位数翻倍），割线法呈 1.618 阶超线性收敛，二分法稳健线性减半。'
  },
  triple: {
    title: '三重根退化 (x − 1)³',
    formula: 'f(x) = (x − 1)³',
    f: (x) => (x - 1) ** 3,
    df: (x) => 3 * (x - 1) ** 2,
    root: 1.0,
    rootLabel: 'r = 1（重数 m = 3）',
    xMin: 0.0,
    xMax: 2.6,
    yMin: -1.4,
    yMax: 3.6,
    bisectInit: [0.2, 2.2],
    defaultX0: 2.2,
    x0Min: 1.2,
    x0Max: 2.5,
    x0Step: 0.05,
    note: '重根陷阱（f′(1) = 0）：牛顿法二次收敛彻底失效！每步误差满足 eₖ₊₁ = (1 − 1/3)eₖ = (2/3)eₖ，退化为比二分法（1/2）还慢的线性收敛！'
  },
  cycle2: {
    title: '牛顿法 2-周期陷阱 x³ − 2x + 2',
    formula: 'f(x) = x³ − 2x + 2',
    f: (x) => x * x * x - 2 * x + 2,
    df: (x) => 3 * x * x - 2,
    root: -1.7692923542386314,
    rootLabel: 'r ≈ −1.769292',
    xMin: -2.4,
    xMax: 1.6,
    yMin: -4.5,
    yMax: 4.5,
    bisectInit: [-2.2, 0.0],
    defaultX0: 0.0,
    x0Min: -2.2,
    x0Max: 1.2,
    x0Step: 0.05,
    note: '局部收敛警告（L1-AI P39）：当初值选在 x₀ = 0 时，切线精确落到 x₁ = 1，而 x₁ = 1 的切线又跳回 x₂ = 0，陷入 0 ↔ 1 死循环！拖动 x₀ 到 −1.0 试试立刻收敛。'
  },
  exp3x: {
    title: '超越方程 eˣ − 3x',
    formula: 'f(x) = eˣ − 3x',
    f: (x) => Math.exp(x) - 3 * x,
    df: (x) => Math.exp(x) - 3,
    root: 0.6190612867359451,
    rootLabel: 'r₁ ≈ 0.619061',
    xMin: -0.2,
    xMax: 2.0,
    yMin: -1.2,
    yMax: 2.6,
    bisectInit: [0.0, 1.0],
    defaultX0: 0.05,
    x0Min: -0.1,
    x0Max: 1.0,
    x0Step: 0.05,
    note: '区间 [0, 1] 内单根：注意在驻点 x = ln 3 ≈ 1.0986 处 f′(x) = 0，越靠近水平切线，牛顿步飞得越远甚至跳过另一个根 r₂ ≈ 1.512！'
  }
}

const preset = ref<PresetKey>('sqrt2')
const x0 = ref<number>(presets.sqrt2.defaultX0)
const step = ref<number>(3)
const maxSteps = 8

const p = computed(() => presets[preset.value])

function selectPreset(k: PresetKey) {
  preset.value = k
  x0.value = presets[k].defaultX0
  step.value = k === 'cycle2' ? 4 : 3
}

// Compute Newton iterates
const newtonSeq = computed(() => {
  const arr: number[] = [x0.value]
  for (let i = 0; i < maxSteps; i++) {
    const x = arr[arr.length - 1]
    const dfx = p.value.df(x)
    if (!Number.isFinite(x) || Math.abs(dfx) < 1e-12) {
      arr.push(x)
    } else {
      const next = x - p.value.f(x) / dfx
      arr.push(Math.max(-50, Math.min(50, next)))
    }
  }
  return arr
})

// Compute Secant iterates (start with x_{-1} = x0 + 0.25 or slightly shifted)
const secantSeq = computed(() => {
  const shift = x0.value > p.value.root ? 0.22 : -0.22
  const xm1 = x0.value + shift
  const arr: number[] = [x0.value]
  let prev = xm1
  let curr = x0.value
  for (let i = 0; i < maxSteps; i++) {
    const fCurr = p.value.f(curr)
    const fPrev = p.value.f(prev)
    const denom = fCurr - fPrev
    if (!Number.isFinite(denom) || Math.abs(denom) < 1e-14) {
      arr.push(curr)
    } else {
      const next = curr - (fCurr * (curr - prev)) / denom
      const clamped = Math.max(-50, Math.min(50, next))
      arr.push(clamped)
      prev = curr
      curr = clamped
    }
  }
  return arr
})

// Compute Bisection intervals & midpoints
const bisectSeq = computed(() => {
  let [a, b] = p.value.bisectInit
  const res: { a: number; b: number; m: number }[] = []
  for (let i = 0; i <= maxSteps; i++) {
    const m = 0.5 * (a + b)
    res.push({ a, b, m })
    const fa = p.value.f(a)
    const fm = p.value.f(m)
    if (fa * fm <= 0) {
      b = m
    } else {
      a = m
    }
  }
  return res
})

// SVG coordinate mapping for main curve plot (left: 340 x 235)
const W = 340
const H = 235
const padL = 34
const padR = 14
const padT = 16
const padB = 26

function mx(x: number) {
  return padL + ((x - p.value.xMin) / (p.value.xMax - p.value.xMin)) * (W - padL - padR)
}
function my(y: number) {
  return H - padB - ((y - p.value.yMin) / (p.value.yMax - p.value.yMin)) * (H - padT - padB)
}

const curvePath = computed(() => {
  const N = 120
  const pts: string[] = []
  for (let i = 0; i <= N; i++) {
    const x = p.value.xMin + (i / N) * (p.value.xMax - p.value.xMin)
    const y = p.value.f(x)
    if (y >= p.value.yMin - 2 && y <= p.value.yMax + 2) {
      const cy = Math.max(padT - 8, Math.min(H - padB + 8, my(y)))
      pts.push(`${pts.length === 0 ? 'M' : 'L'} ${mx(x).toFixed(1)} ${cy.toFixed(1)}`)
    }
  }
  return pts.join(' ')
})

const activeTangent = computed(() => {
  const k = Math.max(0, Math.min(step.value - 1, maxSteps - 1))
  if (step.value === 0) return null
  const xk = newtonSeq.value[k]
  const xk1 = newtonSeq.value[k + 1]
  const yk = p.value.f(xk)
  const dfk = p.value.df(xk)
  if (!Number.isFinite(yk) || Math.abs(dfk) < 1e-10) return null
  return { xk, yk, xk1, k }
})

const curBisect = computed(() => bisectSeq.value[Math.min(step.value, maxSteps)])
const curNewton = computed(() => newtonSeq.value[Math.min(step.value, maxSteps)])
const curSecant = computed(() => secantSeq.value[Math.min(step.value, maxSteps)])

function errVal(x: number) {
  return Math.abs(x - p.value.root)
}

function fmtErr(e: number) {
  if (!Number.isFinite(e)) return '发散'
  if (e === 0) return '< 1e-16'
  if (e < 1e-3) return e.toExponential(2)
  return e.toFixed(5)
}

// Right log-error chart mapping (220 x 235)
const LW = 220
const LH = 235
function lx(k: number) {
  return 34 + (k / maxSteps) * (LW - 46)
}
function ly(e: number) {
  const clamped = Math.max(1e-15, Math.min(10, e))
  const logE = Math.log10(clamped) // [-15, 1]
  return 18 + ((1 - logE) / 16) * (LH - 46)
}

function buildErrPath(seq: number[]) {
  const pts: string[] = []
  for (let k = 0; k <= step.value; k++) {
    const e = errVal(seq[k])
    pts.push(`${k === 0 ? 'M' : 'L'} ${lx(k).toFixed(1)} ${ly(e).toFixed(1)}`)
  }
  return pts.join(' ')
}

const newtonErrPath = computed(() => buildErrPath(newtonSeq.value))
const secantErrPath = computed(() => buildErrPath(secantSeq.value))
const bisectErrPath = computed(() => buildErrPath(bisectSeq.value.map((d) => d.m)))
</script>

<template>
  <Widget title="求根三剑客实验室：二分法 vs 割线法 vs 牛顿法（切线几何 &amp; 对数误差）">
    <p class="widget-note">{{ p.note }}</p>

    <div class="ctrl">
      <div class="seg">
        <button
          v-for="(item, key) in presets"
          :key="key"
          type="button"
          :class="{ on: preset === key }"
          @click="selectPreset(key as PresetKey)"
        >{{ item.title }}</button>
      </div>
    </div>

    <div class="ctrl">
      <label>
        初值 x₀ = <b>{{ x0.toFixed(2) }}</b>
        <input type="range" :min="p.x0Min" :max="p.x0Max" :step="p.x0Step" v-model.number="x0">
      </label>
      <label>
        迭代步数 k = <b>{{ step }}</b>
        <input type="range" min="0" :max="maxSteps" step="1" v-model.number="step">
      </label>
      <button type="button" class="btn" @click="step = Math.max(0, step - 1)">上一步</button>
      <button type="button" class="btn primary" @click="step = Math.min(maxSteps, step + 1)">单步推进 +1</button>
    </div>

    <div class="stats">
      <div class="stat">
        <b :class="errVal(curNewton) < 1e-4 ? 'ok-c' : ''">{{ fmtErr(errVal(curNewton)) }}</b>
        <span>牛顿法误差 |xₖ − r|</span>
      </div>
      <div class="stat">
        <b>{{ fmtErr(errVal(curSecant)) }}</b>
        <span>割线法误差 |xₖ − r|</span>
      </div>
      <div class="stat">
        <b>{{ fmtErr(errVal(curBisect.m)) }}</b>
        <span>二分法误差 |mₖ − r|</span>
      </div>
      <div class="stat">
        <b>{{ p.rootLabel }}</b>
        <span>目标真根（{{ p.formula }}）</span>
      </div>
    </div>

    <div class="two-col" style="display:grid; grid-template-columns: 1.52fr 1fr; gap:10px; margin-top:8px;">
      <!-- Left: Function & Tangent / Bisection Geometry -->
      <svg :viewBox="`0 0 ${W} ${H}`" style="width:100%; background:var(--vp-c-bg); border:1px solid var(--line); border-radius:10px;">
        <!-- Axes -->
        <line :x1="padL" :y1="my(0)" :x2="W - padR" :y2="my(0)" style="stroke:var(--ink-3); stroke-width:1.2;" />
        <line
          v-if="p.xMin <= 0 && p.xMax >= 0"
          :x1="mx(0)"
          :y1="padT"
          :x2="mx(0)"
          :y2="H - padB"
          style="stroke:var(--line); stroke-width:1.1;"
        />

        <!-- Current Bisection bracket highlight -->
        <rect
          :x="Math.max(padL, mx(curBisect.a))"
          :y="my(0) - 6"
          :width="Math.max(2, Math.min(W - padR, mx(curBisect.b)) - Math.max(padL, mx(curBisect.a)))"
          height="12"
          rx="3"
          style="fill:var(--prin); fill-opacity:0.20; stroke:var(--prin); stroke-width:1;"
        />

        <!-- Curve -->
        <path :d="curvePath" fill="none" style="stroke:var(--prin); stroke-width:2.3;" />

        <!-- True root -->
        <circle :cx="mx(p.root)" :cy="my(0)" r="5" style="fill:var(--ex); stroke:var(--paper); stroke-width:1.5;" />
        <text :x="mx(p.root)" :y="my(0) + 16" text-anchor="middle" font-size="10.5" font-weight="700" style="fill:var(--ex);">r</text>

        <!-- Active Newton tangent step -->
        <g v-if="activeTangent">
          <line
            :x1="mx(activeTangent.xk)"
            :y1="my(0)"
            :x2="mx(activeTangent.xk)"
            :y2="Math.max(padT, Math.min(H - padB, my(activeTangent.yk)))"
            stroke-dasharray="4,3"
            style="stroke:var(--ink-3); stroke-width:1.3;"
          />
          <line
            :x1="mx(activeTangent.xk)"
            :y1="Math.max(padT, Math.min(H - padB, my(activeTangent.yk)))"
            :x2="Math.max(padL, Math.min(W - padR, mx(activeTangent.xk1)))"
            :y2="my(0)"
            style="stroke:var(--accent); stroke-width:2.4;"
          />
          <circle
            :cx="mx(activeTangent.xk)"
            :cy="Math.max(padT, Math.min(H - padB, my(activeTangent.yk)))"
            r="4.5"
            style="fill:var(--accent);"
          />
        </g>

        <!-- Current Newton iterate on x-axis -->
        <circle
          v-if="curNewton >= p.xMin && curNewton <= p.xMax"
          :cx="mx(curNewton)"
          :cy="my(0)"
          r="5"
          style="fill:var(--accent); stroke:var(--paper); stroke-width:1.6;"
        />
        <text
          v-if="curNewton >= p.xMin && curNewton <= p.xMax"
          :x="mx(curNewton)"
          :y="my(0) - 10"
          text-anchor="middle"
          font-size="10.5"
          font-weight="700"
          style="fill:var(--accent);"
        >x{{ step }}</text>

        <!-- Legend -->
        <text :x="padL + 6" y="14" font-size="10.5" style="fill:var(--ink-2);">
          蓝带=二分当前区间 · 橙线=第 {{ Math.max(1, step) }} 步牛顿切线
        </text>
      </svg>

      <!-- Right: Log10 Error Convergence Comparison -->
      <svg :viewBox="`0 0 ${LW} ${LH}`" style="width:100%; background:var(--vp-c-bg); border:1px solid var(--line); border-radius:10px;">
        <!-- Horizontal grid lines: 10^0, 10^-5, 10^-10, 10^-15 -->
        <g v-for="exp in [0, -5, -10, -15]" :key="exp">
          <line x1="34" :y1="ly(10 ** exp)" :x2="LW - 10" :y2="ly(10 ** exp)" stroke-dasharray="3,3" style="stroke:var(--line);" />
          <text x="30" :y="ly(10 ** exp) + 3" text-anchor="end" font-size="9.5" style="fill:var(--ink-3);">1e{{ exp }}</text>
        </g>
        <!-- x-axis ticks -->
        <text x="34" :y="LH - 8" font-size="9.5" style="fill:var(--ink-3);">k=0</text>
        <text :x="lx(4)" :y="LH - 8" text-anchor="middle" font-size="9.5" style="fill:var(--ink-3);">k=4</text>
        <text :x="lx(8)" :y="LH - 8" text-anchor="end" font-size="9.5" style="fill:var(--ink-3);">k=8</text>

        <!-- Error curves -->
        <path :d="bisectErrPath" fill="none" style="stroke:var(--prin); stroke-width:2;" />
        <path :d="secantErrPath" fill="none" style="stroke:var(--hw); stroke-width:2;" />
        <path :d="newtonErrPath" fill="none" style="stroke:var(--accent); stroke-width:2.5;" />

        <!-- End markers -->
        <circle :cx="lx(step)" :cy="ly(errVal(curBisect.m))" r="3.5" style="fill:var(--prin);" />
        <circle :cx="lx(step)" :cy="ly(errVal(curSecant))" r="3.5" style="fill:var(--hw);" />
        <circle :cx="lx(step)" :cy="ly(errVal(curNewton))" r="4" style="fill:var(--accent);" />

        <!-- Compact legend -->
        <text x="38" y="13" font-size="9.5" font-weight="700" style="fill:var(--accent);">● 牛顿</text>
        <text x="86" y="13" font-size="9.5" font-weight="700" style="fill:var(--hw);">● 割线</text>
        <text x="134" y="13" font-size="9.5" font-weight="700" style="fill:var(--prin);">● 二分</text>
      </svg>
    </div>
  </Widget>
</template>
