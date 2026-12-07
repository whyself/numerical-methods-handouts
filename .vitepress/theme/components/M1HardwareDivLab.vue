<script setup lang="ts">
import { ref, computed } from 'vue'

const a = ref<number>(1.5)
const x0 = ref<number>(0.5)

const trueInv = computed(() => 1 / a.value)
const upperBound = computed(() => 2 / a.value)
const eps0 = computed(() => a.value * x0.value - 1)
const converges = computed(() => Math.abs(eps0.value) < 1)

function setPreset(aVal: number, x0Val: number) {
  a.value = aVal
  x0.value = x0Val
}

interface IterRow {
  k: number
  x: number
  eps: number
  absErr: number
  bits: string
  status: 'ok' | 'warn' | 'bad'
}

const rows = computed<IterRow[]>(() => {
  const res: IterRow[] = []
  let x = x0.value
  for (let k = 0; k <= 7; k++) {
    const eps = a.value * x - 1
    const absEps = Math.abs(eps)
    const absErr = Math.abs(x - trueInv.value)
    let bits = '发散'
    let status: 'ok' | 'warn' | 'bad' = 'bad'
    if (absEps === 0) {
      bits = '≥ 53.0 位 (满双精度)'
      status = 'ok'
    } else if (absEps < 1) {
      const b = -Math.log2(absEps)
      bits = b >= 53 ? '≥ 53.0 位 (满双精度)' : `${b.toFixed(1)} 位`
      status = b >= 16 ? 'ok' : 'warn'
    } else if (absEps === 1) {
      bits = '0.0 位 (临界不动/停滞)'
      status = 'bad'
    }
    res.push({ k, x, eps, absErr, bits, status })
    if (!Number.isFinite(x) || Math.abs(x) > 1e12) break
    // Strictly Newton-Raphson without division: 2 muls + 1 sub
    x = x * (2 - a.value * x)
  }
  return res
})

// Theoretical iterations needed to reach |eps_k| <= 2^{-53} (IEEE-754 binary64)
const stepsFor53 = computed(() => {
  const e = Math.abs(eps0.value)
  if (e === 0) return '0 步（初值已精确）'
  if (e >= 1) return '永不收敛（|ε₀| ≥ 1）'
  const k = Math.ceil(Math.log2(53 / -Math.log2(e)))
  return `${Math.max(1, k)} 步`
})

// Number line mapping for convergence basin (x from -0.25/a to 2.5/a)
const lineMin = computed(() => -0.35 / a.value)
const lineMax = computed(() => 2.55 / a.value)

function mapLine(x: number) {
  const clamped = Math.max(lineMin.value, Math.min(lineMax.value, x))
  return 28 + ((clamped - lineMin.value) / (lineMax.value - lineMin.value)) * 464
}

function fmtSci(v: number) {
  if (!Number.isFinite(v)) return '溢出'
  if (v === 0) return '0'
  if (Math.abs(v) < 1e-3 || Math.abs(v) >= 1e4) return v.toExponential(2)
  return v.toFixed(6)
}
</script>

<template>
  <Widget title="IEEE-754 Newton-Raphson 硬件除法 &amp; 收敛域实验室（直击 H2 Q1）">
    <p class="widget-note">
      无除法迭代公式 <b>xₖ₊₁ = xₖ(2 − a·xₖ)</b> 每步只需 <b>2 次乘法 + 1 次减法</b>。观察残差 <b>εₖ = a·xₖ − 1</b> 如何满足精确恒等式 <b>εₖ₊₁ = −εₖ²</b>，以及初值越出开区间 <b>(0, 2/a)</b> 后如何瞬间炸飞！
    </p>

    <div class="ctrl">
      <div class="seg">
        <button type="button" @click="setPreset(1.5, 0.5)">常规初值 (a=1.5, x₀=0.5)</button>
        <button type="button" @click="setPreset(1.5, 0.665)">8-bit 硬件查表初值 (仅需 3 步!)</button>
        <button type="button" @click="setPreset(1.5, 1.32)">擦边收敛 (x₀ ≈ 2/a)</button>
        <button type="button" @click="setPreset(1.5, 1.45)">越界发散 (x₀ &gt; 2/a)</button>
      </div>
    </div>

    <div class="ctrl">
      <label>
        除数 a = <b>{{ a.toFixed(2) }}</b>（目标 1/a = {{ trueInv.toFixed(5) }}）
        <input type="range" min="0.5" max="4.0" step="0.1" v-model.number="a">
      </label>
      <label>
        初值 x₀ = <b>{{ x0.toFixed(3) }}</b>
        <input type="range" :min="0" :max="Number((2.4 / a).toFixed(2))" step="0.005" v-model.number="x0">
      </label>
    </div>

    <div class="stats">
      <div class="stat">
        <b :class="converges ? 'ok-c' : 'bad-c'">{{ converges ? '收敛到 1/a' : '发散 / 停滞' }}</b>
        <span>收敛域 (0, {{ upperBound.toFixed(3) }})</span>
      </div>
      <div class="stat">
        <b :class="Math.abs(eps0) < 1 ? 'ok-c' : 'bad-c'">{{ eps0.toFixed(4) }}</b>
        <span>初始误差 ε₀ = ax₀ − 1</span>
      </div>
      <div class="stat">
        <b>{{ stepsFor53 }}</b>
        <span>达 binary64 (2⁻⁵³) 所需步数</span>
      </div>
    </div>

    <!-- Convergence basin number line -->
    <svg viewBox="0 0 520 82" style="width:100%; background:var(--vp-c-bg); border:1px solid var(--line); border-radius:10px; margin:8px 0;">
      <!-- Divergent background line -->
      <line x1="28" y1="42" x2="492" y2="42" style="stroke:var(--warn); stroke-width:4; stroke-opacity:0.25;" />
      <!-- Safe basin (0, 2/a) -->
      <rect
        :x="mapLine(0)"
        y="34"
        :width="mapLine(upperBound) - mapLine(0)"
        height="16"
        rx="6"
        style="fill:var(--ex); fill-opacity:0.22; stroke:var(--ex); stroke-width:1.4;"
      />
      <!-- Key ticks: 0, 1/a, 2/a -->
      <line :x1="mapLine(0)" y1="28" :x2="mapLine(0)" y2="56" style="stroke:var(--ink-3); stroke-width:1.4;" />
      <text :x="mapLine(0)" y="72" text-anchor="middle" font-size="10.5" style="fill:var(--ink-3);">0</text>

      <line :x1="mapLine(trueInv)" y1="26" :x2="mapLine(trueInv)" y2="58" stroke-dasharray="3,2" style="stroke:var(--ex); stroke-width:1.6;" />
      <text :x="mapLine(trueInv)" y="20" text-anchor="middle" font-size="10.5" font-weight="700" style="fill:var(--ex);">目标 1/a = {{ trueInv.toFixed(3) }}</text>

      <line :x1="mapLine(upperBound)" y1="28" :x2="mapLine(upperBound)" y2="56" style="stroke:var(--warn); stroke-width:1.4;" />
      <text :x="mapLine(upperBound)" y="72" text-anchor="middle" font-size="10.5" style="fill:var(--warn);">上界 2/a = {{ upperBound.toFixed(3) }}</text>

      <!-- Current x0 marker -->
      <circle
        :cx="mapLine(x0)"
        cy="42"
        r="6.5"
        :style="{ fill: converges ? 'var(--accent)' : 'var(--warn)', stroke: 'var(--paper)', strokeWidth: 2 }"
      />
      <text
        :x="mapLine(x0)"
        y="72"
        text-anchor="middle"
        font-size="10.5"
        font-weight="700"
        :style="{ fill: converges ? 'var(--accent)' : 'var(--warn)' }"
      >x₀</text>
    </svg>

    <div style="overflow-x:auto; border:1px solid var(--line); border-radius:8px;">
      <table class="mini-table">
        <thead>
          <tr>
            <th>步数 k</th>
            <th>估计值 xₖ</th>
            <th>无量纲误差 εₖ = axₖ − 1</th>
            <th>绝对误差 |xₖ − 1/a|</th>
            <th>二进制有效精度 (−log₂|εₖ|)</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="row in rows" :key="row.k" :class="{ best: row.status === 'ok' && row.k === rows.length - 1 }">
            <td>{{ row.k }}</td>
            <td style="font-family:var(--vp-font-family-mono);">{{ fmtSci(row.x) }}</td>
            <td style="font-family:var(--vp-font-family-mono);" :class="row.status === 'bad' ? 'bad-c' : ''">{{ fmtSci(row.eps) }}</td>
            <td style="font-family:var(--vp-font-family-mono);">{{ fmtSci(row.absErr) }}</td>
            <td :class="row.status === 'ok' ? 'ok-c' : row.status === 'bad' ? 'bad-c' : ''">{{ row.bits }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </Widget>
</template>
