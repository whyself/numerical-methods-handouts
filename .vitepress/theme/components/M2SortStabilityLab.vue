<script setup lang="ts">
import { ref, computed } from 'vue'

// A4 Q8: Stability of Sorting — uncrossing any inversion pair strictly decreases L2^2 distance
interface Preset {
  name: string
  x: number[]
  y: number[]
}

const presets: Preset[] = [
  { name: '经典交叉（5 维）', x: [1, 3, 5, 7, 9], y: [8.5, 2.0, 9.2, 4.0, 6.2] },
  { name: '完全反序（5 维）', x: [1.5, 3.2, 5.0, 7.1, 8.8], y: [9.0, 7.4, 5.1, 2.8, 1.2] },
  { name: '局部扰动（5 维）', x: [2.0, 4.0, 5.5, 7.5, 9.0], y: [3.8, 2.2, 6.0, 8.8, 7.1] }
]

const presetIdx = ref(0)
// We keep x sorted (since relabeling indices doesn't change ||X-Y||), and track permutation of y
const xArr = ref<number[]>([...presets[0].x])
const yArr = ref<number[]>([...presets[0].y])
const lastSwap = ref<[number, number] | null>(null)
const swapCount = ref(0)

function loadPreset(idx: number) {
  presetIdx.value = idx
  xArr.value = [...presets[idx].x]
  yArr.value = [...presets[idx].y]
  lastSwap.value = null
  swapCount.value = 0
}

const inversions = computed(() => {
  const pairs: [number, number][] = []
  for (let i = 0; i < yArr.value.length; i++) {
    for (let j = i + 1; j < yArr.value.length; j++) {
      if (yArr.value[i] > yArr.value[j]) pairs.push([i, j])
    }
  }
  return pairs
})

const l2Sq = computed(() => {
  let s = 0
  for (let i = 0; i < xArr.value.length; i++) s += (xArr.value[i] - yArr.value[i]) ** 2
  return s
})

const l1Dist = computed(() => {
  let s = 0
  for (let i = 0; i < xArr.value.length; i++) s += Math.abs(xArr.value[i] - yArr.value[i])
  return s
})

const sortedL2Sq = computed(() => {
  const sy = [...yArr.value].sort((a, b) => a - b)
  let s = 0
  for (let i = 0; i < xArr.value.length; i++) s += (xArr.value[i] - sy[i]) ** 2
  return s
})

function uncrossOne() {
  const inv = inversions.value
  if (inv.length === 0) return
  const [i, j] = inv[0]
  const next = [...yArr.value]
  const tmp = next[i]
  next[i] = next[j]
  next[j] = tmp
  yArr.value = next
  lastSwap.value = [i, j]
  swapCount.value++
}

function uncrossAll() {
  yArr.value = [...yArr.value].sort((a, b) => a - b)
  lastSwap.value = null
  swapCount.value++
}

function mapX(v: number) {
  return 45 + (v / 10) * 430
}
</script>

<template>
  <Widget title="排序稳定性几何实验室（A4 问题 #8：解开一对交叉连线，平方距离必下降）">
    <p class="widget-note">
      将 X 按升序排在上数轴、Y 按配对画在下数轴。只要存在逆序对 (i, j)（连线交叉），交换 yᵢ 与 yⱼ 解开交叉后，由 2(xⱼ − xᵢ)(yᵢ − yⱼ) > 0，平方距离 ‖X − Y‖₂² 必严格变小！
    </p>

    <div class="ctrl">
      <div class="seg">
        <button v-for="(p, idx) in presets" :key="p.name" type="button" :class="{ on: presetIdx === idx }" @click="loadPreset(idx)">
          {{ p.name }}
        </button>
      </div>
      <button class="btn primary" type="button" :disabled="inversions.length === 0" @click="uncrossOne">
        解开一对交叉连线
      </button>
      <button class="btn" type="button" :disabled="inversions.length === 0" @click="uncrossAll">全部排好序</button>
      <button class="btn" type="button" @click="loadPreset(presetIdx)">重置</button>
    </div>

    <div class="stats">
      <div class="stat"><b :class="inversions.length === 0 ? 'ok-c' : 'bad-c'">{{ inversions.length }}</b><span>当前交叉（逆序对数）</span></div>
      <div class="stat"><b>{{ Math.sqrt(l2Sq).toFixed(3) }}</b><span>当前 ‖X − Y‖₂（平方 {{ l2Sq.toFixed(2) }}）</span></div>
      <div class="stat"><b class="ok-c">{{ Math.sqrt(sortedL2Sq).toFixed(3) }}</b><span>排序后下界 ‖sort(X)−sort(Y)‖₂</span></div>
      <div class="stat"><b>{{ l1Dist.toFixed(2) }}</b><span>当前 L₁ 距离 ‖X − Y‖₁</span></div>
    </div>

    <svg viewBox="0 0 520 175" style="width:100%; background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px; margin-top:8px;">
      <!-- Top & bottom number lines -->
      <line x1="35" y1="44" x2="485" y2="44" style="stroke: var(--line); stroke-width:2;" />
      <line x1="35" y1="134" x2="485" y2="134" style="stroke: var(--line); stroke-width:2;" />
      <text x="12" y="48" font-size="12" font-weight="700" style="fill: var(--prin);">X</text>
      <text x="12" y="138" font-size="12" font-weight="700" style="fill: var(--accent);">Y</text>

      <!-- Pairing lines -->
      <line
        v-for="(xv, i) in xArr"
        :key="'ln'+i"
        :x1="mapX(xv)"
        y1="44"
        :x2="mapX(yArr[i])"
        y2="134"
        :style="{
          stroke: (lastSwap && (lastSwap[0] === i || lastSwap[1] === i))
            ? 'var(--ex)'
            : (inversions.some(([a,b]) => a === i || b === i) ? 'var(--warn)' : 'var(--ex)'),
          strokeWidth: (lastSwap && (lastSwap[0] === i || lastSwap[1] === i)) ? 3.2 : 2.2,
          strokeOpacity: 0.85
        }"
      />

      <!-- X dots -->
      <g v-for="(xv, i) in xArr" :key="'x'+i">
        <circle :cx="mapX(xv)" cy="44" r="6.5" style="fill: var(--prin); stroke: var(--paper); stroke-width:1.8;" />
        <text :x="mapX(xv)" y="26" text-anchor="middle" font-size="10.5" style="fill: var(--ink-2);">{{ xv.toFixed(1) }}</text>
      </g>

      <!-- Y dots -->
      <g v-for="(yv, i) in yArr" :key="'y'+i">
        <circle :cx="mapX(yv)" cy="134" r="6.5" style="fill: var(--accent); stroke: var(--paper); stroke-width:1.8;" />
        <text :x="mapX(yv)" y="158" text-anchor="middle" font-size="10.5" style="fill: var(--ink-2);">{{ yv.toFixed(1) }}</text>
      </g>
    </svg>
  </Widget>
</template>
