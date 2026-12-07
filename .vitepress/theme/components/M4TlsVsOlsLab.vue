<script setup lang="ts">
import { ref, computed } from 'vue'

// A4 Q4: Total Least Squares (perpendicular distances, SVD) vs Ordinary Least Squares (vertical distances)
const pts: [number, number][] = [
  [-2.6, -2.0],
  [-1.7, -2.4],
  [-0.9, -0.5],
  [-0.2, -1.0],
  [0.5, 0.9],
  [1.2, 0.6],
  [1.9, 2.5],
  [2.8, 1.9]
]

// Exact OLS slope (centered data has mean ~0)
const sumXX = pts.reduce((s, [x]) => s + x * x, 0)
const sumXY = pts.reduce((s, [x, y]) => s + x * y, 0)
const sumYY = pts.reduce((s, [, y]) => s + y * y, 0)
const olsSlope = sumXY / sumXX
const olsAngleDeg = (Math.atan(olsSlope) * 180) / Math.PI

// Exact TLS slope = first right singular vector / principal eigenvector of [X, Y]^T [X, Y]
const diff = sumYY - sumXX
const tlsSlope = (diff + Math.sqrt(diff * diff + 4 * sumXY * sumXY)) / (2 * sumXY)
const tlsAngleDeg = (Math.atan(tlsSlope) * 180) / Math.PI

const angleDeg = ref<number>(Number(tlsAngleDeg.toFixed(1)))
const showMode = ref<'both' | 'ols' | 'tls'>('both')

const slope = computed(() => Math.tan((angleDeg.value * Math.PI) / 180))

// Vertical residual sum (OLS) and perpendicular residual sum (TLS)
const olsLoss = computed(() => {
  const k = slope.value
  return pts.reduce((s, [x, y]) => s + (y - k * x) ** 2, 0)
})

const tlsLoss = computed(() => {
  const rad = (angleDeg.value * Math.PI) / 180
  const nx = -Math.sin(rad)
  const ny = Math.cos(rad)
  return pts.reduce((s, [x, y]) => s + (nx * x + ny * y) ** 2, 0)
})

const minOlsLoss = pts.reduce((s, [x, y]) => s + (y - olsSlope * x) ** 2, 0)
const minTlsLoss = (() => {
  const rad = Math.atan(tlsSlope)
  const nx = -Math.sin(rad), ny = Math.cos(rad)
  return pts.reduce((s, [x, y]) => s + (nx * x + ny * y) ** 2, 0)
})()

function sx(x: number) { return 260 + x * 62 }
function sy(y: number) { return 130 - y * 36 }

function lineEndpoints(deg: number) {
  const rad = (deg * Math.PI) / 180
  const dx = Math.cos(rad) * 3.6
  const dy = Math.sin(rad) * 3.6
  return { x1: sx(-dx), y1: sy(-dy), x2: sx(dx), y2: sy(dy) }
}

const curLine = computed(() => lineEndpoints(angleDeg.value))

function footOfPerp(x: number, y: number) {
  const rad = (angleDeg.value * Math.PI) / 180
  const ux = Math.cos(rad)
  const uy = Math.sin(rad)
  const t = x * ux + y * uy
  return [t * ux, t * uy] as [number, number]
}
</script>

<template>
  <Widget title="总体最小二乘 TLS vs 普通最小二乘 OLS（A4 问题 #4：垂距 vs 竖距对比）">
    <p class="widget-note">
      OLS 只假设 y 有噪声（最小化<b>绿色竖直残差</b>平方和）；TLS 允许 x, y 都有误差（最小化<b>橙色垂直垂距</b>平方和），其最优解恰好就是 SVD 的主右奇异方向！拖动直线角度对比两者的极小点。
    </p>
    <div class="ctrl">
      <label>
        拟合直线倾角 <b>{{ angleDeg.toFixed(1) }}°</b>（斜率 {{ slope.toFixed(2) }}）
        <input type="range" min="10" max="75" step="0.5" v-model.number="angleDeg">
      </label>
      <button class="btn primary" type="button" @click="angleDeg = Number(tlsAngleDeg.toFixed(1))">跳至 TLS 最优（SVD）</button>
      <button class="btn" type="button" @click="angleDeg = Number(olsAngleDeg.toFixed(1))">跳至 OLS 最优</button>
      <div class="seg">
        <button type="button" :class="{ on: showMode === 'both' }" @click="showMode = 'both'">同时显示</button>
        <button type="button" :class="{ on: showMode === 'tls' }" @click="showMode = 'tls'">仅看 TLS 垂距</button>
        <button type="button" :class="{ on: showMode === 'ols' }" @click="showMode = 'ols'">仅看 OLS 竖距</button>
      </div>
    </div>

    <div class="stats">
      <div class="stat">
        <b :class="Math.abs(tlsLoss - minTlsLoss) < 0.03 ? 'ok-c' : ''">{{ tlsLoss.toFixed(3) }}</b>
        <span>TLS 垂距平方和（最优 {{ minTlsLoss.toFixed(3) }}）</span>
      </div>
      <div class="stat">
        <b :class="Math.abs(olsLoss - minOlsLoss) < 0.03 ? 'ok-c' : ''">{{ olsLoss.toFixed(3) }}</b>
        <span>OLS 竖距平方和（最优 {{ minOlsLoss.toFixed(3) }}）</span>
      </div>
      <div class="stat"><b>{{ tlsAngleDeg.toFixed(1) }}° vs {{ olsAngleDeg.toFixed(1) }}°</b><span>TLS 最优角 vs OLS 最优角</span></div>
    </div>

    <svg viewBox="0 0 520 260" style="width:100%; background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px; margin-top:8px;">
      <line x1="30" y1="130" x2="490" y2="130" style="stroke: var(--line); stroke-width:1.4;" />
      <line x1="260" y1="15" x2="260" y2="245" style="stroke: var(--line); stroke-width:1.4;" />

      <!-- Fitted line -->
      <line :x1="curLine.x1" :y1="curLine.y1" :x2="curLine.x2" :y2="curLine.y2" style="stroke: var(--prin); stroke-width: 2.8;" />

      <!-- Residuals -->
      <g v-for="([x, y], i) in pts" :key="'r'+i">
        <line
          v-if="showMode === 'both' || showMode === 'ols'"
          :x1="sx(x)"
          :y1="sy(y)"
          :x2="sx(x)"
          :y2="sy(slope * x)"
          stroke-dasharray="4,3"
          style="stroke: var(--ex); stroke-width: 2;"
        />
        <line
          v-if="showMode === 'both' || showMode === 'tls'"
          :x1="sx(x)"
          :y1="sy(y)"
          :x2="sx(footOfPerp(x, y)[0])"
          :y2="sy(footOfPerp(x, y)[1])"
          style="stroke: var(--accent); stroke-width: 2.2;"
        />
        <circle :cx="sx(x)" :cy="sy(y)" r="5" style="fill: var(--ink); stroke: var(--paper); stroke-width:1.6;" />
      </g>

      <text x="20" y="26" font-size="11.5" font-weight="600" style="fill: var(--accent);">— TLS 垂直误差（SVD 极小化目标）</text>
      <text x="20" y="44" font-size="11.5" font-weight="600" style="fill: var(--ex);">--- OLS 竖直误差（仅 y 轴扰动）</text>
    </svg>
  </Widget>
</template>
