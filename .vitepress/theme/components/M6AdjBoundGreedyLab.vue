<script setup lang="ts">
import { ref, computed } from 'vue'

type SampleKey = 'star' | 'irregular' | 'prism'

interface SampleGraph {
  name: string
  n: number
  edges: [number, number][]
  coords: [number, number][]
  alpha1: number
  note: string
}

const samples: Record<SampleKey, SampleGraph> = {
  star: {
    name: '星图 S₆（6 点，严格不等式）',
    n: 6,
    edges: [[0,1],[0,2],[0,3],[0,4],[0,5]],
    coords: [[160,110],[160,28],[236,80],[208,175],[112,175],[84,80]],
    alpha1: Math.sqrt(5), // 2.2361
    note: '星图把 d_avg < α₁ < d_max 拉得特别开：d_avg = 1.67，α₁ = √5 ≈ 2.24，d_max = 5。贪心算法每次删最小度叶子，能拿到大小为 5 的独立集！'
  },
  irregular: {
    name: '混合不规则图（7 点）',
    n: 7,
    edges: [[0,1],[0,2],[1,2],[1,3],[2,3],[3,4],[4,5],[4,6],[5,6]],
    coords: [[52,110],[112,50],[112,170],[170,110],[230,110],[285,55],[285,165]],
    alpha1: 2.8662,
    note: '观察每一步剩余子图 G\' 的最小度数 d_min(G\')：它永远不超过平均度 d_avg(G\') ≤ α₁(G\') ≤ α₁(G)，因此每轮最多删掉 ⌊α₁⌋ + 1 个点！'
  },
  prism: {
    name: '3-正则三棱柱图（6 点，全取等）',
    n: 6,
    edges: [[0,1],[1,2],[2,0],[3,4],[4,5],[5,3],[0,3],[1,4],[2,5]],
    coords: [[160,34],[88,166],[232,166],[160,72],[122,142],[198,142]],
    alpha1: 3.0,
    note: '连通正则图满足 d_avg = α₁ = d_max = 3，全 1 向量正好就是最大特征向量。下界 |V|/(⌊α₁⌋+1) = 6/4 = 1.5，贪心给出独立集大小 2。'
  }
}

const key = ref<SampleKey>('irregular')
const g = computed(() => samples[key.value])

const dAvg = computed(() => (2 * g.value.edges.length) / g.value.n)
const dMax = computed(() => {
  const deg = new Array(g.value.n).fill(0)
  for (const [u, v] of g.value.edges) { deg[u]++; deg[v]++ }
  return Math.max(...deg)
})
const floorAlpha = computed(() => Math.floor(g.value.alpha1))
const lowerBound = computed(() => g.value.n / (floorAlpha.value + 1))

// Greedy independent set step state
const chosen = ref<number[]>([])
const removed = ref<number[]>([])
const logs = ref<string[]>([])

function reset() {
  chosen.value = []
  removed.value = []
  logs.value = []
}

function switchSample(k: SampleKey) {
  key.value = k
  reset()
}

const activeSet = computed(() => {
  const rem = new Set([...chosen.value, ...removed.value])
  const res: number[] = []
  for (let i = 0; i < g.value.n; i++) if (!rem.has(i)) res.push(i)
  return res
})

const currentDegrees = computed(() => {
  const act = new Set(activeSet.value)
  const deg: Record<number, number> = {}
  for (const u of activeSet.value) deg[u] = 0
  for (const [u, v] of g.value.edges) {
    if (act.has(u) && act.has(v)) {
      deg[u]++
      deg[v]++
    }
  }
  return deg
})

function greedyStep() {
  const act = activeSet.value
  if (act.length === 0) return
  const deg = currentDegrees.value
  // Pick minimum-degree vertex in remaining induced subgraph
  let best = act[0]
  for (const u of act) {
    if (deg[u] < deg[best]) best = u
  }
  const actSet = new Set(act)
  const neighbors: number[] = []
  for (const [u, v] of g.value.edges) {
    if (u === best && actSet.has(v)) neighbors.push(v)
    if (v === best && actSet.has(u)) neighbors.push(u)
  }
  chosen.value = [...chosen.value, best]
  removed.value = [...removed.value, ...neighbors]
  logs.value = [
    ...logs.value,
    `第 ${chosen.value.length} 步：选剩余子图最小度顶点 v${best}（当前度 ${deg[best]} ≤ ⌊α₁⌋ = ${floorAlpha.value}），删去 v${best} 及其 ${neighbors.length} 个邻居（共删 ${1 + neighbors.length} 点）。`
  ]
}

function runAll() {
  reset()
  while (activeSet.value.length > 0) greedyStep()
}

function barX(val: number) {
  const maxV = Math.max(dMax.value, 5)
  return 20 + (val / maxV) * 260
}
</script>

<template>
  <Widget title="邻接矩阵最大特征值上下界与贪心独立集构造（H6 问题 #2）">
    <p class="widget-note">{{ g.note }}</p>
    <div class="ctrl">
      <div class="seg">
        <button type="button" :class="{ on: key === 'star' }" @click="switchSample('star')">星图 S₆</button>
        <button type="button" :class="{ on: key === 'irregular' }" @click="switchSample('irregular')">不规则图</button>
        <button type="button" :class="{ on: key === 'prism' }" @click="switchSample('prism')">3-正则图</button>
      </div>
      <button class="btn primary" type="button" :disabled="activeSet.length === 0" @click="greedyStep">贪心选下一点</button>
      <button class="btn" type="button" @click="runAll">一键跑完</button>
      <button class="btn" type="button" @click="reset">重置</button>
    </div>

    <div class="stats">
      <div class="stat"><b>{{ dAvg.toFixed(2) }}</b><span>平均度 d_avg = R_A(1)</span></div>
      <div class="stat"><b style="color:var(--accent);">{{ g.alpha1.toFixed(3) }}</b><span>最大特征值 α₁</span></div>
      <div class="stat"><b>{{ dMax }}</b><span>最大度 d_max</span></div>
      <div class="stat"><b class="ok-c">{{ chosen.length }} / ≥ {{ lowerBound.toFixed(2) }}</b><span>当前独立集 |I| vs 理论下界</span></div>
    </div>

    <div class="two-col" style="display:grid; grid-template-columns: 1.05fr 1fr; gap: 14px; align-items: start; margin-top: 8px;">
      <svg viewBox="0 0 330 215" style="width:100%; background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px;">
        <line
          v-for="(e, idx) in g.edges"
          :key="'ge'+idx"
          :x1="g.coords[e[0]][0]"
          :y1="g.coords[e[0]][1]"
          :x2="g.coords[e[1]][0]"
          :y2="g.coords[e[1]][1]"
          :style="{
            stroke: (activeSet.includes(e[0]) && activeSet.includes(e[1])) ? 'var(--prin)' : 'var(--line)',
            strokeWidth: (activeSet.includes(e[0]) && activeSet.includes(e[1])) ? 2.2 : 1.2,
            strokeDasharray: (activeSet.includes(e[0]) && activeSet.includes(e[1])) ? 'none' : '4,4'
          }"
        />
        <g v-for="(pt, i) in g.coords" :key="'gn'+i">
          <circle
            :cx="pt[0]"
            :cy="pt[1]"
            r="15"
            :style="{
              fill: chosen.includes(i) ? 'var(--ex)' : removed.includes(i) ? 'var(--bg2)' : 'var(--paper)',
              stroke: chosen.includes(i) ? 'var(--ex)' : removed.includes(i) ? 'var(--line)' : 'var(--accent)',
              strokeWidth: chosen.includes(i) ? 2.5 : 2
            }"
          />
          <text
            :x="pt[0]"
            :y="pt[1] + 4"
            text-anchor="middle"
            font-size="11"
            font-weight="700"
            :style="{ fill: chosen.includes(i) ? '#fff' : removed.includes(i) ? 'var(--ink-3)' : 'var(--ink)' }"
          >
            v{{ i }}
          </text>
          <text
            v-if="activeSet.includes(i)"
            :x="pt[0]"
            :y="pt[1] - 18"
            text-anchor="middle"
            font-size="10"
            style="fill: var(--prin);"
          >
            d={{ currentDegrees[i] }}
          </text>
        </g>
      </svg>

      <div style="display:flex; flex-direction:column; gap:10px;">
        <svg viewBox="0 0 300 72" style="width:100%; background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px;">
          <text x="12" y="18" font-size="11" font-weight="600" style="fill: var(--ink-2);">三明治不等式数轴：d_avg ≤ α₁ ≤ d_max</text>
          <line x1="20" y1="44" x2="280" y2="44" style="stroke: var(--line); stroke-width:2;" />
          <circle :cx="barX(dAvg)" cy="44" r="5.5" style="fill: var(--prin);" />
          <text :x="barX(dAvg)" y="63" text-anchor="middle" font-size="10.5" style="fill: var(--prin);">d_avg</text>
          <circle :cx="barX(g.alpha1)" cy="44" r="6.5" style="fill: var(--accent);" />
          <text :x="barX(g.alpha1)" y="34" text-anchor="middle" font-size="11" font-weight="700" style="fill: var(--accent);">α₁</text>
          <circle :cx="barX(dMax)" cy="44" r="5.5" style="fill: var(--warn);" />
          <text :x="barX(dMax)" y="63" text-anchor="middle" font-size="10.5" style="fill: var(--warn);">d_max</text>
        </svg>

        <div class="out prose" style="min-height: 128px; font-size: 13px;">
          <span class="lbl">算法执行日志（绿=独立集，灰=被删邻居）</span>
          <div v-if="logs.length === 0" class="muted">点击「贪心选下一点」，体验如何利用最小度顶点 ≤ ⌊α₁⌋ 构造保证大小的独立集。</div>
          <div v-for="(ln, idx) in logs" :key="idx" style="margin-top:4px;">{{ ln }}</div>
        </div>
      </div>
    </div>
  </Widget>
</template>
