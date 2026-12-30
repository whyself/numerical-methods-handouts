<script setup lang="ts">
import { computed, ref } from 'vue'

const connected = ref(true)
const r = ref(1)
// The two paths between s and t have resistances 2 and r.
// Between s and w (or w and t) the paths have resistances 1 and 1+r.
const direct = computed(() => connected.value ? 2 * r.value / (2 + r.value) : 2)
const via = computed(() => connected.value ? 2 * (1 + r.value) / (2 + r.value) : 2)
</script>

<template>
  <Widget title="改变第三条边，观察三角不等式">
    <div class="ctrl">
      <button class="btn" :aria-pressed="connected" @click="connected = !connected">
        {{ connected ? '断开' : '接通' }} s–t 支路
      </button>
      <label>支路电阻
        <input type="range" v-model.number="r" min="0.5" max="10" step="0.5" :disabled="!connected">
        {{ r }} Ω
      </label>
    </div>
    <svg viewBox="0 0 360 167" role="img" aria-label="两条一欧姆的边经过 w 串联，可开关的支路直接连接 s 和 t">
      <path d="M42 119 L180 28 L318 119" stroke="var(--prin)" fill="none" stroke-width="3"/>
      <path d="M42 119 H318" :stroke="connected ? 'var(--accent)' : 'var(--line)'"
        stroke-width="3" :stroke-dasharray="connected ? 'none' : '6 6'"/>
      <g fill="var(--ink)" font-size="15" text-anchor="middle">
        <text x="94" y="61">1 Ω</text><text x="266" y="61">1 Ω</text>
        <text x="180" y="145" fill="var(--accent)">{{ connected ? r + ' Ω' : '已断开' }}</text>
        <g v-for="(node, i) in ['s','w','t']" :key="node" :transform="'translate(' + (42+i*138) + ',' + (i===1?28:119) + ')'">
          <circle r="16" fill="var(--paper)" stroke="var(--ink)" stroke-width="2"/>
          <text y="5">{{ node }}</text>
        </g>
      </g>
    </svg>
    <div class="stats" aria-live="polite">
      <div class="stat"><span>R(s,t)</span><b>{{ direct.toFixed(3) }} Ω</b></div>
      <div class="stat"><span>R(s,w) + R(w,t)</span><b>{{ via.toFixed(3) }} Ω</b></div>
      <div class="stat"><span>右边减左边</span><b class="ok-c">{{ (via-direct).toFixed(3) }} Ω</b></div>
    </div>
    <div class="out prose">{{ connected ? '两条路径并联。增大支路电阻，观察两边的差值如何接近零。' : '电流只能经过 w，两个 1 Ω 电阻串联，不等式取等。' }}</div>
  </Widget>
</template>

<style scoped>
svg { display: block; width: 100%; max-width: 460px; margin: auto; }
.ctrl label { flex-wrap: wrap; }
</style>
