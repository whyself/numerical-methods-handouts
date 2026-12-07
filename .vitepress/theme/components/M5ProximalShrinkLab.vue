<script setup lang="ts">
import { ref, computed } from 'vue'

// A4 Q7: L1 Soft-Thresholding (coordinate-wise deadzone) vs non-squared L2 Group Shrinkage (radial deadzone)
const lam = ref(1.2)
const v1 = ref(2.1)
const v2 = ref(0.8)

function softThresh(v: number, l: number) {
  if (v > l) return v - l
  if (v < -l) return v + l
  return 0
}

const xL1 = computed(() => [softThresh(v1.value, lam.value), softThresh(v2.value, lam.value)])

const vNorm = computed(() => Math.hypot(v1.value, v2.value))
const xL2 = computed(() => {
  const n = vNorm.value
  if (n <= lam.value || n < 1e-9) return [0, 0]
  const factor = 1 - lam.value / n
  return [v1.value * factor, v2.value * factor]
})

// 1D soft thresholding curve SVG path
const stPath = computed(() => {
  const pts: string[] = []
  for (let t = -3.2; t <= 3.2; t += 0.1) {
    const x = 135 + t * 34
    const y = 115 - softThresh(t, lam.value) * 34
    pts.push(`${x.toFixed(1)},${y.toFixed(1)}`)
  }
  return 'M ' + pts.join(' L ')
})

function px2(val: number) { return 135 + val * 34 }
function py2(val: number) { return 115 - val * 34 }
</script>

<template>
  <Widget title="L₁ 软阈值 vs 非平方 L₂ 向心收缩实验室（A4 问题 #7 几何直觉）">
    <p class="widget-note">
      拖动正则化强度 λ 与输入向量 v = (v₁, v₂)：<b>L₁</b> 逐坐标截断（只要 |vᵢ| ≤ λ 该分量立刻归零，产生稀疏解）；<b>非平方 L₂</b> 整体沿径向缩短 λ（仅当整根向量落入半径 λ 的绿圆内才整体归零）。
    </p>

    <div class="ctrl">
      <label>正则强度 λ = <b>{{ lam.toFixed(2) }}</b> <input type="range" min="0" max="2.5" step="0.05" v-model.number="lam"></label>
      <label>v₁ = <b>{{ v1.toFixed(2) }}</b> <input type="range" min="-3" max="3" step="0.1" v-model.number="v1"></label>
      <label>v₂ = <b>{{ v2.toFixed(2) }}</b> <input type="range" min="-3" max="3" step="0.1" v-model.number="v2"></label>
    </div>

    <div class="stats">
      <div class="stat"><b>({{ v1.toFixed(2) }}, {{ v2.toFixed(2) }})</b><span>输入 v（‖v‖₂ = {{ vNorm.toFixed(2) }}）</span></div>
      <div class="stat"><b style="color:var(--accent);">({{ xL1[0].toFixed(2) }}, {{ xL1[1].toFixed(2) }})</b><span>L₁ 软阈值解 x*_L1</span></div>
      <div class="stat"><b style="color:var(--ex);">({{ xL2[0].toFixed(2) }}, {{ xL2[1].toFixed(2) }})</b><span>非平方 L₂ 收缩解 x*_L2</span></div>
    </div>

    <div class="two-col" style="display:grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-top: 8px;">
      <!-- Left: 1D L1 Soft-Thresholding curve -->
      <svg viewBox="0 0 270 230" style="width:100%; background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px;">
        <text x="12" y="20" font-size="11.5" font-weight="700" style="fill: var(--ink);">① L₁ 逐坐标软阈值 S_λ(v₁)</text>
        <!-- Deadzone band [-lam, lam] -->
        <rect :x="px2(-lam)" y="30" :width="lam * 68" height="175" style="fill: var(--warn); fill-opacity: 0.12;" />
        <line x1="20" y1="115" x2="250" y2="115" style="stroke: var(--line); stroke-width:1.4;" />
        <line x1="135" y1="28" x2="135" y2="205" style="stroke: var(--line); stroke-width:1.4;" />
        <!-- Identity y=x reference -->
        <line x1="26" y1="224" x2="244" y2="6" stroke-dasharray="4,4" style="stroke: var(--line); stroke-width:1.4;" />
        <!-- Soft thresholding curve -->
        <path :d="stPath" fill="none" style="stroke: var(--accent); stroke-width: 3;" />
        <!-- Current point (v1, S_lam(v1)) -->
        <circle :cx="px2(v1)" :cy="py2(xL1[0])" r="5.5" style="fill: var(--accent); stroke: var(--paper); stroke-width:2;" />
        <text x="135" y="220" text-anchor="middle" font-size="10.5" style="fill: var(--warn);">死区 [−λ, λ] 内全部压成 0</text>
      </svg>

      <!-- Right: 2D Vector Shrinkage comparison -->
      <svg viewBox="0 0 270 230" style="width:100%; background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px;">
        <text x="12" y="20" font-size="11.5" font-weight="700" style="fill: var(--ink);">② 2D 平面：L₁ 方形截断 vs L₂ 径向收缩</text>
        <!-- L2 deadzone disk -->
        <circle cx="135" cy="115" :r="lam * 34" style="fill: var(--ex); fill-opacity: 0.12; stroke: var(--ex); stroke-dasharray: 4,3; stroke-width:1.5;" />
        <!-- L1 deadzone square -->
        <rect :x="135 - lam * 34" :y="115 - lam * 34" :width="lam * 68" :height="lam * 68" fill="none" stroke-dasharray="3,3" style="stroke: var(--accent); stroke-width:1.4;" />
        <line x1="20" y1="115" x2="250" y2="115" style="stroke: var(--line); stroke-width:1.4;" />
        <line x1="135" y1="28" x2="135" y2="205" style="stroke: var(--line); stroke-width:1.4;" />

        <!-- Input vector v -->
        <line x1="135" y1="115" :x2="px2(v1)" :y2="py2(v2)" style="stroke: var(--ink-3); stroke-width: 2; stroke-dasharray: 3,3;" />
        <circle :cx="px2(v1)" :cy="py2(v2)" r="5" style="fill: var(--ink-2);" />
        <text :x="px2(v1) + 7" :y="py2(v2) - 5" font-size="11" font-weight="700" style="fill: var(--ink-2);">v</text>

        <!-- L2 output vector -->
        <line x1="135" y1="115" :x2="px2(xL2[0])" :y2="py2(xL2[1])" style="stroke: var(--ex); stroke-width: 3;" />
        <circle :cx="px2(xL2[0])" :cy="py2(xL2[1])" r="5" style="fill: var(--ex); stroke: var(--paper); stroke-width:1.5;" />

        <!-- L1 output point -->
        <circle :cx="px2(xL1[0])" :cy="py2(xL1[1])" r="5.5" style="fill: var(--accent); stroke: var(--paper); stroke-width:1.6;" />

        <text x="12" y="220" font-size="10.5" style="fill: var(--accent);">● L₁ 解（常落坐标轴）</text>
        <text x="148" y="220" font-size="10.5" style="fill: var(--ex);">● L₂ 解（沿原方向缩短）</text>
      </svg>
    </div>
  </Widget>
</template>
