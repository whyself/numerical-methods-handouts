<script setup lang="ts">
import { ref, computed } from 'vue'

type TabMode = 'lsq' | 'gs'
type LsqPreset = 'linear' | 'outlier' | 'cheb'

const tab = ref<TabMode>('lsq')
const lsqPreset = ref<LsqPreset>('linear')

// --- Tab 1: Least Squares Fitting & Orthogonality ---
const presets: Record<LsqPreset, { name: string; pts: [number, number][]; note: string }> = {
  linear: {
    name: '经典线性拟合',
    pts: [[-2, -0.7], [-1, 0.3], [0, 1.1], [1, 2.2], [2, 2.8]],
    note: '拖动截距 c 或斜率 m，观察残差竖线长度之和（误差平方）如何变大，且只在最优解处满足法线方程 Aᵀr = 0。',
  },
  outlier: {
    name: '含离群点（L₂ 敏感性）',
    pts: [[-2, -0.6], [-1, 0.2], [0, 1.0], [1, 1.8], [2, 4.4]],
    note: '最右侧的离群点被平方误差强烈放大，把整条最优直线往上“拽”了一截；但法线方程 Aᵀr = 0 依然精确成立！',
  },
  cheb: {
    name: '对称节点数据（正交基直觉）',
    pts: [[-2, 1.8], [-1, 0.4], [0, 0.2], [1, 1.2], [2, 3.0]],
    note: '因为节点关于 0 对称（∑xᵢ = 0），常数列 [1,…,1]ᵀ 与一次列 [x₁,…,x₅]ᵀ 天然正交！改变截距完全不影响最优斜率！',
  },
}

const pts = computed(() => presets[lsqPreset.value].pts)

// Exact OLS solution for y ≈ c + m*x
const ols = computed(() => {
  const p = pts.value
  const n = p.length
  let sx = 0, sy = 0, sxx = 0, sxy = 0
  for (const [x, y] of p) {
    sx += x; sy += y; sxx += x * x; sxy += x * y
  }
  const det = n * sxx - sx * sx
  const c = (sxx * sy - sx * sxy) / det
  const m = (n * sxy - sx * sy) / det
  return { c, m }
})

const useOpt = ref(true)
const userC = ref(1.14)
const userM = ref(0.89)

const curC = computed(() => (useOpt.value ? ols.value.c : userC.value))
const curM = computed(() => (useOpt.value ? ols.value.m : userM.value))

function selectPreset(k: LsqPreset) {
  lsqPreset.value = k
  useOpt.value = true
  userC.value = Number(ols.value.c.toFixed(2))
  userM.value = Number(ols.value.m.toFixed(2))
}

function onManualSlider() {
  useOpt.value = false
}

function snapToOls() {
  useOpt.value = true
  userC.value = Number(ols.value.c.toFixed(2))
  userM.value = Number(ols.value.m.toFixed(2))
}

const lsqMetrics = computed(() => {
  const p = pts.value
  let rss = 0
  let dot1 = 0
  let dotx = 0
  let minRss = 0
  for (const [x, y] of p) {
    const r = y - (curC.value + curM.value * x)
    const rOpt = y - (ols.value.c + ols.value.m * x)
    rss += r * r
    minRss += rOpt * rOpt
    dot1 += r
    dotx += x * r
  }
  return { rss, minRss, dot1, dotx }
})

// Coordinate mapping for Tab 1 SVG (viewBox 0 0 520 220)
function lx(x: number) { return 260 + x * 90 }
function ly(y: number) { return 185 - y * 34 }

// --- Tab 2: Gram-Schmidt (2D vectors + Legendre polynomials) ---
const gsSub = ref<'vec2d' | 'legendre'>('vec2d')
const angleDeg = ref(38) // angle between a1=(1,0) and a2
const a2Len = ref(1.35)

const gs2d = computed(() => {
  const rad = (angleDeg.value * Math.PI) / 180
  const a1: [number, number] = [1.4, 0]
  const a2: [number, number] = [a2Len.value * Math.cos(rad), a2Len.value * Math.sin(rad)]
  const r11 = Math.hypot(a1[0], a1[1])
  const q1: [number, number] = [a1[0] / r11, a1[1] / r11]
  const r12 = q1[0] * a2[0] + q1[1] * a2[1]
  const proj: [number, number] = [r12 * q1[0], r12 * q1[1]]
  const y2: [number, number] = [a2[0] - proj[0], a2[1] - proj[1]]
  const r22 = Math.hypot(y2[0], y2[1])
  const q2: [number, number] = r22 > 1e-6 ? [y2[0] / r22, y2[1] / r22] : [0, 1]

  // Condition number of A = [a1, a2] and A^T A via 2x2 singular values
  const g11 = a1[0] * a1[0] + a1[1] * a1[1]
  const g12 = a1[0] * a2[0] + a1[1] * a2[1]
  const g22 = a2[0] * a2[0] + a2[1] * a2[1]
  const tr = g11 + g22
  const disc = Math.sqrt(Math.max(0, (g11 - g22) ** 2 + 4 * g12 * g12))
  const lamMax = (tr + disc) / 2
  const lamMin = Math.max(1e-9, (tr - disc) / 2)
  const condA = Math.sqrt(lamMax / lamMin)
  const condAtA = lamMax / lamMin

  return { a1, a2, q1, q2, proj, y2, r11, r12, r22, condA, condAtA }
})

function gx(x: number) { return 110 + x * 145 }
function gy(y: number) { return 188 - y * 115 }

// Legendre polynomials on [-1, 1] (Homework #2 Q4)
const legBasis = [
  { name: 'φ₀(x) = 1', color: 'var(--ink-2)', fn: (_x: number) => 1, normSq: '2' },
  { name: 'φ₁(x) = x', color: 'var(--prin)', fn: (x: number) => x, normSq: '2/3' },
  { name: 'φ₂(x) = x² − 1/3', color: 'var(--ex)', fn: (x: number) => x * x - 1 / 3, normSq: '8/45' },
  { name: 'φ₃(x) = x³ − 3/5 x', color: 'var(--accent)', fn: (x: number) => x * x * x - 0.6 * x, normSq: '8/175' },
]

const legPaths = computed(() => {
  return legBasis.map((b) => {
    const ptsStr: string[] = []
    for (let i = 0; i <= 80; i++) {
      const x = -1 + (2 * i) / 80
      const y = b.fn(x)
      const px = 60 + ((x + 1) / 2) * 400
      const py = 115 - y * 78
      ptsStr.push(`${i === 0 ? 'M' : 'L'} ${px.toFixed(1)} ${py.toFixed(1)}`)
    }
    return { ...b, d: ptsStr.join(' ') }
  })
})
</script>

<template>
  <Widget title="最小二乘正交投影 & Gram–Schmidt 正交化实验室（L4 核心 + H2 Q4 / H3 Q1）">
    <div class="ctrl">
      <div class="seg">
        <button type="button" :class="{ on: tab === 'lsq' }" @click="tab = 'lsq'">① 最小二乘与法线方程 Aᵀr = 0</button>
        <button type="button" :class="{ on: tab === 'gs' }" @click="tab = 'gs'">② Gram–Schmidt 正交化与 Legendre 基</button>
      </div>
    </div>

    <!-- TAB 1: LEAST SQUARES -->
    <template v-if="tab === 'lsq'">
      <p class="widget-note">{{ presets[lsqPreset].note }}</p>
      <div class="ctrl">
        <div class="seg">
          <button
            v-for="(val, key) in presets"
            :key="key"
            type="button"
            :class="{ on: lsqPreset === key }"
            @click="selectPreset(key as LsqPreset)"
          >{{ val.name }}</button>
        </div>
        <button type="button" class="btn primary" @click="snapToOls">一键吸附到正交投影解 x̂</button>
      </div>

      <div class="ctrl">
        <label>
          截距 c = {{ curC.toFixed(2) }}
          <input type="range" min="-1" max="3" step="0.02" :value="curC" @input="userC = Number(($event.target as HTMLInputElement).value); onManualSlider()">
        </label>
        <label>
          斜率 m = {{ curM.toFixed(2) }}
          <input type="range" min="-1" max="2.5" step="0.02" :value="curM" @input="userM = Number(($event.target as HTMLInputElement).value); onManualSlider()">
        </label>
      </div>

      <div class="stats">
        <div class="stat">
          <b :class="Math.abs(lsqMetrics.rss - lsqMetrics.minRss) < 0.01 ? 'ok-c' : 'bad-c'">{{ lsqMetrics.rss.toFixed(3) }}</b>
          <span>当前误差平方 ‖Ax − b‖₂²（最小 {{ lsqMetrics.minRss.toFixed(3) }}）</span>
        </div>
        <div class="stat">
          <b :class="Math.abs(lsqMetrics.dot1) < 0.02 ? 'ok-c' : 'bad-c'">{{ lsqMetrics.dot1.toFixed(3) }}</b>
          <span>内积 ⟨a₁, r⟩ = ∑rᵢ（最优=0）</span>
        </div>
        <div class="stat">
          <b :class="Math.abs(lsqMetrics.dotx) < 0.02 ? 'ok-c' : 'bad-c'">{{ lsqMetrics.dotx.toFixed(3) }}</b>
          <span>内积 ⟨a₂, r⟩ = ∑xᵢrᵢ（最优=0）</span>
        </div>
      </div>

      <svg viewBox="0 0 520 225" style="width:100%; background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px; margin-top:8px;">
        <!-- Axes -->
        <line x1="40" :y1="ly(0)" x2="480" :y2="ly(0)" style="stroke: var(--line); stroke-width:1.4;" />
        <line :x1="lx(0)" y1="15" :x2="lx(0)" y2="210" style="stroke: var(--line); stroke-width:1.4;" />
        <text x="466" :y="ly(0) - 6" font-size="11" style="fill: var(--ink-3);">x</text>
        <text :x="lx(0) + 7" y="25" font-size="11" style="fill: var(--ink-3);">y</text>

        <!-- Optimal OLS dashed reference -->
        <line
          :x1="lx(-2.3)" :y1="ly(ols.c + ols.m * (-2.3))"
          :x2="lx(2.3)" :y2="ly(ols.c + ols.m * 2.3)"
          stroke-dasharray="5,5"
          style="stroke: var(--ex); stroke-width:1.8; opacity:0.65;"
        />

        <!-- Current candidate line -->
        <line
          :x1="lx(-2.3)" :y1="ly(curC + curM * (-2.3))"
          :x2="lx(2.3)" :y2="ly(curC + curM * 2.3)"
          style="stroke: var(--accent); stroke-width:2.6;"
        />

        <!-- Residual segments & data points -->
        <g v-for="(pt, idx) in pts" :key="'pt'+idx">
          <line
            :x1="lx(pt[0])" :y1="ly(pt[1])"
            :x2="lx(pt[0])" :y2="ly(curC + curM * pt[0])"
            style="stroke: var(--warn); stroke-width:2.2; stroke-dasharray: 3,2;"
          />
          <circle :cx="lx(pt[0])" :cy="ly(curC + curM * pt[0])" r="3.5" style="fill: var(--accent);" />
          <circle :cx="lx(pt[0])" :cy="ly(pt[1])" r="6" style="fill: var(--prin); stroke: var(--paper); stroke-width:2;" />
        </g>

        <text x="20" y="24" font-size="11.5" style="fill: var(--ex);">— — 虚线：最小二乘最优解 y = {{ ols.c.toFixed(2) }} + {{ ols.m.toFixed(2) }}x</text>
        <text x="20" y="42" font-size="11.5" style="fill: var(--accent);">——— 实线：当前直线 y = {{ curC.toFixed(2) }} + {{ curM.toFixed(2) }}x</text>
      </svg>
    </template>

    <!-- TAB 2: GRAM-SCHMIDT -->
    <template v-else>
      <div class="ctrl">
        <div class="seg">
          <button type="button" :class="{ on: gsSub === 'vec2d' }" @click="gsSub = 'vec2d'">二维向量正交化与近共线陷阱</button>
          <button type="button" :class="{ on: gsSub === 'legendre' }" @click="gsSub = 'legendre'">函数空间正交基：Legendre 多项式（H2 Q4）</button>
        </div>
      </div>

      <template v-if="gsSub === 'vec2d'">
        <p class="widget-note">调小夹角 θ 观察近线性相关（L4 P14–15）：AᵀA 的条件数按 κ(A)² 平方级爆炸，而 QR 避免形成 AᵀA！</p>
        <div class="ctrl">
          <label>
            列向量夹角 θ = {{ angleDeg }}°
            <input type="range" min="4" max="150" step="1" v-model.number="angleDeg">
          </label>
          <label>
            ‖a₂‖₂ = {{ a2Len.toFixed(2) }}
            <input type="range" min="0.7" max="1.6" step="0.05" v-model.number="a2Len">
          </label>
        </div>

        <div class="stats">
          <div class="stat"><b>{{ gs2d.r12.toFixed(2) }}</b><span>投影系数 r₁₂ = ⟨q₁, a₂⟩</span></div>
          <div class="stat"><b>{{ gs2d.r22.toFixed(2) }}</b><span>正交余量 r₂₂ = ‖y₂‖₂</span></div>
          <div class="stat"><b :class="gs2d.condA > 10 ? 'bad-c' : 'ok-c'">{{ gs2d.condA.toFixed(1) }}</b><span>原矩阵条件数 κ₂(A)</span></div>
          <div class="stat"><b :class="gs2d.condAtA > 40 ? 'bad-c' : 'ok-c'">{{ gs2d.condAtA.toFixed(1) }}</b><span>法线方程 κ₂(AᵀA) = κ₂(A)²</span></div>
        </div>

        <svg viewBox="0 0 520 220" style="width:100%; background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px; margin-top:8px;">
          <defs>
            <marker id="m3arrA" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" style="fill:var(--accent);" /></marker>
            <marker id="m3arrQ" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" style="fill:var(--ex);" /></marker>
            <marker id="m3arrY" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" style="fill:var(--prin);" /></marker>
          </defs>
          <!-- Baseline -->
          <line x1="25" :y1="gy(0)" x2="495" :y2="gy(0)" style="stroke: var(--line); stroke-width:1.3;" />
          <line :x1="gx(0)" y1="15" :x2="gx(0)" y2="205" style="stroke: var(--line); stroke-width:1.3;" />

          <!-- Projection drop line -->
          <line
            :x1="gx(gs2d.proj[0])" :y1="gy(gs2d.proj[1])"
            :x2="gx(gs2d.a2[0])" :y2="gy(gs2d.a2[1])"
            style="stroke: var(--prin); stroke-width:2.5;"
            marker-end="url(#m3arrY)"
          />
          <!-- Right angle square -->
          <path
            v-if="gs2d.r22 > 0.12"
            :d="`M ${gx(gs2d.proj[0]) - 10} ${gy(0)} L ${gx(gs2d.proj[0]) - 10} ${gy(0) - 10} L ${gx(gs2d.proj[0])} ${gy(0) - 10}`"
            fill="none"
            style="stroke: var(--hw); stroke-width:1.8;"
          />

          <!-- a1 and a2 -->
          <line :x1="gx(0)" :y1="gy(0)" :x2="gx(gs2d.a1[0])" :y2="gy(gs2d.a1[1])" style="stroke: var(--ink-3); stroke-width:2; stroke-dasharray:4,3;" />
          <line :x1="gx(0)" :y1="gy(0)" :x2="gx(gs2d.a2[0])" :y2="gy(gs2d.a2[1])" style="stroke: var(--accent); stroke-width:2.8;" marker-end="url(#m3arrA)" />

          <!-- Orthonormal q1, q2 -->
          <line :x1="gx(0)" :y1="gy(0)" :x2="gx(gs2d.q1[0])" :y2="gy(gs2d.q1[1])" style="stroke: var(--ex); stroke-width:3.2;" marker-end="url(#m3arrQ)" />
          <line :x1="gx(0)" :y1="gy(0)" :x2="gx(gs2d.q2[0])" :y2="gy(gs2d.q2[1])" style="stroke: var(--ex); stroke-width:3.2;" marker-end="url(#m3arrQ)" />

          <!-- Labels -->
          <text :x="gx(gs2d.q1[0]) - 6" :y="gy(0) + 17" font-size="12" font-weight="700" style="fill: var(--ex);">q₁</text>
          <text :x="gx(0) - 22" :y="gy(gs2d.q2[1]) + 4" font-size="12" font-weight="700" style="fill: var(--ex);">q₂</text>
          <text :x="gx(gs2d.a2[0]) + 8" :y="gy(gs2d.a2[1])" font-size="12" font-weight="700" style="fill: var(--accent);">a₂</text>
          <text :x="gx(gs2d.proj[0]) + 8" :y="(gy(0) + gy(gs2d.a2[1])) / 2" font-size="11.5" font-weight="700" style="fill: var(--prin);">y₂ = a₂ − r₁₂q₁</text>

          <!-- Compact R matrix card -->
          <rect x="355" y="16" width="150" height="72" rx="8" style="fill: var(--bg2); stroke: var(--line);" />
          <text x="366" y="34" font-size="11.5" font-weight="700" style="fill: var(--ink-2);">上三角因子 R：</text>
          <text x="366" y="56" font-size="12" style="fill: var(--ink); font-family: var(--vp-font-family-mono);">[ {{ gs2d.r11.toFixed(2) }},  {{ gs2d.r12.toFixed(2) }} ]</text>
          <text x="366" y="76" font-size="12" style="fill: var(--ink); font-family: var(--vp-font-family-mono);">[ 0.00,  {{ gs2d.r22.toFixed(2) }} ]</text>
        </svg>
      </template>

      <template v-else>
        <p class="widget-note">在未加权内积 ⟨f, g⟩ = ∫₋₁¹ f(x)g(x) dx 下对 {1, x, x², x³} 做 Gram–Schmidt，得到的正是前四阶勒让德（Legendre）正交多项式！奇偶函数天然正交。</p>
        <svg viewBox="0 0 520 225" style="width:100%; background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px; margin-top:4px;">
          <line x1="40" y1="115" x2="480" y2="115" style="stroke: var(--line); stroke-width:1.4;" />
          <line x1="260" y1="15" x2="260" y2="210" style="stroke: var(--line); stroke-width:1.4;" />
          <text x="54" y="130" font-size="11" style="fill: var(--ink-3);">−1</text>
          <text x="458" y="130" font-size="11" style="fill: var(--ink-3);">+1</text>
          <text x="266" y="28" font-size="11" style="fill: var(--ink-3);">y</text>

          <path
            v-for="(p, idx) in legPaths"
            :key="'leg'+idx"
            :d="p.d"
            fill="none"
            :style="{ stroke: p.color, strokeWidth: 2.5 }"
          />
        </svg>
        <div class="stats">
          <div v-for="(b, idx) in legBasis" :key="'ls'+idx" class="stat">
            <b :style="{ color: b.color, fontSize: '14.5px' }">{{ b.name }}</b>
            <span>‖φ{{ idx }}‖² = {{ b.normSq }}（两两内积 = 0）</span>
          </div>
        </div>
      </template>
    </template>
  </Widget>
</template>
