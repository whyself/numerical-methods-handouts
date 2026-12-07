<script setup lang="ts">
import { ref, computed, onUnmounted } from 'vue'

type ModeKey = 'distinct' | 'equal' | 'opposite' | 'shifted'

const mode = ref<ModeKey>('opposite')
const lam2Ratio = ref(0.6) // for distinct mode: λ1=4, λ2=4*ratio
const shiftQ = ref(2.8)    // for shifted mode on diag(1, 3, 8)
const useRqi = ref(false)  // Rayleigh Quotient Iteration toggle in shifted mode
const initAngleDeg = ref(38)
const step = ref(0)
const playing = ref(false)
let timer: ReturnType<typeof setInterval> | null = null

const modeMeta: Record<ModeKey, { title: string; note: string }> = {
  distinct: {
    title: '严格主特征值 |λ₁| > |λ₂|',
    note: '对比次大比例 |λ₂/λ₁| 对收敛速度的决定作用（L7 P28, P33 & H4 Q3）：把 |λ₂/λ₁| 拉到 0.95 时收敛如蜗牛，降到 0.50 时每步误差减半！'
  },
  equal: {
    title: 'H5 Q4(1)：λ₁ = λ₂ = 3',
    note: '双主特征值同号相等（A = diag(3, 3, 1)）：在 2D 主特征平面内迭代向量直接稳稳收敛到初值投影 α₁v₁ + α₂v₂，它仍是 λ₁ 的特征向量，但极限方向完全依赖初值！'
  },
  opposite: {
    title: 'H5 Q4(2)：λ₁ = +3, λ₂ = −3',
    note: '双主特征值异号等模（A = diag(3, −3, 1)）：偶数步逼近 α₁v₁ + α₂v₂，奇数步逼近 α₁v₁ − α₂v₂！向量在两个方向间永久来回震荡，绝不收敛到 v₁！'
  },
  shifted: {
    title: 'L9 P7：位移逆迭代 vs Rayleigh 商迭代',
    note: '对 A = diag(1, 3, 8) 拖动位移 q：离 q 最近的特征值摇身一变成 (A−qI)⁻¹ 的绝对王者！开启 Rayleigh 商迭代（RQI）亲眼目睹局部三次收敛的恐怖速度！'
  }
}

interface IterState {
  vec: [number, number, number]
  mu: number
  err: number
}

function normalize3(v: [number, number, number]): [number, number, number] {
  const n = Math.hypot(v[0], v[1], v[2])
  if (n < 1e-15) return [1, 0, 0]
  return [v[0] / n, v[1] / n, v[2] / n]
}

const diagEigs = computed<[number, number, number]>(() => {
  if (mode.value === 'distinct') return [4, 4 * lam2Ratio.value, 1]
  if (mode.value === 'equal') return [3, 3, 1]
  if (mode.value === 'opposite') return [3, -3, 1]
  return [1, 3, 8]
})

function initialVector(): [number, number, number] {
  const rad = (initAngleDeg.value * Math.PI) / 180
  if (mode.value === 'shifted') {
    // Include all 3 components like L9 P7
    return normalize3([Math.cos(rad), Math.sin(rad), 0.7])
  }
  return normalize3([Math.cos(rad), Math.sin(rad), 0.45])
}

function rayleighDiag(d: [number, number, number], x: [number, number, number]) {
  return d[0] * x[0] * x[0] + d[1] * x[1] * x[1] + d[2] * x[2] * x[2]
}

// Compute trajectory up to maxSteps
const history = computed<IterState[]>(() => {
  const d = diagEigs.value
  let x = initialVector()
  const out: IterState[] = []

  // Target eigenvector index for error tracking
  let targetIdx = 0
  if (mode.value === 'shifted') {
    const q = shiftQ.value
    const dists = d.map(l => Math.abs(l - q))
    targetIdx = dists.indexOf(Math.min(...dists))
  }

  function calcErr(v: [number, number, number]) {
    if (mode.value === 'equal') {
      // Distance to 2D eigenspace span(e1, e2) is |v[2]|
      return Math.abs(v[2])
    }
    const sign = v[targetIdx] >= 0 ? 1 : -1
    const diff = [
      v[0] - (targetIdx === 0 ? sign : 0),
      v[1] - (targetIdx === 1 ? sign : 0),
      v[2] - (targetIdx === 2 ? sign : 0)
    ]
    return Math.hypot(diff[0], diff[1], diff[2])
  }

  let mu = rayleighDiag(d, x)
  out.push({ vec: x, mu, err: calcErr(x) })

  const total = Math.max(step.value, 1)
  for (let k = 0; k < total; k++) {
    if (mode.value === 'shifted') {
      const q = useRqi.value ? mu : shiftQ.value
      const y: [number, number, number] = [0, 0, 0]
      let singularIdx = -1
      for (let i = 0; i < 3; i++) {
        if (Math.abs(d[i] - q) < 1e-13) {
          singularIdx = i
          break
        }
        y[i] = x[i] / (d[i] - q)
      }
      if (singularIdx >= 0) {
        x = [singularIdx === 0 ? 1 : 0, singularIdx === 1 ? 1 : 0, singularIdx === 2 ? 1 : 0]
      } else {
        x = normalize3(y)
      }
    } else {
      x = normalize3([d[0] * x[0], d[1] * x[1], d[2] * x[2]])
    }
    mu = rayleighDiag(d, x)
    out.push({ vec: x, mu, err: calcErr(x) })
  }
  return out
})

const current = computed(() => history.value[Math.min(step.value, history.value.length - 1)])

const theoryRate = computed(() => {
  const d = diagEigs.value
  if (mode.value === 'distinct') return Math.abs(d[1] / d[0])
  if (mode.value === 'equal') return Math.abs(d[2] / d[0])
  if (mode.value === 'opposite') return 1.0
  const q = shiftQ.value
  const sorted = d.map(l => Math.abs(l - q)).sort((a, b) => a - b)
  if (sorted[1] < 1e-12) return 1
  return sorted[0] / sorted[1]
})

function stopPlay() {
  playing.value = false
  if (timer) {
    clearInterval(timer)
    timer = null
  }
}

function reset() {
  stopPlay()
  step.value = 0
}

function advance(k = 1) {
  step.value = Math.min(40, step.value + k)
}

function togglePlay() {
  if (playing.value) {
    stopPlay()
  } else {
    playing.value = true
    timer = setInterval(() => {
      if (step.value >= 28) {
        stopPlay()
        return
      }
      step.value++
    }, 320)
  }
}

function switchMode(m: ModeKey) {
  mode.value = m
  useRqi.value = false
  reset()
}

// 2D plane projection coordinates: x1 vs x2 (or e2 vs e3 in shifted mode)
const planeAxes = computed(() => {
  if (mode.value === 'shifted') return { i: 1, j: 2, lblX: 'e₂ (λ=3)', lblY: 'e₃ (λ=8)' }
  return { i: 0, j: 1, lblX: 'v₁', lblY: 'v₂' }
})

const trailPoints = computed(() => {
  const { i, j } = planeAxes.value
  const cx = 130, cy = 112, R = 82
  return history.value.slice(0, step.value + 1).map(st => ({
    x: cx + st.vec[i] * R,
    y: cy - st.vec[j] * R
  }))
})

// Log-error polyline points
const errPoly = computed(() => {
  const slice = history.value.slice(0, step.value + 1)
  const maxK = Math.max(10, step.value)
  return slice
    .map((st, k) => {
      const x = 36 + (k / maxK) * 252
      const logE = Math.max(-14, Math.min(0.5, Math.log10(Math.max(1e-15, st.err))))
      const y = 26 + ((0.5 - logE) / 14.5) * 144
      return `${x.toFixed(1)},${y.toFixed(1)}`
    })
    .join(' ')
})

onUnmounted(stopPlay)
</script>

<template>
  <Widget title="幂迭代、双主特征值震荡（H5 Q4）与位移逆迭代实验室">
    <p class="widget-note">{{ modeMeta[mode].note }}</p>

    <div class="ctrl">
      <div class="seg">
        <button type="button" :class="{ on: mode === 'distinct' }" @click="switchMode('distinct')">严格主特征值</button>
        <button type="button" :class="{ on: mode === 'equal' }" @click="switchMode('equal')">λ₁ = λ₂ (H5 Q4.1)</button>
        <button type="button" :class="{ on: mode === 'opposite' }" @click="switchMode('opposite')">λ₁ = −λ₂ (H5 Q4.2)</button>
        <button type="button" :class="{ on: mode === 'shifted' }" @click="switchMode('shifted')">位移逆迭代 / RQI</button>
      </div>
    </div>

    <div class="ctrl">
      <label v-if="mode === 'distinct'">
        |λ₂/λ₁| = <b>{{ lam2Ratio.toFixed(2) }}</b>
        <input type="range" min="0.2" max="0.96" step="0.02" v-model.number="lam2Ratio" @input="reset" />
      </label>
      <label v-if="mode === 'shifted'">
        位移 q = <b>{{ shiftQ.toFixed(2) }}</b>
        <input type="range" min="0.2" max="8.8" step="0.1" v-model.number="shiftQ" @input="reset" />
      </label>
      <label v-if="mode === 'shifted'" style="cursor:pointer;">
        <input type="checkbox" v-model="useRqi" @change="reset" />
        启用 Rayleigh 商迭代（RQI 三次收敛）
      </label>
      <label>
        初值角 θ₀ = <b>{{ initAngleDeg }}°</b>
        <input type="range" min="8" max="82" step="2" v-model.number="initAngleDeg" @input="reset" />
      </label>
    </div>

    <div class="ctrl">
      <button class="btn primary" type="button" @click="advance(1)">迭代 1 步</button>
      <button class="btn" type="button" @click="advance(5)">迭代 5 步</button>
      <button class="btn" type="button" @click="togglePlay">{{ playing ? '暂停' : '自动演示' }}</button>
      <button class="btn" type="button" @click="reset">重置 (k=0)</button>
    </div>

    <div class="stats">
      <div class="stat"><b>k = {{ step }}</b><span>当前迭代步数</span></div>
      <div class="stat"><b style="color:var(--accent);">{{ current.mu.toFixed(5) }}</b><span>Rayleigh 商 μₖ</span></div>
      <div class="stat">
        <b :class="current.err < 1e-3 ? 'ok-c' : mode === 'opposite' ? 'bad-c' : ''">{{ current.err.toExponential(2) }}</b>
        <span>{{ mode === 'equal' ? '到主特征平面距离 |x₃|' : '到目标特征向量误差' }}</span>
      </div>
      <div class="stat">
        <b>{{ useRqi && mode === 'shifted' ? '三次收敛 O(θ³)' : theoryRate.toFixed(3) }}</b>
        <span>{{ mode === 'opposite' ? '渐近衰减比（震荡不衰减）' : '理论衰减因子' }}</span>
      </div>
    </div>

    <div class="two-col" style="display:grid; grid-template-columns: 1fr 1.12fr; gap: 14px; align-items: start; margin-top: 8px;">
      <!-- Left: 2D Vector Orbit on Unit Circle -->
      <div style="background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px; padding:8px 10px;">
        <div style="font-size:12.5px; color:var(--ink-3); margin-bottom:4px;">
          主平面投影轨迹（{{ planeAxes.lblX }} – {{ planeAxes.lblY }} 截面）
        </div>
        <svg viewBox="0 0 260 220" style="width:100%; height:220px;">
          <circle cx="130" cy="112" r="82" fill="none" style="stroke: var(--line); stroke-width:1.4; stroke-dasharray:4,3;" />
          <line x1="26" y1="112" x2="236" y2="112" style="stroke: var(--line); stroke-width:1.3;" />
          <line x1="130" y1="16" x2="130" y2="206" style="stroke: var(--line); stroke-width:1.3;" />
          <text x="220" y="106" font-size="10.5" style="fill: var(--ink-2);">{{ planeAxes.lblX }}</text>
          <text x="136" y="24" font-size="10.5" style="fill: var(--ink-2);">{{ planeAxes.lblY }}</text>

          <!-- Previous orbit jump lines -->
          <polyline
            v-if="trailPoints.length > 1"
            :points="trailPoints.map(p => `${p.x.toFixed(1)},${p.y.toFixed(1)}`).join(' ')"
            fill="none"
            style="stroke: var(--prin); stroke-width:1.6; stroke-dasharray:3,2; opacity:0.65;"
          />
          <circle
            v-for="(pt, idx) in trailPoints"
            :key="'tp'+idx"
            :cx="pt.x"
            :cy="pt.y"
            :r="idx === trailPoints.length - 1 ? 5.5 : 3"
            :style="{
              fill: idx === trailPoints.length - 1 ? 'var(--accent)' : 'var(--prin)',
              opacity: idx === trailPoints.length - 1 ? 1 : 0.45
            }"
          />
          <!-- Current vector arrow -->
          <line
            v-if="trailPoints.length > 0"
            x1="130"
            y1="112"
            :x2="trailPoints[trailPoints.length - 1].x"
            :y2="trailPoints[trailPoints.length - 1].y"
            style="stroke: var(--accent); stroke-width:2.8;"
          />
        </svg>
      </div>

      <!-- Right: Log10 Error Curve & Vector Readout -->
      <div style="display:flex; flex-direction:column; gap:8px;">
        <div style="background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px; padding:8px 10px;">
          <div style="font-size:12.5px; color:var(--ink-3); margin-bottom:4px;">
            对数误差衰减曲线 log₁₀(误差) vs 步数 k
          </div>
          <svg viewBox="0 0 305 186" style="width:100%; height:172px;">
            <line x1="36" y1="26" x2="36" y2="170" style="stroke: var(--line); stroke-width:1.4;" />
            <line x1="36" y1="170" x2="292" y2="170" style="stroke: var(--line); stroke-width:1.4;" />
            <text x="6" y="32" font-size="9.5" style="fill: var(--ink-3);">10⁰</text>
            <text x="4" y="80" font-size="9.5" style="fill: var(--ink-3);">10⁻⁵</text>
            <text x="2" y="130" font-size="9.5" style="fill: var(--ink-3);">10⁻¹⁰</text>
            <text x="2" y="172" font-size="9.5" style="fill: var(--ink-3);">10⁻¹⁴</text>
            <polyline
              v-if="step > 0"
              :points="errPoly"
              fill="none"
              :style="{ stroke: mode === 'opposite' ? 'var(--warn)' : 'var(--ex)', strokeWidth: 2.5 }"
            />
          </svg>
        </div>

        <div class="out" style="font-size:13px;">
          <span class="lbl">当前归一化向量 x⁽ᵏ⁾</span>
          ({{ current.vec[0].toFixed(4) }}, {{ current.vec[1].toFixed(4) }}, {{ current.vec[2].toFixed(4) }})ᵀ
        </div>
      </div>
    </div>
  </Widget>
</template>
