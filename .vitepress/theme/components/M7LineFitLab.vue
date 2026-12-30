<script setup lang="ts">
import { computed, ref } from 'vue'

const a = ref(1)
const b = ref(2)
const points = [1, 4, 3]
const line = (x: number) => a.value * x + b.value
const y = (value: number) => 202 - 35 * value
const residuals = computed(() => points.map((value, i) => value - line(i)))
const absolute = computed(() => residuals.value.reduce((sum, r) => sum + Math.abs(r), 0))
const worst = computed(() => Math.max(...residuals.value.map(Math.abs)))
function preset(intercept: number) {
  a.value = 1
  b.value = intercept
}
</script>

<template>
  <Widget title="同一组三个点，哪条直线的误差最小？">
    <div class="ctrl">
      <button class="btn" @click="preset(1)">最小绝对误差和</button>
      <button class="btn" @click="preset(2)">最小最大误差</button>
    </div>
    <div class="ctrl">
      <label>斜率 a <input type="range" min="0" max="1.5" step="0.1" v-model.number="a">{{ a.toFixed(1) }}</label>
      <label>截距 b <input type="range" min="0" max="2.5" step="0.1" v-model.number="b">{{ b.toFixed(1) }}</label>
    </div>
    <svg viewBox="0 0 360 235" role="img" aria-label="三个样本点与拟合直线之间的竖直线段表示绝对误差">
      <g fill="var(--ink-2)" font-size="13" text-anchor="middle">
        <g v-for="k in [0,1,2,3,4,5]" :key="k">
          <line x1="30" x2="330" :y1="y(k)" :y2="y(k)" stroke="var(--line)"/>
          <text x="16" :y="y(k)+4">{{ k }}</text>
        </g>
        <line x1="50" :y1="y(line(0))" x2="310" :y2="y(line(2))" stroke="var(--prin)" stroke-width="2.5"/>
        <g v-for="(value,i) in points" :key="i" :transform="'translate('+(50+130*i)+',0)'">
          <line :y1="y(value)" :y2="y(line(i))" stroke="var(--accent)" stroke-width="4"/>
          <circle :cy="y(line(i))" r="4" fill="var(--paper)" stroke="var(--prin)" stroke-width="2"/>
          <circle :cy="y(value)" r="5" fill="var(--ink)"/>
          <text y="223">{{ i }}</text>
        </g>
      </g>
    </svg>
    <p class="widget-note">样本点为 (0,1)、(1,4)、(2,3)。蓝线表示拟合值，橙色竖线的长度就是各点的绝对误差。</p>
    <div class="out prose" aria-live="polite">
      绝对误差之和　{{ residuals.map(r => Math.abs(r).toFixed(1)).join(' + ') }} = <b>{{ absolute.toFixed(1) }}</b><br>
      最大绝对误差　<b>{{ worst.toFixed(1) }}</b>
    </div>
  </Widget>
</template>

<style scoped>
svg { display: block; width: 100%; max-width: 500px; margin: auto; }
.ctrl label { flex-wrap: wrap; }
</style>
