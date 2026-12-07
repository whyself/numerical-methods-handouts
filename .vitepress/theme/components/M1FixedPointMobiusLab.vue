<script setup lang="ts">
import { ref, computed } from 'vue'

type MapKey = 'mobius' | 'cos' | 'babylon' | 'bad_sqrt2'

interface MapPreset {
  title: string
  formula: string
  g: (x: number) => number
  dg: (x: number) => number
  fixedPts: { x: number; stable: boolean; label: string }[]
  xMin: number
  xMax: number
  defaultX0: number
  x0Min: number
  x0Max: number
  x0Step: number
  pole?: number
  note: string
}

const maps: Record<MapKey, MapPreset> = {
  mobius: {
    title: 'H1 Q1 莫比乌斯 (5x+1)/(x+5)',
    formula: 'g(x) = (5x + 1) / (x + 5)',
    g: (x) => (5 * x + 1) / (x + 5),
    dg: (x) => 24 / ((x + 5) * (x + 5)),
    fixedPts: [
      { x: 1, stable: true, label: 'γ₁ = 1 (稳定, g′=2/3)' },
      { x: -1, stable: false, label: 'γ₂ = −1 (不稳定, g′=3/2)' }
    ],
    xMin: -3.2,
    xMax: 3.2,
    defaultX0: -2.2,
    x0Min: -3.0,
    x0Max: 3.0,
    x0Step: 0.1,
    pole: -5,
    note: 'H1 Q1 核心直觉：γ₁ = 1 处 |g′(1)| = 2/3 < 1 强烈吸引，γ₂ = −1 处 |g′(−1)| = 3/2 > 1 强烈排斥！在莫比乌斯坐标 wₖ = (xₖ − 1)/(xₖ + 1) 下，每步精确收缩 wₖ₊₁ = (2/3)wₖ，只要 x₀ ≠ −1 全实轴必然收敛到 1！'
  },
  cos: {
    title: '经典蛛网 cos(x)',
    formula: 'g(x) = cos(x)',
    g: (x) => Math.cos(x),
    dg: (x) => -Math.sin(x),
    fixedPts: [{ x: 0.7390851332, stable: true, label: 'r ≈ 0.739 (|g′|≈0.674)' }],
    xMin: -0.2,
    xMax: 1.7,
    defaultX0: 1.5,
    x0Min: -0.1,
    x0Max: 1.6,
    x0Step: 0.05,
    note: '因为 g′(r) = −sin(r) ≈ −0.674 ∈ (−1, 0)，迭代点在不动点两侧左右交错螺旋向内收缩（典型蛛网图，对应 L1 P28）。'
  },
  babylon: {
    title: 'H1 Q4 巴比伦 (x + 2/x)/2',
    formula: 'g(x) = (x + 2/x) / 2',
    g: (x) => 0.5 * (x + 2 / x),
    dg: (x) => 0.5 * (1 - 2 / (x * x)),
    fixedPts: [{ x: Math.SQRT2, stable: true, label: 'r = √2 (g′ = 0!)' }],
    xMin: 0.5,
    xMax: 3.0,
    defaultX0: 2.7,
    x0Min: 0.6,
    x0Max: 2.9,
    x0Step: 0.05,
    note: '直击 H1 Q4：在 r = √2 处切线完全水平（g′(√2) = 0 且 |g″(√2)| = 1/√2 < 2），蛛网一步就砸到不动点附近，呈二次收敛！'
  },
  bad_sqrt2: {
    title: '坏改写 g(x) = 2/x',
    formula: 'g(x) = 2 / x',
    g: (x) => 2 / x,
    dg: (x) => -2 / (x * x),
    fixedPts: [{ x: Math.SQRT2, stable: false, label: 'r = √2 (g′ = −1)' }],
    xMin: 0.4,
    xMax: 3.0,
    defaultX0: 2.2,
    x0Min: 0.7,
    x0Max: 2.8,
    x0Step: 0.05,
    note: '同一个方程 x² = 2，换一种等价改写 g₁(x) = 2/x，由于 g₁′(√2) = −1，蛛网围成闭合矩形永不收敛：x₀ → 2/x₀ → x₀ 无限循环（L1-AI P27）！'
  }
}

const mapKey = ref<MapKey>('mobius')
const x0 = ref<number>(maps.mobius.defaultX0)
const steps = ref<number>(8)

const m = computed(() => maps[mapKey.value])

function chooseMap(k: MapKey) {
  mapKey.value = k
  x0.value = maps[k].defaultX0
  steps.value = k === 'babylon' ? 4 : 8
}

// Compute iterates
const seq = computed(() => {
  const arr: number[] = [x0.value]
  for (let i = 0; i < steps.value; i++) {
    const x = arr[arr.length - 1]
    if (m.value.pole !== undefined && Math.abs(x - m.value.pole) < 1e-9) {
      arr.push(Infinity)
      break
    }
    const nx = m.value.g(x)
    if (!Number.isFinite(nx)) {
      arr.push(nx)
      break
    }
    arr.push(nx)
  }
  return arr
})

// SVG coordinate mapping (520 x 260, square plot on left, info/table on right)
const S = 260
const pad = 28

function sx(x: number) {
  return pad + ((x - m.value.xMin) / (m.value.xMax - m.value.xMin)) * (S - 2 * pad)
}
function sy(y: number) {
  return S - pad - ((y - m.value.xMin) / (m.value.xMax - m.value.xMin)) * (S - 2 * pad)
}

const gCurvePath = computed(() => {
  const N = 120
  const pts: string[] = []
  for (let i = 0; i <= N; i++) {
    const x = m.value.xMin + (i / N) * (m.value.xMax - m.value.xMin)
    const y = m.value.g(x)
    if (Number.isFinite(y) && y >= m.value.xMin - 0.5 && y <= m.value.xMax + 0.5) {
      const cy = Math.max(pad - 6, Math.min(S - pad + 6, sy(y)))
      pts.push(`${pts.length === 0 ? 'M' : 'L'} ${sx(x).toFixed(1)} ${cy.toFixed(1)}`)
    }
  }
  return pts.join(' ')
})

const cobwebSegments = computed(() => {
  const segs: { x1: number; y1: number; x2: number; y2: number; kind: 'v' | 'h' }[] = []
  const arr = seq.value
  const clip = (v: number) => Math.max(m.value.xMin, Math.min(m.value.xMax, v))
  for (let i = 0; i < arr.length - 1; i++) {
    const xk = arr[i]
    const xk1 = arr[i + 1]
    if (!Number.isFinite(xk) || !Number.isFinite(xk1)) break
    const yStart = i === 0 ? Math.max(m.value.xMin, Math.min(m.value.xMax, 0)) : xk
    segs.push({ x1: clip(xk), y1: clip(yStart), x2: clip(xk), y2: clip(xk1), kind: 'v' })
    segs.push({ x1: clip(xk), y1: clip(xk1), x2: clip(xk1), y2: clip(xk1), kind: 'h' })
  }
  return segs
})

function fmtNum(v: number) {
  if (!Number.isFinite(v)) return '∞'
  return Math.abs(v) > 999 ? v.toExponential(2) : v.toFixed(5)
}

function mobiusW(x: number) {
  if (Math.abs(x + 1) < 1e-9) return '∞（固定在 −1）'
  return ((x - 1) / (x + 1)).toFixed(5)
}
</script>

<template>
  <Widget title="不动点蛛网图 &amp; 莫比乌斯迭代实验室（H1 Q1 · H1 Q4）">
    <p class="widget-note">{{ m.note }}</p>

    <div class="ctrl">
      <div class="seg">
        <button
          v-for="(item, key) in maps"
          :key="key"
          type="button"
          :class="{ on: mapKey === key }"
          @click="chooseMap(key as MapKey)"
        >{{ item.title }}</button>
      </div>
    </div>

    <div class="ctrl">
      <label>
        初值 x₀ = <b>{{ x0.toFixed(2) }}</b>
        <input type="range" :min="m.x0Min" :max="m.x0Max" :step="m.x0Step" v-model.number="x0">
      </label>
      <label>
        蛛网步数 <b>{{ steps }}</b>
        <input type="range" min="1" max="14" step="1" v-model.number="steps">
      </label>
      <button v-if="mapKey === 'mobius'" type="button" class="btn" @click="x0 = -1.0">测试排斥点 x₀ = −1</button>
      <button v-if="mapKey === 'mobius'" type="button" class="btn" @click="x0 = -1.1">测试近邻 x₀ = −1.1</button>
    </div>

    <div class="two-col" style="display:grid; grid-template-columns: 270px 1fr; gap:14px; align-items:start; margin-top:8px;">
      <svg :viewBox="`0 0 ${S} ${S}`" style="width:100%; max-width:270px; background:var(--vp-c-bg); border:1px solid var(--line); border-radius:10px;">
        <!-- Frame & Axes -->
        <rect :x="pad" :y="pad" :width="S - 2 * pad" :height="S - 2 * pad" fill="none" style="stroke:var(--line);" />
        <line
          v-if="m.xMin <= 0 && m.xMax >= 0"
          :x1="pad"
          :y1="sy(0)"
          :x2="S - pad"
          :y2="sy(0)"
          style="stroke:var(--line-2); stroke-width:1.2;"
        />
        <line
          v-if="m.xMin <= 0 && m.xMax >= 0"
          :x1="sx(0)"
          :y1="pad"
          :x2="sx(0)"
          :y2="S - pad"
          style="stroke:var(--line-2); stroke-width:1.2;"
        />

        <!-- y = x diagonal -->
        <line :x1="pad" :y1="S - pad" :x2="S - pad" :y2="pad" stroke-dasharray="5,4" style="stroke:var(--ink-3); stroke-width:1.4;" />
        <text :x="S - pad - 4" :y="pad + 13" text-anchor="end" font-size="10" style="fill:var(--ink-3);">y = x</text>

        <!-- y = g(x) curve -->
        <path :d="gCurvePath" fill="none" style="stroke:var(--prin); stroke-width:2.4;" />

        <!-- Cobweb path -->
        <line
          v-for="(seg, idx) in cobwebSegments"
          :key="idx"
          :x1="sx(seg.x1)"
          :y1="sy(seg.y1)"
          :x2="sx(seg.x2)"
          :y2="sy(seg.y2)"
          :style="{
            stroke: 'var(--accent)',
            strokeWidth: idx >= cobwebSegments.length - 4 ? 2.1 : 1.35,
            strokeOpacity: Math.max(0.35, 0.35 + 0.65 * (idx / Math.max(1, cobwebSegments.length)))
          }"
        />

        <!-- Fixed points -->
        <g v-for="(fp, idx) in m.fixedPts" :key="idx">
          <circle
            :cx="sx(fp.x)"
            :cy="sy(fp.x)"
            r="5"
            :style="{ fill: fp.stable ? 'var(--ex)' : 'var(--warn)', stroke: 'var(--paper)', strokeWidth: 1.6 }"
          />
        </g>

        <!-- Start point marker -->
        <circle :cx="sx(x0)" :cy="sy(Math.max(m.xMin, Math.min(m.xMax, 0)))" r="4" style="fill:var(--hw);" />
        <text :x="pad + 4" :y="S - 8" font-size="10" style="fill:var(--ink-3);">{{ m.formula }}</text>
      </svg>

      <div>
        <div class="stats" style="margin-top:0;">
          <div v-for="(fp, idx) in m.fixedPts" :key="idx" class="stat">
            <b :class="fp.stable ? 'ok-c' : 'bad-c'">{{ fp.stable ? '吸引' : '排斥/中性' }}</b>
            <span>{{ fp.label }}</span>
          </div>
          <div class="stat">
            <b>{{ fmtNum(seq[seq.length - 1]) }}</b>
            <span>第 {{ seq.length - 1 }} 步位置 xₖ</span>
          </div>
        </div>

        <div style="max-height:178px; overflow-y:auto; border:1px solid var(--line); border-radius:8px; margin-top:6px;">
          <table class="mini-table">
            <thead>
              <tr>
                <th>步数 k</th>
                <th>迭代值 xₖ</th>
                <th v-if="mapKey === 'mobius'">交比 wₖ = (xₖ−1)/(xₖ+1)</th>
                <th v-else>局部斜率 |g′(xₖ)|</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="(val, idx) in seq" :key="idx" :class="{ best: idx === seq.length - 1 }">
                <td>{{ idx }}</td>
                <td style="font-family:var(--vp-font-family-mono);">{{ fmtNum(val) }}</td>
                <td v-if="mapKey === 'mobius'" style="font-family:var(--vp-font-family-mono);">{{ mobiusW(val) }}</td>
                <td v-else style="font-family:var(--vp-font-family-mono);">{{ fmtNum(Math.abs(m.dg(val))) }}</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </Widget>
</template>
