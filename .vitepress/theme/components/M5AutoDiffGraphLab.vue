<script setup lang="ts">
import { ref, computed } from 'vue'

type GraphKey = 'quad' | 'branch'
type ModeKey = 'forward' | 'reverse'

const graphKey = ref<GraphKey>('quad')
const mode = ref<ModeKey>('reverse')
const step = ref(5)

// Inputs for quad: F(a,b,c) = (a*b + c)^2
const aVal = ref(2)
const bVal = ref(3)
const cVal = ref(1)
const seedPreset = ref<'e1' | 'e2' | 'e3' | 'diag'>('e1')

// Inputs for branch: F(x,y) = sin(x*y) + x^2
const xVal = ref(1.2)
const yVal = ref(0.8)
const branchSeed = ref<'ex' | 'ey'>('ex')

const maxStep = computed(() => (graphKey.value === 'quad' ? 5 : 6))

function setGraph(k: GraphKey) {
  graphKey.value = k
  step.value = k === 'quad' ? 5 : 6
}

function setMode(m: ModeKey) {
  mode.value = m
  step.value = maxStep.value
}

// Compute values & derivatives for Graph 1: F(a,b,c) = (ab + c)^2
const quadData = computed(() => {
  const a = aVal.value
  const b = bVal.value
  const c = cVal.value
  const u = a * b
  const v = u + c
  const F = v * v

  const seeds: Record<typeof seedPreset.value, [number, number, number]> = {
    e1: [1, 0, 0],
    e2: [0, 1, 0],
    e3: [0, 0, 1],
    diag: [1, 1, -1],
  }
  const [da, db, dc] = seeds[seedPreset.value]
  const du = b * da + a * db
  const dv = du + dc
  const dF = 2 * v * dv

  // Reverse adjoints
  const Fb = 1
  const vb = 2 * v * Fb
  const ub = vb
  const cb = vb
  const ab = b * ub
  const bb = a * ub

  return { a, b, c, u, v, F, da, db, dc, du, dv, dF, Fb, vb, ub, cb, ab, bb }
})

// Compute values & derivatives for Graph 2: F(x,y) = sin(x*y) + x^2
const branchData = computed(() => {
  const x = xVal.value
  const y = yVal.value
  const u = x * y
  const v = Math.sin(u)
  const w = x * x
  const F = v + w

  const dx = branchSeed.value === 'ex' ? 1 : 0
  const dy = branchSeed.value === 'ey' ? 1 : 0
  const du = y * dx + x * dy
  const dv = Math.cos(u) * du
  const dw = 2 * x * dx
  const dF = dv + dw

  // Reverse adjoints
  const Fb = 1
  const vb = Fb
  const wb = Fb
  const ub = Math.cos(u) * vb
  const xbFromU = y * ub
  const xbFromW = 2 * x * wb
  const xb = xbFromU + xbFromW
  const yb = x * ub

  return { x, y, u, v, w, F, dx, dy, du, dv, dw, dF, Fb, vb, wb, ub, xbFromU, xbFromW, xb, yb }
})

const stepDesc = computed(() => {
  const s = step.value
  if (graphKey.value === 'quad') {
    if (mode.value === 'forward') {
      const msgs = [
        '第 0 步：设定输入值 (a, b, c) 与输入扰动种子 (ȧ, ḃ, ċ)。',
        '第 1 步：计算结点 u = ab，同时传播乘法法则 u̇ = b·ȧ + a·ḃ。',
        '第 2 步：计算结点 v = u + c，同时传播加法法则 v̇ = u̇ + ċ。',
        '第 3 步：计算输出 F = v²，同时传播链式法则 Ḟ = 2v·v̇。',
        '第 4 步：一次前向扫描完成！仅得到沿当前单个方向 p 的方向导数 J_F(x)·p。',
        '完成：若要获取全部 3 个偏导数 (∂F/∂a, ∂F/∂b, ∂F/∂c)，前向模式需分别令 p=e₁, e₂, e₃ 扫描 3 次！',
      ]
      return msgs[Math.min(s, msgs.length - 1)]
    } else {
      const msgs = [
        '第 0 步：先完成一次前向求值并缓存中间结果 u = ab、v = u + c、F = v²。',
        '第 1 步（逆序起点）：初始化输出敏感度 F̄ = 1。',
        '第 2 步（过平方结点）：v̄ = (∂F/∂v)·F̄ = 2v·F̄。',
        '第 3 步（过加法结点）：ū += 1·v̄，c̄ += 1·v̄（两条入边各自接收 v̄）。',
        '第 4 步（过乘法结点）：ā += b·ū，b̄ += a·ū（交叉乘以另一个前向缓存值）。',
        '完成：仅用 1 次前向 + 1 次反向扫描，一次性拿到完整梯度 ∇F = (ā, b̄, c̄)ᵀ！',
      ]
      return msgs[Math.min(s, msgs.length - 1)]
    }
  } else {
    if (mode.value === 'forward') {
      const msgs = [
        '第 0 步：设定输入 (x, y) 与方向种子 (ẋ, ẏ)。',
        '第 1 步：乘法分支 u = xy，u̇ = y·ẋ + x·ẏ。',
        '第 2 步：正弦分支 v = sin(u)，v̇ = cos(u)·u̇。',
        '第 3 步：平方分支 w = x²，ẇ = 2x·ẋ。',
        '第 4 步：汇合加法 F = v + w，Ḟ = v̇ + ẇ。',
        '第 5 步：一次前向得到 ∂F/∂x 或 ∂F/∂y（取决于所选种子）。',
        '完成：在分叉 DAG 中，前向模式每跑一次只算出一个方向导数。',
      ]
      return msgs[Math.min(s, msgs.length - 1)]
    } else {
      const msgs = [
        '第 0 步：前向求值并缓存 u = xy, v = sin(u), w = x², F = v + w。',
        '第 1 步：初始化 F̄ = 1。',
        '第 2 步：反向穿过加法 F = v + w，得 v̄ = 1, w̄ = 1。',
        '第 3 步：反向穿过正弦 v = sin(u)，得 ū = cos(u)·v̄。',
        '第 4 步：沿上路 u=xy 传递：x̄ += y·ū，ȳ += x·ū。',
        '第 5 步（关键分叉累加！）：沿下路 w=x² 传递：x̄ += 2x·w̄，与上路贡献相加而非覆盖！',
        '完成：DAG 逆拓扑序 + 分叉处 “+=” 累加，一次反向算出完整 ∇F(x, y)！',
      ]
      return msgs[Math.min(s, msgs.length - 1)]
    }
  }
})

function fmt(n: number) {
  return Number.isFinite(n) ? (Math.abs(n) < 1e-9 ? '0' : n.toFixed(2).replace(/\.00$/, '')) : 'NaN'
}
</script>

<template>
  <Widget title="自动微分计算图步进实验室（前向 JVP vs 反向 VJP 与 DAG 分叉累加）">
    <p class="widget-note">
      切换原课件的两个经典计算图与求导模式，点击「下一步」或拖动步进条，观察局部导数如何在 DAG 上正向/反向流动，体会“为何一次反向即可拿全梯度”与“分叉处为何必须累加”。
    </p>

    <div class="ctrl">
      <div class="seg">
        <button type="button" :class="{ on: graphKey === 'quad' }" @click="setGraph('quad')">例 1：F=(ab+c)² (P9–19)</button>
        <button type="button" :class="{ on: graphKey === 'branch' }" @click="setGraph('branch')">例 2：sin(xy)+x² 分叉图 (P22)</button>
      </div>
      <div class="seg">
        <button type="button" :class="{ on: mode === 'forward' }" @click="setMode('forward')">前向模式 (JVP)</button>
        <button type="button" :class="{ on: mode === 'reverse' }" @click="setMode('reverse')">反向模式 (VJP)</button>
      </div>
    </div>

    <div class="ctrl" v-if="graphKey === 'quad'">
      <label>a = {{ aVal }} <input type="range" min="-3" max="4" step="1" v-model.number="aVal" style="width:88px"></label>
      <label>b = {{ bVal }} <input type="range" min="-3" max="4" step="1" v-model.number="bVal" style="width:88px"></label>
      <label>c = {{ cVal }} <input type="range" min="-3" max="4" step="1" v-model.number="cVal" style="width:88px"></label>
      <div class="seg" v-if="mode === 'forward'">
        <button type="button" :class="{ on: seedPreset === 'e1' }" @click="seedPreset = 'e1'">p=e₁(1,0,0)</button>
        <button type="button" :class="{ on: seedPreset === 'e2' }" @click="seedPreset = 'e2'">p=e₂(0,1,0)</button>
        <button type="button" :class="{ on: seedPreset === 'e3' }" @click="seedPreset = 'e3'">p=e₃(0,0,1)</button>
        <button type="button" :class="{ on: seedPreset === 'diag' }" @click="seedPreset = 'diag'">p=(1,1,-1)</button>
      </div>
    </div>

    <div class="ctrl" v-else>
      <label>x = {{ xVal.toFixed(1) }} <input type="range" min="-2" max="2.5" step="0.1" v-model.number="xVal" style="width:100px"></label>
      <label>y = {{ yVal.toFixed(1) }} <input type="range" min="-2" max="2.5" step="0.1" v-model.number="yVal" style="width:100px"></label>
      <div class="seg" v-if="mode === 'forward'">
        <button type="button" :class="{ on: branchSeed === 'ex' }" @click="branchSeed = 'ex'">p=(1,0) 求 ∂F/∂x</button>
        <button type="button" :class="{ on: branchSeed === 'ey' }" @click="branchSeed = 'ey'">p=(0,1) 求 ∂F/∂y</button>
      </div>
    </div>

    <div class="ctrl">
      <button type="button" class="btn" @click="step = Math.max(0, step - 1)">上一步</button>
      <button type="button" class="btn primary" @click="step = Math.min(maxStep, step + 1)">下一步</button>
      <label>步进：{{ step }} / {{ maxStep }}
        <input type="range" min="0" :max="maxStep" step="1" v-model.number="step" style="width:130px">
      </label>
    </div>

    <div class="out prose" style="margin-bottom:10px;">
      <span class="lbl">{{ mode === 'forward' ? '前向模式（沿输入方向传播切向量 JVP）' : '反向模式（沿逆拓扑序传播伴随量 VJP）' }}</span>
      {{ stepDesc }}
    </div>

    <!-- Graph 1 SVG -->
    <svg v-if="graphKey === 'quad'" viewBox="0 0 640 245" style="width:100%; background:var(--vp-c-bg); border:1px solid var(--line); border-radius:10px;">
      <defs>
        <marker id="m5-arr-fwd" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
          <path d="M 0 1 L 10 5 L 0 9 z" style="fill: var(--prin);" />
        </marker>
        <marker id="m5-arr-rev" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
          <path d="M 0 1 L 10 5 L 0 9 z" style="fill: var(--accent);" />
        </marker>
        <marker id="m5-arr-dim" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
          <path d="M 0 1 L 10 5 L 0 9 z" style="fill: var(--ink-3);" />
        </marker>
      </defs>

      <!-- Edges -->
      <!-- a -> u, b -> u -->
      <line x1="110" y1="54" x2="218" y2="96" :style="{ stroke: (mode==='forward' && step>=1) ? 'var(--prin)' : (mode==='reverse' && step>=4) ? 'var(--accent)' : 'var(--line)', strokeWidth: ((mode==='forward'&&step>=1)||(mode==='reverse'&&step>=4)) ? 2.6 : 1.6 }" :marker-end="mode==='forward'&&step>=1 ? 'url(#m5-arr-fwd)' : 'url(#m5-arr-dim)'" />
      <line x1="110" y1="138" x2="218" y2="108" :style="{ stroke: (mode==='forward' && step>=1) ? 'var(--prin)' : (mode==='reverse' && step>=4) ? 'var(--accent)' : 'var(--line)', strokeWidth: ((mode==='forward'&&step>=1)||(mode==='reverse'&&step>=4)) ? 2.6 : 1.6 }" :marker-end="mode==='forward'&&step>=1 ? 'url(#m5-arr-fwd)' : 'url(#m5-arr-dim)'" />
      <!-- u -> v, c -> v -->
      <line x1="316" y1="102" x2="378" y2="128" :style="{ stroke: (mode==='forward' && step>=2) ? 'var(--prin)' : (mode==='reverse' && step>=3) ? 'var(--accent)' : 'var(--line)', strokeWidth: ((mode==='forward'&&step>=2)||(mode==='reverse'&&step>=3)) ? 2.6 : 1.6 }" :marker-end="mode==='forward'&&step>=2 ? 'url(#m5-arr-fwd)' : 'url(#m5-arr-dim)'" />
      <line x1="110" y1="204" x2="378" y2="146" :style="{ stroke: (mode==='forward' && step>=2) ? 'var(--prin)' : (mode==='reverse' && step>=3) ? 'var(--accent)' : 'var(--line)', strokeWidth: ((mode==='forward'&&step>=2)||(mode==='reverse'&&step>=3)) ? 2.6 : 1.6 }" :marker-end="mode==='forward'&&step>=2 ? 'url(#m5-arr-fwd)' : 'url(#m5-arr-dim)'" />
      <!-- v -> F -->
      <line x1="476" y1="136" x2="532" y2="136" :style="{ stroke: (mode==='forward' && step>=3) ? 'var(--prin)' : (mode==='reverse' && step>=2) ? 'var(--accent)' : 'var(--line)', strokeWidth: ((mode==='forward'&&step>=3)||(mode==='reverse'&&step>=2)) ? 2.6 : 1.6 }" :marker-end="mode==='forward'&&step>=3 ? 'url(#m5-arr-fwd)' : 'url(#m5-arr-dim)'" />

      <!-- Reverse flow dashed overlay arrows -->
      <g v-if="mode === 'reverse'">
        <path v-if="step >= 2" d="M 532 120 Q 504 102 478 120" fill="none" stroke-dasharray="4,3" style="stroke:var(--accent); stroke-width:2.2;" marker-end="url(#m5-arr-rev)" />
        <text v-if="step >= 2" x="505" y="98" text-anchor="middle" font-size="11" font-weight="700" style="fill:var(--accent);">×2v</text>

        <path v-if="step >= 3" d="M 378 115 Q 348 92 318 92" fill="none" stroke-dasharray="4,3" style="stroke:var(--accent); stroke-width:2.2;" marker-end="url(#m5-arr-rev)" />
        <text v-if="step >= 3" x="352" y="90" text-anchor="middle" font-size="11" font-weight="700" style="fill:var(--accent);">×1</text>

        <path v-if="step >= 3" d="M 380 158 Q 245 208 114 214" fill="none" stroke-dasharray="4,3" style="stroke:var(--accent); stroke-width:2.2;" marker-end="url(#m5-arr-rev)" />
        <text v-if="step >= 3" x="260" y="206" text-anchor="middle" font-size="11" font-weight="700" style="fill:var(--accent);">×1</text>

        <path v-if="step >= 4" d="M 218 82 Q 168 48 114 44" fill="none" stroke-dasharray="4,3" style="stroke:var(--accent); stroke-width:2.2;" marker-end="url(#m5-arr-rev)" />
        <text v-if="step >= 4" x="172" y="48" text-anchor="middle" font-size="11" font-weight="700" style="fill:var(--accent);">×b</text>

        <path v-if="step >= 4" d="M 218 118 Q 168 148 114 150" fill="none" stroke-dasharray="4,3" style="stroke:var(--accent); stroke-width:2.2;" marker-end="url(#m5-arr-rev)" />
        <text v-if="step >= 4" x="172" y="156" text-anchor="middle" font-size="11" font-weight="700" style="fill:var(--accent);">×a</text>
      </g>

      <!-- Nodes: a, b, c -->
      <g>
        <rect x="20" y="28" width="90" height="48" rx="9" :style="{ fill: 'var(--paper)', stroke: (mode==='reverse'&&step>=4)?'var(--accent)':(mode==='forward'?'var(--prin)':'var(--line)'), strokeWidth: 2 }" />
        <text x="65" y="48" text-anchor="middle" font-size="13" font-weight="700" style="fill:var(--ink);">a = {{ fmt(quadData.a) }}</text>
        <text x="65" y="67" text-anchor="middle" font-size="11.5" font-weight="600" :style="{ fill: mode==='forward' ? 'var(--prin)' : (step>=4 ? 'var(--accent)' : 'var(--ink-3)') }">
          {{ mode === 'forward' ? `ȧ = ${fmt(quadData.da)}` : (step >= 4 ? `ā = ${fmt(quadData.ab)}` : 'ā = ?') }}
        </text>
      </g>

      <g>
        <rect x="20" y="112" width="90" height="48" rx="9" :style="{ fill: 'var(--paper)', stroke: (mode==='reverse'&&step>=4)?'var(--accent)':(mode==='forward'?'var(--prin)':'var(--line)'), strokeWidth: 2 }" />
        <text x="65" y="132" text-anchor="middle" font-size="13" font-weight="700" style="fill:var(--ink);">b = {{ fmt(quadData.b) }}</text>
        <text x="65" y="151" text-anchor="middle" font-size="11.5" font-weight="600" :style="{ fill: mode==='forward' ? 'var(--prin)' : (step>=4 ? 'var(--accent)' : 'var(--ink-3)') }">
          {{ mode === 'forward' ? `ḃ = ${fmt(quadData.db)}` : (step >= 4 ? `b̄ = ${fmt(quadData.bb)}` : 'b̄ = ?') }}
        </text>
      </g>

      <g>
        <rect x="20" y="182" width="90" height="48" rx="9" :style="{ fill: 'var(--paper)', stroke: (mode==='reverse'&&step>=3)?'var(--accent)':(mode==='forward'?'var(--prin)':'var(--line)'), strokeWidth: 2 }" />
        <text x="65" y="202" text-anchor="middle" font-size="13" font-weight="700" style="fill:var(--ink);">c = {{ fmt(quadData.c) }}</text>
        <text x="65" y="221" text-anchor="middle" font-size="11.5" font-weight="600" :style="{ fill: mode==='forward' ? 'var(--prin)' : (step>=3 ? 'var(--accent)' : 'var(--ink-3)') }">
          {{ mode === 'forward' ? `ċ = ${fmt(quadData.dc)}` : (step >= 3 ? `c̄ = ${fmt(quadData.cb)}` : 'c̄ = ?') }}
        </text>
      </g>

      <!-- u = ab -->
      <g>
        <rect x="220" y="76" width="96" height="52" rx="9" :style="{ fill: 'var(--bg2)', stroke: (mode==='forward'&&step>=1)?'var(--prin)':(mode==='reverse'&&step>=3)?'var(--accent)':'var(--line)', strokeWidth: 2 }" />
        <text x="268" y="97" text-anchor="middle" font-size="12.5" font-weight="700" style="fill:var(--ink);">u = ab = {{ fmt(quadData.u) }}</text>
        <text x="268" y="117" text-anchor="middle" font-size="11.5" font-weight="600" :style="{ fill: mode==='forward' ? (step>=1 ? 'var(--prin)' : 'var(--ink-3)') : (step>=3 ? 'var(--accent)' : 'var(--ink-3)') }">
          {{ mode === 'forward' ? (step >= 1 ? `u̇ = ${fmt(quadData.du)}` : 'u̇ = ?') : (step >= 3 ? `ū = ${fmt(quadData.ub)}` : 'ū = ?') }}
        </text>
      </g>

      <!-- v = u + c -->
      <g>
        <rect x="380" y="110" width="96" height="52" rx="9" :style="{ fill: 'var(--bg2)', stroke: (mode==='forward'&&step>=2)?'var(--prin)':(mode==='reverse'&&step>=2)?'var(--accent)':'var(--line)', strokeWidth: 2 }" />
        <text x="428" y="131" text-anchor="middle" font-size="12.5" font-weight="700" style="fill:var(--ink);">v = u+c = {{ fmt(quadData.v) }}</text>
        <text x="428" y="151" text-anchor="middle" font-size="11.5" font-weight="600" :style="{ fill: mode==='forward' ? (step>=2 ? 'var(--prin)' : 'var(--ink-3)') : (step>=2 ? 'var(--accent)' : 'var(--ink-3)') }">
          {{ mode === 'forward' ? (step >= 2 ? `v̇ = ${fmt(quadData.dv)}` : 'v̇ = ?') : (step >= 2 ? `v̄ = ${fmt(quadData.vb)}` : 'v̄ = ?') }}
        </text>
      </g>

      <!-- F = v^2 -->
      <g>
        <rect x="534" y="110" width="92" height="52" rx="9" :style="{ fill: 'var(--ex-bg)', stroke: (mode==='forward'&&step>=3)?'var(--ex)':(mode==='reverse'&&step>=1)?'var(--accent)':'var(--ex)', strokeWidth: 2.2 }" />
        <text x="580" y="131" text-anchor="middle" font-size="12.5" font-weight="700" style="fill:var(--ink);">F = v² = {{ fmt(quadData.F) }}</text>
        <text x="580" y="151" text-anchor="middle" font-size="11.5" font-weight="700" :style="{ fill: mode==='forward' ? (step>=3 ? 'var(--ex)' : 'var(--ink-3)') : (step>=1 ? 'var(--accent)' : 'var(--ink-3)') }">
          {{ mode === 'forward' ? (step >= 3 ? `Ḟ = ${fmt(quadData.dF)}` : 'Ḟ = ?') : (step >= 1 ? 'F̄ = 1' : 'F̄ = ?') }}
        </text>
      </g>
    </svg>

    <!-- Graph 2 SVG: F(x, y) = sin(x*y) + x^2 (DAG Branching!) -->
    <svg v-else viewBox="0 0 640 245" style="width:100%; background:var(--vp-c-bg); border:1px solid var(--line); border-radius:10px;">
      <defs>
        <marker id="m5-b-fwd" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
          <path d="M 0 1 L 10 5 L 0 9 z" style="fill: var(--prin);" />
        </marker>
        <marker id="m5-b-rev" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
          <path d="M 0 1 L 10 5 L 0 9 z" style="fill: var(--accent);" />
        </marker>
        <marker id="m5-b-hi" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
          <path d="M 0 1 L 10 5 L 0 9 z" style="fill: var(--hw);" />
        </marker>
        <marker id="m5-b-dim" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
          <path d="M 0 1 L 10 5 L 0 9 z" style="fill: var(--ink-3);" />
        </marker>
      </defs>

      <!-- Edges: x->u, y->u, x->w, u->v, v->F, w->F -->
      <line x1="112" y1="74" x2="196" y2="62" :style="{ stroke: (mode==='forward'&&step>=1)?'var(--prin)':(mode==='reverse'&&step>=4)?'var(--accent)':'var(--line)', strokeWidth: 2.2 }" :marker-end="mode==='forward'&&step>=1 ? 'url(#m5-b-fwd)' : 'url(#m5-b-dim)'" />
      <line x1="112" y1="168" x2="196" y2="78" :style="{ stroke: (mode==='forward'&&step>=1)?'var(--prin)':(mode==='reverse'&&step>=4)?'var(--accent)':'var(--line)', strokeWidth: 2.2 }" :marker-end="mode==='forward'&&step>=1 ? 'url(#m5-b-fwd)' : 'url(#m5-b-dim)'" />
      <!-- x -> w (branch 2!) -->
      <path d="M 112 92 Q 180 185 270 185" fill="none" :style="{ stroke: (mode==='forward'&&step>=3)?'var(--hw)':(mode==='reverse'&&step>=5)?'var(--hw)':'var(--line)', strokeWidth: ((mode==='forward'&&step>=3)||(mode==='reverse'&&step>=5)) ? 2.8 : 1.8 }" :marker-end="mode==='forward'&&step>=3 ? 'url(#m5-b-hi)' : 'url(#m5-b-dim)'" />
      <!-- u -> v -->
      <line x1="300" y1="64" x2="362" y2="64" :style="{ stroke: (mode==='forward'&&step>=2)?'var(--prin)':(mode==='reverse'&&step>=3)?'var(--accent)':'var(--line)', strokeWidth: 2.2 }" :marker-end="mode==='forward'&&step>=2 ? 'url(#m5-b-fwd)' : 'url(#m5-b-dim)'" />
      <!-- v -> F -->
      <line x1="468" y1="68" x2="528" y2="112" :style="{ stroke: (mode==='forward'&&step>=4)?'var(--prin)':(mode==='reverse'&&step>=2)?'var(--accent)':'var(--line)', strokeWidth: 2.2 }" :marker-end="mode==='forward'&&step>=4 ? 'url(#m5-b-fwd)' : 'url(#m5-b-dim)'" />
      <!-- w -> F -->
      <line x1="382" y1="184" x2="528" y2="138" :style="{ stroke: (mode==='forward'&&step>=4)?'var(--prin)':(mode==='reverse'&&step>=2)?'var(--accent)':'var(--line)', strokeWidth: 2.2 }" :marker-end="mode==='forward'&&step>=4 ? 'url(#m5-b-fwd)' : 'url(#m5-b-dim)'" />

      <!-- Reverse path contribution labels on x's two incoming branches -->
      <g v-if="mode === 'reverse'">
        <path v-if="step >= 4" d="M 196 48 Q 154 36 114 58" fill="none" stroke-dasharray="4,3" style="stroke:var(--accent); stroke-width:2.2;" marker-end="url(#m5-b-rev)" />
        <text v-if="step >= 4" x="155" y="34" text-anchor="middle" font-size="11" font-weight="700" style="fill:var(--accent);">路径1: +{{ fmt(branchData.xbFromU) }}</text>

        <path v-if="step >= 5" d="M 270 202 Q 168 210 100 112" fill="none" stroke-dasharray="4,3" style="stroke:var(--hw); stroke-width:2.5;" marker-end="url(#m5-b-hi)" />
        <text v-if="step >= 5" x="184" y="226" text-anchor="middle" font-size="11.5" font-weight="700" style="fill:var(--hw);">路径2 (累加 +=): +{{ fmt(branchData.xbFromW) }}</text>
      </g>

      <!-- Nodes -->
      <g>
        <rect x="16" y="54" width="96" height="54" rx="9" :style="{ fill: 'var(--paper)', stroke: (mode==='reverse'&&step>=5)?'var(--hw)':(mode==='reverse'&&step>=4)?'var(--accent)':'var(--prin)', strokeWidth: 2.2 }" />
        <text x="64" y="75" text-anchor="middle" font-size="12.5" font-weight="700" style="fill:var(--ink);">x = {{ fmt(branchData.x) }}</text>
        <text x="64" y="96" text-anchor="middle" font-size="11.5" font-weight="700" :style="{ fill: mode==='forward' ? 'var(--prin)' : (step>=5 ? 'var(--hw)' : step>=4 ? 'var(--accent)' : 'var(--ink-3)') }">
          {{ mode==='forward' ? `ẋ = ${fmt(branchData.dx)}` : (step>=5 ? `x̄ = ${fmt(branchData.xb)}` : step>=4 ? `x̄ = ${fmt(branchData.xbFromU)} (暂)` : 'x̄ = 0') }}
        </text>
      </g>

      <g>
        <rect x="16" y="146" width="96" height="50" rx="9" :style="{ fill: 'var(--paper)', stroke: (mode==='reverse'&&step>=4)?'var(--accent)':'var(--line)', strokeWidth: 2 }" />
        <text x="64" y="167" text-anchor="middle" font-size="12.5" font-weight="700" style="fill:var(--ink);">y = {{ fmt(branchData.y) }}</text>
        <text x="64" y="186" text-anchor="middle" font-size="11.5" font-weight="600" :style="{ fill: mode==='forward' ? 'var(--prin)' : (step>=4 ? 'var(--accent)' : 'var(--ink-3)') }">
          {{ mode==='forward' ? `ẏ = ${fmt(branchData.dy)}` : (step>=4 ? `ȳ = ${fmt(branchData.yb)}` : 'ȳ = 0') }}
        </text>
      </g>

      <g>
        <rect x="198" y="38" width="102" height="52" rx="9" :style="{ fill: 'var(--bg2)', stroke: (mode==='forward'&&step>=1)?'var(--prin)':(mode==='reverse'&&step>=3)?'var(--accent)':'var(--line)', strokeWidth: 2 }" />
        <text x="249" y="59" text-anchor="middle" font-size="12" font-weight="700" style="fill:var(--ink);">u = xy = {{ fmt(branchData.u) }}</text>
        <text x="249" y="79" text-anchor="middle" font-size="11.5" font-weight="600" :style="{ fill: mode==='forward' ? (step>=1?'var(--prin)':'var(--ink-3)') : (step>=3?'var(--accent)':'var(--ink-3)') }">
          {{ mode==='forward' ? (step>=1 ? `u̇ = ${fmt(branchData.du)}` : 'u̇ = ?') : (step>=3 ? `ū = ${fmt(branchData.ub)}` : 'ū = ?') }}
        </text>
      </g>

      <g>
        <rect x="364" y="38" width="104" height="52" rx="9" :style="{ fill: 'var(--bg2)', stroke: (mode==='forward'&&step>=2)?'var(--prin)':(mode==='reverse'&&step>=2)?'var(--accent)':'var(--line)', strokeWidth: 2 }" />
        <text x="416" y="59" text-anchor="middle" font-size="12" font-weight="700" style="fill:var(--ink);">v = sin u = {{ fmt(branchData.v) }}</text>
        <text x="416" y="79" text-anchor="middle" font-size="11.5" font-weight="600" :style="{ fill: mode==='forward' ? (step>=2?'var(--prin)':'var(--ink-3)') : (step>=2?'var(--accent)':'var(--ink-3)') }">
          {{ mode==='forward' ? (step>=2 ? `v̇ = ${fmt(branchData.dv)}` : 'v̇ = ?') : (step>=2 ? `v̄ = ${fmt(branchData.vb)}` : 'v̄ = ?') }}
        </text>
      </g>

      <g>
        <rect x="272" y="158" width="110" height="52" rx="9" :style="{ fill: 'var(--bg2)', stroke: (mode==='forward'&&step>=3)?'var(--hw)':(mode==='reverse'&&step>=2)?'var(--accent)':'var(--line)', strokeWidth: 2 }" />
        <text x="327" y="179" text-anchor="middle" font-size="12" font-weight="700" style="fill:var(--ink);">w = x² = {{ fmt(branchData.w) }}</text>
        <text x="327" y="199" text-anchor="middle" font-size="11.5" font-weight="600" :style="{ fill: mode==='forward' ? (step>=3?'var(--hw)':'var(--ink-3)') : (step>=2?'var(--accent)':'var(--ink-3)') }">
          {{ mode==='forward' ? (step>=3 ? `ẇ = ${fmt(branchData.dw)}` : 'ẇ = ?') : (step>=2 ? `w̄ = ${fmt(branchData.wb)}` : 'w̄ = ?') }}
        </text>
      </g>

      <g>
        <rect x="530" y="98" width="96" height="54" rx="9" :style="{ fill: 'var(--ex-bg)', stroke: 'var(--ex)', strokeWidth: 2.2 }" />
        <text x="578" y="120" text-anchor="middle" font-size="12" font-weight="700" style="fill:var(--ink);">F = v+w = {{ fmt(branchData.F) }}</text>
        <text x="578" y="140" text-anchor="middle" font-size="11.5" font-weight="700" :style="{ fill: mode==='forward' ? (step>=4?'var(--ex)':'var(--ink-3)') : (step>=1?'var(--accent)':'var(--ink-3)') }">
          {{ mode==='forward' ? (step>=4 ? `Ḟ = ${fmt(branchData.dF)}` : 'Ḟ = ?') : (step>=1 ? 'F̄ = 1' : 'F̄ = ?') }}
        </text>
      </g>
    </svg>

    <div class="stats" v-if="graphKey === 'quad'">
      <div class="stat"><b>{{ fmt(quadData.F) }}</b><span>函数值 F(a,b,c)</span></div>
      <div class="stat"><b class="ok-c">({{ fmt(quadData.ab) }}, {{ fmt(quadData.bb) }}, {{ fmt(quadData.cb) }})ᵀ</b><span>完整梯度 ∇F（反向 1 次扫描）</span></div>
      <div class="stat"><b style="color:var(--prin)">{{ fmt(quadData.dF) }}</b><span>当前前向 JVP = ∇F·p</span></div>
      <div class="stat"><b>O(T) vs O(nT)</b><span>反向 1 次 vs 前向 n 次求全梯度</span></div>
    </div>
    <div class="stats" v-else>
      <div class="stat"><b>{{ fmt(branchData.F) }}</b><span>函数值 F(x,y)</span></div>
      <div class="stat"><b class="ok-c">({{ fmt(branchData.xb) }}, {{ fmt(branchData.yb) }})ᵀ</b><span>完整梯度 ∇F(x,y)</span></div>
      <div class="stat"><b style="color:var(--hw)">{{ fmt(branchData.xbFromU) }} + {{ fmt(branchData.xbFromW) }} = {{ fmt(branchData.xb) }}</b><span>分叉点 x̄ 两条路径累加</span></div>
    </div>
  </Widget>
</template>
