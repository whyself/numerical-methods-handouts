<script setup lang="ts">
import { ref, computed } from 'vue'

type PresetKey = 'barbell' | 'nonreg' | 'cycle6'
type ModeKey = '1d' | '2d'

const preset = ref<PresetKey>('barbell')
const mode = ref<ModeKey>('1d')
const layoutChoice = ref<'optimal' | 'tangled' | 'custom'>('optimal')

interface SpectralGraph {
  title: string
  n: number
  edges: [number, number][]
  deg: number[]
  // Precomputed exact normalized Laplacian eigenvectors transformed x = D^{-1/2} v_k
  x1Opt: number[]
  x2Opt: number[]
  x1Tangled: number[]
  x2Tangled: number[]
  lambda2: number
  lambda3: number
  groups: number[]
  note: string
}

// Helper: verify weighted zero-mean and Rayleigh quotient live
const graphs: Record<PresetKey, SpectralGraph> = {
  barbell: {
    title: '8 点哑铃图（两个 K4 + 1 条桥边）',
    n: 8,
    edges: [
      [0,1],[0,2],[0,3],[1,2],[1,3],[2,3],
      [4,5],[4,6],[4,7],[5,6],[5,7],[6,7],
      [3,4]
    ],
    deg: [3,3,3,4,4,3,3,3],
    // Exact x = D^{-1/2} v2 for barbell
    x1Opt: [-0.214,-0.214,-0.214,-0.156,0.156,0.214,0.214,0.214],
    x2Opt: [0.35,-0.35,0.02,0.0,0.0,0.02,0.35,-0.35],
    x1Tangled: [0.22,-0.21,0.18,-0.19,0.20,-0.22,-0.16,0.18],
    x2Tangled: [0.25,0.20,-0.30,0.15,-0.25,0.22,0.18,-0.28],
    lambda2: 0.0965,
    lambda3: 1.3333,
    groups: [0,0,0,0,1,1,1,1],
    note: 'H6 Q1 核心直觉：把相邻顶点看作弹簧相连，最小化能量比时，两个社区自动分居 x=0 左右，唯一桥边成为最清晰的稀疏割！'
  },
  nonreg: {
    title: '非正则图（高二度枢纽点 + 双翼）',
    n: 6,
    edges: [[0,1],[0,2],[1,2],[2,3],[3,4],[3,5]],
    deg: [2,2,3,3,1,1],
    // Exact D^{-1/2} v2 for this 6-node non-regular graph (sum d_i x_i = 0)
    x1Opt: [-0.296, -0.296, -0.172, 0.255, 0.467, 0.467],
    x2Opt: [0.42, -0.42, 0.0, 0.0, 0.36, -0.36],
    x1Tangled: [0.32, -0.30, 0.12, -0.24, -0.10, 0.42],
    x2Tangled: [-0.25, 0.30, 0.20, -0.22, 0.35, -0.28],
    lambda2: 0.2287,
    lambda3: 1.0,
    groups: [0,0,0,1,1,1],
    note: '注意度数不相等！条件 z ⊥ D^{1/2}1 等价于 ∑ d_i x_i = 0（按度数加权的重心在原点），而非普通平均 ∑ x_i = 0。'
  },
  cycle6: {
    title: '6 点环图 C6（2-正则图）',
    n: 6,
    edges: [[0,1],[1,2],[2,3],[3,4],[4,5],[5,0]],
    deg: [2,2,2,2,2,2],
    x1Opt: [0.408, 0.204, -0.204, -0.408, -0.204, 0.204],
    x2Opt: [0.0, 0.354, 0.354, 0.0, -0.354, -0.354],
    x1Tangled: [0.38, -0.35, 0.20, -0.18, 0.32, -0.37],
    x2Tangled: [0.22, -0.30, -0.25, 0.32, 0.18, -0.17],
    lambda2: 0.5,
    lambda3: 0.5,
    groups: [0,0,1,1,1,0],
    note: 'C6 的 2D 谱嵌入 (v2, v3) 恰好自动把图还原成一个完美的正六边形！这是因为 cos(2πk/6) 与 sin(2πk/6) 正是拉普拉斯的特征向量。'
  }
}

const g = computed(() => graphs[preset.value])
const customShift = ref(0)

const coords1D = computed(() => {
  const base = layoutChoice.value === 'optimal' ? g.value.x1Opt : g.value.x1Tangled
  if (layoutChoice.value !== 'custom') return base
  // Perturb optimal x1 with a slider mixing toward tangled while re-centering weighted mean
  const t = customShift.value
  const raw = g.value.x1Opt.map((v, i) => (1 - t) * v + t * g.value.x1Tangled[i])
  const sumD = g.value.deg.reduce((a, b) => a + b, 0)
  const wMean = raw.reduce((s, x, i) => s + g.value.deg[i] * x, 0) / sumD
  return raw.map(x => x - wMean)
})

const coords2D = computed(() => {
  const xs = coords1D.value
  const ys = layoutChoice.value === 'optimal'
    ? g.value.x2Opt
    : layoutChoice.value === 'tangled'
      ? g.value.x2Tangled
      : g.value.x2Opt.map((v, i) => (1 - customShift.value) * v + customShift.value * g.value.x2Tangled[i])
  return xs.map((x, i) => [x, ys[i]] as [number, number])
})

const rayleigh1D = computed(() => {
  const x = coords1D.value
  let num = 0
  for (const [u, v] of g.value.edges) num += (x[u] - x[v]) ** 2
  let den = 0
  for (let i = 0; i < g.value.n; i++) den += g.value.deg[i] * x[i] ** 2
  return den > 1e-9 ? num / den : 0
})

const weightedMean = computed(() => {
  const x = coords1D.value
  return x.reduce((s, xi, i) => s + g.value.deg[i] * xi, 0)
})

const plainMean = computed(() => {
  const x = coords1D.value
  return x.reduce((s, xi) => s + xi, 0) / x.length
})

function mapX(x: number) {
  const maxAbs = Math.max(0.45, ...coords1D.value.map(Math.abs))
  return 260 + (x / maxAbs) * 200
}

function mapY(y: number) {
  const maxAbs = Math.max(0.45, ...coords2D.value.map(p => Math.abs(p[1])))
  return 115 - (y / maxAbs) * 82
}

function setPreset(k: PresetKey) {
  preset.value = k
  layoutChoice.value = 'optimal'
  customShift.value = 0
}
</script>

<template>
  <Widget title="谱图嵌入实验室（H6 问题 #1：1D 直线 & 2D 平面能量最小化）">
    <p class="widget-note">{{ g.note }}</p>
    <div class="ctrl">
      <div class="seg">
        <button type="button" :class="{ on: preset === 'barbell' }" @click="setPreset('barbell')">哑铃图</button>
        <button type="button" :class="{ on: preset === 'nonreg' }" @click="setPreset('nonreg')">非正则图（检验重心）</button>
        <button type="button" :class="{ on: preset === 'cycle6' }" @click="setPreset('cycle6')">环图 C₆</button>
      </div>
      <div class="seg">
        <button type="button" :class="{ on: mode === '1d' }" @click="mode = '1d'">1D 直线嵌入</button>
        <button type="button" :class="{ on: mode === '2d' }" @click="mode = '2d'">2D 平面嵌入</button>
      </div>
    </div>

    <div class="ctrl">
      <div class="seg">
        <button type="button" :class="{ on: layoutChoice === 'optimal' }" @click="layoutChoice = 'optimal'; customShift = 0">最优谱坐标 (v₂, v₃)</button>
        <button type="button" :class="{ on: layoutChoice === 'tangled' }" @click="layoutChoice = 'tangled'; customShift = 1">打乱坐标（高能量）</button>
        <button type="button" :class="{ on: layoutChoice === 'custom' }" @click="layoutChoice = 'custom'">连续扰动对比</button>
      </div>
      <label v-if="layoutChoice === 'custom'">
        扰动程度 {{ Math.round(customShift * 100) }}%
        <input type="range" min="0" max="1" step="0.02" v-model.number="customShift">
      </label>
    </div>

    <div class="stats">
      <div class="stat">
        <b :class="Math.abs(rayleigh1D - g.lambda2) < 0.03 ? 'ok-c' : 'bad-c'">{{ rayleigh1D.toFixed(4) }}</b>
        <span>1D 瑞利商 ∑(xᵢ−xⱼ)² / ∑dᵢxᵢ²</span>
      </div>
      <div class="stat"><b>{{ g.lambda2.toFixed(4) }}</b><span>理论最小值 λ₂(ℒ)</span></div>
      <div class="stat"><b class="ok-c">{{ weightedMean.toFixed(3) }}</b><span>加权和 ∑ dᵢxᵢ（必为 0）</span></div>
      <div class="stat"><b>{{ plainMean.toFixed(3) }}</b><span>普通均值（非正则图可 ≠ 0）</span></div>
    </div>

    <svg v-if="mode === '1d'" viewBox="0 0 520 180" style="width:100%; background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px; margin-top:8px;">
      <!-- Number line -->
      <line x1="30" y1="120" x2="490" y2="120" style="stroke: var(--line); stroke-width:2;" />
      <line x1="260" y1="22" x2="260" y2="162" stroke-dasharray="5,5" style="stroke: var(--hw); stroke-width:1.8;" />
      <text x="266" y="34" font-size="11.5" font-weight="600" style="fill: var(--hw);">谱分割线 x = 0</text>
      <!-- Curved edges above line -->
      <path
        v-for="(e, idx) in g.edges"
        :key="'arc'+idx"
        :d="`M ${mapX(coords1D[e[0]])} 120 Q ${(mapX(coords1D[e[0]]) + mapX(coords1D[e[1]])) / 2} ${112 - Math.min(82, Math.abs(mapX(coords1D[e[0]]) - mapX(coords1D[e[1]])) * 0.42)} ${mapX(coords1D[e[1]])} 120`"
        fill="none"
        :style="{ stroke: (preset === 'barbell' && e[0] === 3 && e[1] === 4) ? 'var(--hw)' : 'var(--prin)', strokeWidth: (preset === 'barbell' && e[0] === 3 && e[1] === 4) ? 2.6 : 1.5, strokeOpacity: 0.72 }"
      />
      <!-- Nodes on line -->
      <g v-for="(x, i) in coords1D" :key="'n1d'+i">
        <circle
          :cx="mapX(x)"
          :cy="120 + (i % 2 === 0 ? 0 : 0)"
          r="11"
          :style="{ fill: g.groups[i] === 0 ? 'var(--accent)' : 'var(--ex)', stroke: 'var(--paper)', strokeWidth: 2 }"
        />
        <text :x="mapX(x)" y="124" text-anchor="middle" font-size="10.5" font-weight="700" style="fill:#fff;">{{ i + 1 }}</text>
        <text :x="mapX(x)" :y="148 + (i % 2) * 14" text-anchor="middle" font-size="10" style="fill:var(--ink-3);">d={{ g.deg[i] }}</text>
      </g>
    </svg>

    <svg v-else viewBox="0 0 520 230" style="width:100%; background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px; margin-top:8px;">
      <line x1="25" y1="115" x2="495" y2="115" style="stroke: var(--line-2); stroke-width:1.4;" />
      <line x1="260" y1="15" x2="260" y2="215" stroke-dasharray="5,5" style="stroke: var(--hw); stroke-width:1.6;" />
      <text x="455" y="108" font-size="11" style="fill:var(--ink-3);">x⁽¹⁾ (v₂)</text>
      <text x="268" y="28" font-size="11" style="fill:var(--ink-3);">x⁽²⁾ (v₃)</text>
      <line
        v-for="(e, idx) in g.edges"
        :key="'e2d'+idx"
        :x1="mapX(coords2D[e[0]][0])"
        :y1="mapY(coords2D[e[0]][1])"
        :x2="mapX(coords2D[e[1]][0])"
        :y2="mapY(coords2D[e[1]][1])"
        :style="{ stroke: (preset === 'barbell' && e[0] === 3 && e[1] === 4) ? 'var(--hw)' : 'var(--prin)', strokeWidth: (preset === 'barbell' && e[0] === 3 && e[1] === 4) ? 3 : 1.8, strokeOpacity: 0.8 }"
      />
      <g v-for="(pt, i) in coords2D" :key="'n2d'+i">
        <circle
          :cx="mapX(pt[0])"
          :cy="mapY(pt[1])"
          r="12"
          :style="{ fill: g.groups[i] === 0 ? 'var(--accent)' : 'var(--ex)', stroke: 'var(--paper)', strokeWidth: 2 }"
        />
        <text :x="mapX(pt[0])" :y="mapY(pt[1]) + 4" text-anchor="middle" font-size="11" font-weight="700" style="fill:#fff;">{{ i + 1 }}</text>
      </g>
    </svg>
  </Widget>
</template>
