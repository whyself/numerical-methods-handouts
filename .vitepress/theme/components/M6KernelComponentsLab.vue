<script setup lang="ts">
import { ref, computed } from 'vue'

// 8-node graph with 3 connected components: {0,1,2}, {3,4,5}, {6,7}
// Natural indicator vectors for ker(L): e_C1, e_C2, e_C3
// We allow mixing them with an invertible 3x3 matrix M so the user sees an ARBITRARY basis u1, u2, u3 of ker(L)!
const compOf = [0, 0, 0, 1, 1, 1, 2, 2]
const compColors = ['var(--accent)', 'var(--ex)', 'var(--prin)']
const compNames = ['连通分量 C₁ = {v₁, v₂, v₃}', '连通分量 C₂ = {v₄, v₅, v₆}', '连通分量 C₃ = {v₇, v₈}']

const basisMode = ref<'mixed' | 'natural'>('mixed')
const grouped = ref(false)

// Two bases of ker(L): natural 0/1 indicators vs an arbitrary invertible linear combination
const mixM = [
  [ 1.0,  0.5, -0.5],
  [-0.5,  1.0,  0.5],
  [ 0.5, -0.5,  1.0]
]
const natM = [
  [1, 0, 0],
  [0, 1, 0],
  [0, 0, 1]
]

const rows = computed(() => {
  const M = basisMode.value === 'mixed' ? mixM : natM
  return compOf.map(c => M[c])
})

// Lagrange polynomial p(λ) passing through (λ_i, 1/λ_i) for λ = 1, 2, 4
// Exact Lagrange interpolation for (1, 1), (2, 0.5), (4, 0.25):
// p(t) = (t-2)(t-4)/3 * 1 + (t-1)(t-4)/(-2) * 0.5 + (t-1)(t-2)/6 * 0.25
function evalP(t: number) {
  const l1 = ((t - 2) * (t - 4)) / ((1 - 2) * (1 - 4))
  const l2 = ((t - 1) * (t - 4)) / ((2 - 1) * (2 - 4))
  const l3 = ((t - 1) * (t - 2)) / ((4 - 1) * (4 - 2))
  return l1 * 1.0 + l2 * 0.5 + l3 * 0.25
}

const polyPath = computed(() => {
  const pts: string[] = []
  for (let t = 0.55; t <= 4.6; t += 0.08) {
    const x = 35 + ((t - 0.5) / 4.2) * 255
    const y = 152 - Math.min(1.6, Math.max(-0.1, evalP(t))) * 82
    pts.push(`${x.toFixed(1)},${y.toFixed(1)}`)
  }
  return 'M ' + pts.join(' L ')
})

const invPath = computed(() => {
  const pts: string[] = []
  for (let t = 0.65; t <= 4.6; t += 0.08) {
    const x = 35 + ((t - 0.5) / 4.2) * 255
    const y = 152 - Math.min(1.6, 1 / t) * 82
    pts.push(`${x.toFixed(1)},${y.toFixed(1)}`)
  }
  return 'M ' + pts.join(' L ')
})

const eigs = [1, 2, 4]
function px(t: number) { return 35 + ((t - 0.5) / 4.2) * 255 }
function py(v: number) { return 152 - v * 82 }
</script>

<template>
  <Widget title="H6 问题 #4 可视化：多项式伪逆 p(L) 与用 ker(L) 行指纹找连通分量">
    <div class="two-col" style="display:grid; grid-template-columns: 1fr 1.15fr; gap: 16px; align-items: start;">
      <!-- Left: Polynomial pseudoinverse -->
      <div>
        <div style="font-weight:700; font-size:13.5px; margin-bottom:6px; color:var(--ink);">① 为什么 p(L) 是伪逆？（以非零特征值 λ = 1, 2, 4 为例）</div>
        <p class="widget-note" style="margin-bottom:8px;">
          拉格朗日插值多项式 <span style="color:var(--accent); font-weight:600;">p(λ)（橙线）</span> 在每个非零特征值处精准钉住 <span style="color:var(--prin); font-weight:600;">1/λ（蓝虚线）</span>，于是对每个非零特征方向都有 λ·p(λ) = 1！
        </p>
        <svg viewBox="0 0 305 178" style="width:100%; background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px;">
          <line x1="35" y1="152" x2="292" y2="152" style="stroke: var(--line); stroke-width:1.4;" />
          <line x1="35" y1="14" x2="35" y2="152" style="stroke: var(--line); stroke-width:1.4;" />
          <path :d="invPath" fill="none" stroke-dasharray="5,4" style="stroke: var(--prin); stroke-width:2;" />
          <path :d="polyPath" fill="none" style="stroke: var(--accent); stroke-width:2.5;" />
          <g v-for="lam in eigs" :key="lam">
            <line :x1="px(lam)" y1="152" :x2="px(lam)" :y2="py(1/lam)" stroke-dasharray="2,3" style="stroke: var(--ink-3); stroke-width:1;" />
            <circle :cx="px(lam)" :cy="py(1/lam)" r="5" style="fill: var(--ex); stroke: var(--paper); stroke-width:1.8;" />
            <text :x="px(lam)" y="166" text-anchor="middle" font-size="10.5" style="fill: var(--ink-2);">λ={{ lam }}</text>
            <text :x="px(lam) + 6" :y="py(1/lam) - 7" font-size="10" font-weight="600" style="fill: var(--ex);">1/{{ lam }}</text>
          </g>
          <text x="190" y="28" font-size="10.5" style="fill: var(--accent);">— p(λ) 多项式</text>
          <text x="190" y="44" font-size="10.5" style="fill: var(--prin);">--- 1/λ 目标曲线</text>
        </svg>
      </div>

      <!-- Right: ker(L) row fingerprints -->
      <div>
        <div style="font-weight:700; font-size:13.5px; margin-bottom:6px; color:var(--ink);">② 已知任意一组 ker(L) 基 u₁, u₂, u₃，如何识别连通分量？</div>
        <div class="ctrl" style="margin: 4px 0 8px;">
          <div class="seg">
            <button type="button" :class="{ on: basisMode === 'mixed' }" @click="basisMode = 'mixed'">任意混合基（一般输入）</button>
            <button type="button" :class="{ on: basisMode === 'natural' }" @click="basisMode = 'natural'">标准 0/1 指示基</button>
          </div>
          <button class="btn primary" type="button" @click="grouped = !grouped">
            {{ grouped ? '取消高亮分组' : '按「行指纹」分组！' }}
          </button>
        </div>

        <table class="mini-table" style="border:1px solid var(--line); border-radius:8px; overflow:hidden;">
          <thead>
            <tr>
              <th>顶点</th>
              <th>u₁(v)</th>
              <th>u₂(v)</th>
              <th>u₃(v)</th>
              <th>行指纹 rᵥ 归类</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(r, i) in rows" :key="i" :style="grouped ? { background: 'color-mix(in srgb, ' + compColors[compOf[i]] + ' 14%, transparent)' } : {}">
              <td><b>v{{ i + 1 }}</b></td>
              <td>{{ r[0].toFixed(1) }}</td>
              <td>{{ r[1].toFixed(1) }}</td>
              <td>{{ r[2].toFixed(1) }}</td>
              <td :style="{ color: grouped ? compColors[compOf[i]] : 'var(--ink-3)', fontWeight: grouped ? 700 : 400 }">
                {{ grouped ? compNames[compOf[i]].split(' ')[0] + ' ' + compNames[compOf[i]].split(' ')[1] : '（点击上方分组）' }}
              </td>
            </tr>
          </tbody>
        </table>
        <p class="widget-note" style="margin:6px 0 0;">
          <b>Aha 瞬间：</b>不论给的是哪一组基，矩阵 U = [u₁,…,uₘ] 的第 i 行与第 j 行相等 <b>当且仅当</b> 顶点 i 与 j 在同一个连通分量！
        </p>
      </div>
    </div>
  </Widget>
</template>
