<script setup lang="ts">
import { ref, computed } from 'vue'

const a = ref(0.25)
const b = ref(0.42)

// Error e(x) = |x| - (a*x + b) is piecewise linear on [-1,0] and [0,1],
// so extrema occur strictly at x in {-1, 0, 1}!
const eNeg1 = computed(() => 1 + a.value - b.value)
const eZero = computed(() => -b.value)
const ePos1 = computed(() => 1 - a.value - b.value)

const maxErr = computed(() => Math.max(Math.abs(eNeg1.value), Math.abs(eZero.value), Math.abs(ePos1.value)))
const isOptimal = computed(() => Math.abs(a.value) < 0.005 && Math.abs(b.value - 0.5) < 0.005)

const worstPt = computed(() => {
  const arr = [
    { x: -1, e: eNeg1.value },
    { x: 0, e: eZero.value },
    { x: 1, e: ePos1.value },
  ]
  arr.sort((u, v) => Math.abs(v.e) - Math.abs(u.e))
  return arr[0]
})

function setPreset(na: number, nb: number) {
  a.value = na
  b.value = nb
}

// Left SVG: y = |x| and y = ax + b with minimax corridor (340 x 235)
const W = 340
const H = 235
const pL = 34
const pR = 16
const pT = 16
const pB = 26

function mx(x: number): number {
  return pL + ((x + 1) / 2) * (W - pL - pR)
}
function my(y: number, ymin = -0.35, ymax = 1.45): number {
  return pT + ((ymax - y) / (ymax - ymin)) * (H - pT - pB)
}

// Right SVG: error curve e(x) = |x| - (ax+b) on [-1,1] (310 x 235)
const W2 = 310
function mx2(x: number): number {
  return 38 + ((x + 1) / 2) * (W2 - 54)
}
function my2(y: number): number {
  const ymax = 1.25
  const ymin = -1.25
  const clamped = Math.max(ymin, Math.min(ymax, y))
  return pT + ((ymax - clamped) / (ymax - ymin)) * (H - pT - pB)
}

const bandPolygon = computed(() => {
  const E = maxErr.value
  const yLTop = -a.value + b.value + E
  const yRTop = a.value + b.value + E
  const yRBot = a.value + b.value - E
  const yLBot = -a.value + b.value - E
  return `${mx(-1)},${my(yLTop)} ${mx(1)},${my(yRTop)} ${mx(1)},${my(yRBot)} ${mx(-1)},${my(yLBot)}`
})

const diagnosis = computed(() => {
  if (isOptimal.value) {
    return '完美等振荡！三处关键点误差严格交替为 +0.5, −0.5, +0.5，任何微调 a 或 b 都会把其中至少一端顶过 0.5！'
  }
  if (Math.abs(a.value) >= 0.005) {
    return `斜率 a = ${a.value.toFixed(2)} ≠ 0 破坏了左右对称：左端误差 ${eNeg1.value >= 0 ? '+' : ''}${eNeg1.value.toFixed(2)} 与右端误差 ${ePos1.value >= 0 ? '+' : ''}${ePos1.value.toFixed(2)} 一高一低，最坏误差 (${maxErr.value.toFixed(3)}) 必然严格大于 0.5！`
  }
  return `斜率已归零（a=0），但截距 b = ${b.value.toFixed(2)} ≠ 0.5：${b.value < 0.5 ? '直线偏低，左右两端误差冲高' : '直线偏高，原点 x=0 处误差冲高'}，把 b 调到 0.50 即可三点平衡！`
})
</script>

<template>
  <Widget title="|x| 在 [−1, 1] 上的最优线性一致逼近实验室（直击 Homework #4 问题 #1）">
    <p class="widget-note">{{ diagnosis }}</p>

    <div class="ctrl">
      <label>
        斜率 a = <b>{{ a.toFixed(2) }}</b>
        <input type="range" min="-0.8" max="0.8" step="0.01" v-model.number="a" />
      </label>
      <label>
        截距 b = <b>{{ b.toFixed(2) }}</b>
        <input type="range" min="0.0" max="1.0" step="0.01" v-model.number="b" />
      </label>
      <button class="btn primary" type="button" @click="setPreset(0, 0.5)">全局最优解 (a=0, b=0.5)</button>
      <button class="btn" type="button" @click="setPreset(0.3, 0.5)">斜率偏斜反例</button>
      <button class="btn" type="button" @click="setPreset(0, 0.25)">截距偏低反例</button>
    </div>

    <div class="stats">
      <div class="stat">
        <b :class="isOptimal ? 'ok-c' : 'bad-c'">{{ maxErr.toFixed(3) }}</b>
        <span>‖|x| − (ax+b)‖∞（下界 0.500）</span>
      </div>
      <div class="stat">
        <b>{{ eNeg1 >= 0 ? '+' : '' }}{{ eNeg1.toFixed(3) }}</b>
        <span>e(−1) = 1 + a − b</span>
      </div>
      <div class="stat">
        <b>{{ eZero >= 0 ? '+' : '' }}{{ eZero.toFixed(3) }}</b>
        <span>e(0) = −b</span>
      </div>
      <div class="stat">
        <b>{{ ePos1 >= 0 ? '+' : '' }}{{ ePos1.toFixed(3) }}</b>
        <span>e(+1) = 1 − a − b</span>
      </div>
    </div>

    <div class="two-col" style="display:grid; grid-template-columns: 1.08fr 1fr; gap: 14px; margin-top: 10px;">
      <!-- Left: |x| and ax+b -->
      <div style="background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px; padding:10px;">
        <div style="font-size:12.5px; color:var(--ink-3); margin-bottom:4px;">
          函数 |x|（实线）与候选直线 P₁(x) = ax + b（橙线）+ 误差走廊
        </div>
        <svg :viewBox="`0 0 ${W} ${H}`" style="width:100%; height:auto; display:block;">
          <defs>
            <clipPath id="m2-abs-clip">
              <rect :x="pL" :y="pT" :width="W - pL - pR" :height="H - pT - pB" />
            </clipPath>
          </defs>
          <line :x1="pL" :y1="my(0)" :x2="W - pR" :y2="my(0)" style="stroke: var(--line); stroke-width:1.2;" />
          <line :x1="mx(0)" :y1="pT" :x2="mx(0)" :y2="H - pB" style="stroke: var(--line); stroke-width:1.2;" />
          <rect :x="pL" :y="pT" :width="W - pL - pR" :height="H - pT - pB" fill="none" style="stroke: var(--line); stroke-width:1;" />

          <g clip-path="url(#m2-abs-clip)">
            <!-- Minimax band -->
            <polygon :points="bandPolygon" :style="{ fill: isOptimal ? 'var(--ex)' : 'var(--accent)', fillOpacity: 0.12 }" />
            <!-- |x| curve -->
            <polyline :points="`${mx(-1)},${my(1)} ${mx(0)},${my(0)} ${mx(1)},${my(1)}`" fill="none" style="stroke: var(--prin); stroke-width:2.6;" />
            <!-- P1(x) line -->
            <line :x1="mx(-1)" :y1="my(-a + b)" :x2="mx(1)" :y2="my(a + b)" style="stroke: var(--accent); stroke-width:2.5;" />
            <!-- 3 vertical error bars at -1, 0, 1 -->
            <line
              v-for="pt in [{ x: -1, fy: 1, py: -a + b, e: eNeg1 }, { x: 0, fy: 0, py: b, e: eZero }, { x: 1, fy: 1, py: a + b, e: ePos1 }]"
              :key="pt.x"
              :x1="mx(pt.x)"
              :y1="my(pt.fy)"
              :x2="mx(pt.x)"
              :y2="my(pt.py)"
              :style="{
                stroke: Math.abs(Math.abs(pt.e) - maxErr) < 0.005 ? (isOptimal ? 'var(--ex)' : 'var(--warn)') : 'var(--ink-3)',
                strokeWidth: Math.abs(Math.abs(pt.e) - maxErr) < 0.005 ? 3.2 : 1.8,
                strokeDasharray: Math.abs(Math.abs(pt.e) - maxErr) < 0.005 ? 'none' : '3 2'
              }"
            />
            <circle :cx="mx(-1)" :cy="my(1)" r="3.5" style="fill: var(--prin);" />
            <circle :cx="mx(0)" :cy="my(0)" r="3.5" style="fill: var(--prin);" />
            <circle :cx="mx(1)" :cy="my(1)" r="3.5" style="fill: var(--prin);" />
          </g>

          <text :x="mx(-1)" :y="H - 8" text-anchor="middle" font-size="10.5" style="fill:var(--ink-3);">-1</text>
          <text :x="mx(0)" :y="H - 8" text-anchor="middle" font-size="10.5" style="fill:var(--ink-3);">0</text>
          <text :x="mx(1)" :y="H - 8" text-anchor="middle" font-size="10.5" style="fill:var(--ink-3);">+1</text>
          <text :x="pL - 5" :y="my(1) + 4" text-anchor="end" font-size="10" style="fill:var(--ink-3);">1.0</text>
          <text :x="pL - 5" :y="my(0.5) + 4" text-anchor="end" font-size="10" style="fill:var(--ink-3);">0.5</text>
          <text :x="pL - 5" :y="my(0) + 4" text-anchor="end" font-size="10" style="fill:var(--ink-3);">0</text>
        </svg>
      </div>

      <!-- Right: Error function e(x) -->
      <div style="background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px; padding:10px;">
        <div style="font-size:12.5px; color:var(--ink-3); margin-bottom:4px;">
          误差折线 e(x) = |x| − (ax + b) 与 ±0.5 等振荡基准线
        </div>
        <svg :viewBox="`0 0 ${W2} ${H}`" style="width:100%; height:auto; display:block;">
          <line x1="38" :y1="my2(0)" :x2="W2 - 16" :y2="my2(0)" style="stroke: var(--line); stroke-width:1.2;" />
          <line :x1="mx2(0)" :y1="pT" :x2="mx2(0)" :y2="H - pB" style="stroke: var(--line); stroke-width:1;" />
          <!-- +-0.5 guidelines -->
          <line x1="38" :y1="my2(0.5)" :x2="W2 - 16" :y2="my2(0.5)" style="stroke: var(--ex); stroke-width:1.3; stroke-dasharray: 4 3;" />
          <line x1="38" :y1="my2(-0.5)" :x2="W2 - 16" :y2="my2(-0.5)" style="stroke: var(--ex); stroke-width:1.3; stroke-dasharray: 4 3;" />

          <!-- Error curve -->
          <polyline
            :points="`${mx2(-1)},${my2(eNeg1)} ${mx2(0)},${my2(eZero)} ${mx2(1)},${my2(ePos1)}`"
            fill="none"
            :style="{ stroke: isOptimal ? 'var(--ex)' : 'var(--warn)', strokeWidth: 2.6 }"
          />

          <circle
            v-for="pt in [{ x: -1, e: eNeg1 }, { x: 0, e: eZero }, { x: 1, e: ePos1 }]"
            :key="'e'+pt.x"
            :cx="mx2(pt.x)"
            :cy="my2(pt.e)"
            r="4.5"
            :style="{ fill: pt.x === worstPt.x && !isOptimal ? 'var(--warn)' : 'var(--ex)', stroke: 'var(--vp-c-bg)', strokeWidth: 1.5 }"
          />

          <text x="34" :y="my2(0.5) + 4" text-anchor="end" font-size="10" style="fill:var(--ex);">+0.5</text>
          <text x="34" :y="my2(0) + 4" text-anchor="end" font-size="10" style="fill:var(--ink-3);">0</text>
          <text x="34" :y="my2(-0.5) + 4" text-anchor="end" font-size="10" style="fill:var(--ex);">-0.5</text>
          <text :x="mx2(-1)" :y="H - 8" text-anchor="middle" font-size="10.5" style="fill:var(--ink-3);">-1</text>
          <text :x="mx2(0)" :y="H - 8" text-anchor="middle" font-size="10.5" style="fill:var(--ink-3);">0</text>
          <text :x="mx2(1)" :y="H - 8" text-anchor="middle" font-size="10.5" style="fill:var(--ink-3);">+1</text>
        </svg>
      </div>
    </div>
  </Widget>
</template>
