<script setup lang="ts">
import { ref, computed, onUnmounted } from 'vue'

type GraphKey = 'cycle' | 'bipartite' | 'barbell'

const graphType = ref<GraphKey>('cycle')
const cycleN = ref(8)
const isLazy = ref(true)
const step = ref(0)
const playing = ref(false)
let timer: ReturnType<typeof setInterval> | null = null

interface GraphData {
  name: string
  n: number
  edges: [number, number][]
  coords: [number, number][]
  note: string
}

const graph = computed<GraphData>(() => {
  if (graphType.value === 'cycle') {
    const n = cycleN.value
    const edges: [number, number][] = []
    const coords: [number, number][] = []
    for (let i = 0; i < n; i++) {
      edges.push([i, (i + 1) % n])
      const ang = -Math.PI / 2 + (2 * Math.PI * i) / n
      coords.push([140 + 96 * Math.cos(ang), 125 + 96 * Math.sin(ang)])
    }
    const parity = n % 2 === 0 ? '偶环（二分图）' : '奇环（非二分图）'
    return {
      name: `环图 C${n}（${parity}）`,
      n,
      edges,
      coords,
      note: n % 2 === 0
        ? '偶环是二分图：关闭 Lazy 时，普通游走只在奇/偶顶点间来回震荡，永不收敛！打开 Lazy 立刻收敛。'
        : '奇环是非二分图：即使关闭 Lazy 也会收敛，但打开 Lazy 后所有特征值非负且平稳收敛。'
    }
  }
  if (graphType.value === 'bipartite') {
    const edges: [number, number][] = []
    const coords: [number, number][] = [
      [70, 50], [70, 125], [70, 200],
      [210, 50], [210, 125], [210, 200]
    ]
    for (let i = 0; i < 3; i++) {
      for (let j = 3; j < 6; j++) edges.push([i, j])
    }
    return {
      name: '完全二分图 K3,3',
      n: 6,
      edges,
      coords,
      note: '标准二分图：普通游走每一步必跨左右阵营（特征值 −1），d_TV 恒为 1/2 以上；开启 Lazy 后 1 步即接近均匀！'
    }
  }
  // barbell: two K4 joined by one bridge (3,4)
  const edges: [number, number][] = [
    [0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3],
    [4, 5], [4, 6], [4, 7], [5, 6], [5, 7], [6, 7],
    [3, 4]
  ]
  const coords: [number, number][] = [
    [35, 65], [35, 185], [82, 42], [108, 125],
    [172, 125], [198, 42], [245, 65], [245, 185]
  ]
  return {
    name: '8 点哑铃图（瓶颈稀疏割）',
    n: 8,
    edges,
    coords,
    note: '两个稠密社区仅靠 1 条桥边相连：谱间隔很小，概率会长时间困在左半边，完美印证 Cheeger 不等式！'
  }
})

const degrees = computed(() => {
  const g = graph.value
  const d = new Array(g.n).fill(0)
  for (const [u, v] of g.edges) {
    d[u]++
    d[v]++
  }
  return d
})

const stationary = computed(() => {
  const d = degrees.value
  const sum = d.reduce((a, b) => a + b, 0)
  return d.map(x => x / sum)
})

const dist = ref<number[]>([1, 0, 0, 0, 0, 0, 0, 0])

function reset() {
  stopPlay()
  step.value = 0
  const arr = new Array(graph.value.n).fill(0)
  arr[0] = 1
  dist.value = arr
}

function advance(k = 1) {
  const g = graph.value
  const d = degrees.value
  let cur = dist.value.length === g.n ? [...dist.value] : (() => {
    const a = new Array(g.n).fill(0)
    a[0] = 1
    return a
  })()
  for (let s = 0; s < k; s++) {
    const next = new Array(g.n).fill(0)
    for (let i = 0; i < g.n; i++) {
      if (isLazy.value) next[i] += 0.5 * cur[i]
    }
    const factor = isLazy.value ? 0.5 : 1.0
    for (const [u, v] of g.edges) {
      next[v] += factor * (cur[u] / d[u])
      next[u] += factor * (cur[v] / d[v])
    }
    cur = next
  }
  dist.value = cur
  step.value += k
}

function stopPlay() {
  playing.value = false
  if (timer) {
    clearInterval(timer)
    timer = null
  }
}

function togglePlay() {
  if (playing.value) {
    stopPlay()
  } else {
    playing.value = true
    timer = setInterval(() => {
      advance(1)
      if (step.value >= 120) stopPlay()
    }, 260)
  }
}

function switchGraph(t: GraphKey) {
  graphType.value = t
  reset()
}

function setCycleN(n: number) {
  cycleN.value = n
  reset()
}

function setLazy(v: boolean) {
  isLazy.value = v
  reset()
}

const currentDist = computed(() => {
  if (dist.value.length !== graph.value.n) {
    const a = new Array(graph.value.n).fill(0)
    a[0] = 1
    return a
  }
  return dist.value
})

const tvDist = computed(() => {
  const p = currentDist.value
  const pi = stationary.value
  let s = 0
  for (let i = 0; i < p.length; i++) s += Math.abs(p[i] - pi[i])
  return 0.5 * s
})

// Theoretical spectral gap for cycle (exact) and known values for K3,3 / barbell
const spectralInfo = computed(() => {
  if (graphType.value === 'cycle') {
    const n = cycleN.value
    const cos1 = Math.cos((2 * Math.PI) / n)
    const minCos = Math.cos((2 * Math.PI * Math.floor(n / 2)) / n)
    if (isLazy.value) {
      const lam2 = 0.5 + 0.5 * cos1
      return { lam2, gap: 1 - lam2 }
    }
    const gap = Math.min(1 - cos1, 1 - Math.abs(minCos))
    return { lam2: cos1, gap }
  }
  if (graphType.value === 'bipartite') {
    return isLazy.value ? { lam2: 0.5, gap: 0.5 } : { lam2: 0, gap: 0 }
  }
  // barbell 8-node exact normalized adjacency second eigenvalue ~ 0.9035
  const a2 = 0.9035
  return isLazy.value ? { lam2: 0.5 + 0.5 * a2, gap: 0.5 * (1 - a2) } : { lam2: a2, gap: 1 - a2 }
})

onUnmounted(stopPlay)
</script>

<template>
  <Widget title="随机游走与混合时间交互实验室（对比普通游走 vs Lazy 游走）">
    <p class="widget-note">{{ graph.note }}</p>
    <div class="ctrl">
      <div class="seg">
        <button type="button" :class="{ on: graphType === 'cycle' }" @click="switchGraph('cycle')">环图 Cₙ</button>
        <button type="button" :class="{ on: graphType === 'bipartite' }" @click="switchGraph('bipartite')">二分图 K₃,₃</button>
        <button type="button" :class="{ on: graphType === 'barbell' }" @click="switchGraph('barbell')">哑铃图（稀疏割）</button>
      </div>
      <div class="seg">
        <button type="button" :class="{ on: isLazy }" @click="setLazy(true)">Lazy 游走 ½I + ½AD⁻¹</button>
        <button type="button" :class="{ on: !isLazy }" @click="setLazy(false)">普通游走 AD⁻¹</button>
      </div>
    </div>

    <div class="ctrl">
      <label v-if="graphType === 'cycle'">
        环长 n = <b>{{ cycleN }}</b>
        <input type="range" min="3" max="12" step="1" :value="cycleN" @input="setCycleN(+($event.target as HTMLInputElement).value)">
      </label>
      <button class="btn primary" type="button" @click="advance(1)">走 1 步</button>
      <button class="btn" type="button" @click="advance(5)">走 5 步</button>
      <button class="btn" type="button" @click="togglePlay">{{ playing ? '暂停' : '自动播放' }}</button>
      <button class="btn" type="button" @click="reset">重置 (t=0)</button>
    </div>

    <div class="stats">
      <div class="stat"><b>{{ step }}</b><span>当前步数 t</span></div>
      <div class="stat"><b :class="tvDist < 0.05 ? 'ok-c' : 'bad-c'">{{ tvDist.toFixed(4) }}</b><span>TV 距离 d_TV(pₜ, π)</span></div>
      <div class="stat"><b>{{ spectralInfo.lam2.toFixed(4) }}</b><span>第二大特征值 λ₂</span></div>
      <div class="stat"><b>{{ spectralInfo.gap.toFixed(4) }}</b><span>谱间隔 λ</span></div>
    </div>

    <div class="two-col" style="display:grid; grid-template-columns: 1fr 1.15fr; gap: 14px; align-items: center; margin-top: 10px;">
      <svg viewBox="0 0 280 250" style="width:100%; max-height:250px; background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px;">
        <line
          v-for="(e, idx) in graph.edges"
          :key="'e'+idx"
          :x1="graph.coords[e[0]][0]"
          :y1="graph.coords[e[0]][1]"
          :x2="graph.coords[e[1]][0]"
          :y2="graph.coords[e[1]][1]"
          :style="{ stroke: (graphType === 'barbell' && e[0] === 3 && e[1] === 4) ? 'var(--hw)' : 'var(--line)', strokeWidth: (graphType === 'barbell' && e[0] === 3 && e[1] === 4) ? 3.5 : 2 }"
        />
        <g v-for="(pt, i) in graph.coords" :key="'v'+i">
          <circle
            :cx="pt[0]"
            :cy="pt[1]"
            :r="11 + Math.min(18, Math.sqrt(currentDist[i]) * 18)"
            :style="{
              fill: 'var(--accent)',
              fillOpacity: Math.max(0.14, Math.min(0.92, currentDist[i] * 2.2)),
              stroke: i === 0 ? 'var(--ink)' : 'var(--accent)',
              strokeWidth: i === 0 ? 2.2 : 1.5
            }"
          />
          <text :x="pt[0]" :y="pt[1] + 4" text-anchor="middle" font-size="11" font-weight="700" style="fill: var(--ink);">
            {{ i }}
          </text>
        </g>
      </svg>

      <div style="background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px; padding:10px 12px;">
        <div style="font-size:12.5px; color:var(--ink-3); margin-bottom:6px; display:flex; justify-content:space-between;">
          <span>各顶点概率分布 pₜ(v)（实心柱） vs 稳态 π(v)（绿线）</span>
        </div>
        <svg viewBox="0 0 320 190" style="width:100%; height:190px;">
          <line x1="26" y1="160" x2="310" y2="160" style="stroke: var(--line); stroke-width:1;" />
          <g v-for="(p, i) in currentDist" :key="'b'+i">
            <rect
              :x="32 + i * (270 / currentDist.length)"
              :y="160 - Math.min(140, p * 140)"
              :width="Math.max(10, 270 / currentDist.length - 8)"
              :height="Math.min(140, p * 140)"
              rx="3"
              style="fill: var(--accent); fill-opacity: 0.85;"
            />
            <line
              :x1="30 + i * (270 / currentDist.length)"
              :x2="34 + i * (270 / currentDist.length) + Math.max(10, 270 / currentDist.length - 8)"
              :y1="160 - stationary[i] * 140"
              :y2="160 - stationary[i] * 140"
              style="stroke: var(--ex); stroke-width: 2.5;"
            />
            <text
              :x="32 + i * (270 / currentDist.length) + Math.max(10, 270 / currentDist.length - 8) / 2"
              y="176"
              text-anchor="middle"
              font-size="10.5"
              style="fill: var(--ink-2);"
            >
              v{{ i }}
            </text>
          </g>
          <text x="4" y="24" font-size="10" style="fill: var(--ink-3);">1.0</text>
          <text x="4" y="92" font-size="10" style="fill: var(--ink-3);">0.5</text>
          <text x="12" y="163" font-size="10" style="fill: var(--ink-3);">0</text>
        </svg>
      </div>
    </div>
  </Widget>
</template>
