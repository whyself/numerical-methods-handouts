<script setup lang="ts">
import { ref, computed } from 'vue'

type LabTab = 'cond' | 'iter'
const tab = ref<LabTab>('cond')

// --- Tab 1: Condition Number vs Determinant Lab (H5 Q3 + H4 Q5) ---
type MatPreset = 'epsI' | 'stretch' | 'shear' | 'hilbert'
const matPreset = ref<MatPreset>('epsI')
const param = ref(0.15) // meaning depends on preset

function pickMat(k: MatPreset) {
  matPreset.value = k
  if (k === 'epsI') param.value = 0.15
  else if (k === 'stretch') param.value = 4.0
  else if (k === 'shear') param.value = 3.5
  else param.value = 0.5
}

const matInfo = computed(() => {
  let a = 1, b = 0, c = 0, d = 1
  let desc = ''
  if (matPreset.value === 'epsI') {
    const e = param.value
    a = e; b = 0; c = 0; d = e
    desc = '【H5 Q3 反例】整体缩小 ε 倍：det(A) = ε² 趋近于 0，但单位圆依然变成正圆，所有方向缩放一致，κ₂(A) 恒等于 1（绝对良态）！'
  } else if (matPreset.value === 'stretch') {
    const m = param.value
    a = m; b = 0; c = 0; d = 1 / m
    desc = '【反向反例】保面积拉伸：det(A) = M · (1/M) = 1 远离 0，但椭圆被拉得极扁，条件数 κ₂(A) = M² 急剧恶化！'
  } else if (matPreset.value === 'shear') {
    const m = param.value
    a = 1; b = m; c = 0; d = 1
    desc = '【剪切矩阵】det(A) 恒等于 1，却把单位圆强烈斜拉成细长椭圆，条件数近似 M²！行列式完全不能替代条件数。'
  } else {
    a = 1; b = 0.5; c = 0.5; d = 1 / 3
    desc = '【2×2 Hilbert 矩阵】经典病态矩阵：两列夹角极小，det = 1/12 ≈ 0.083，但 κ₂ ≈ 19.28；高阶 Hilbert 矩阵条件数呈指数爆炸。'
  }

  const det = a * d - b * c
  const frob = Math.sqrt(a * a + b * b + c * c + d * d)

  // Exact singular values via A^T A eigenvalues
  const g11 = a * a + c * c
  const g12 = a * b + c * d
  const g22 = b * b + d * d
  const tr = g11 + g22
  const disc = Math.sqrt(Math.max(0, (g11 - g22) ** 2 + 4 * g12 * g12))
  const s1 = Math.sqrt(Math.max(1e-12, (tr + disc) / 2))
  const s2 = Math.sqrt(Math.max(1e-12, (tr - disc) / 2))
  const cond2 = s1 / s2

  // Generate unit circle & image ellipse points (normalized to fit SVG neatly)
  const scale = Math.min(72 / Math.max(s1, 0.25), 85)
  const ellipsePts: string[] = []
  for (let i = 0; i <= 72; i++) {
    const th = (2 * Math.PI * i) / 72
    const ux = Math.cos(th), uy = Math.sin(th)
    const vx = a * ux + b * uy
    const vy = c * ux + d * uy
    ellipsePts.push(`${(370 + vx * scale).toFixed(1)},${(112 - vy * scale).toFixed(1)}`)
  }

  // Image of e1 and e2
  const ae1 = [370 + a * scale, 112 - c * scale]
  const ae2 = [370 + b * scale, 112 - d * scale]

  return { a, b, c, d, det, frob, s1, s2, cond2, desc, ellipseStr: ellipsePts.join(' '), ae1, ae2, scale }
})

// --- Tab 2: Jacobi vs Gauss-Seidel Iterative Convergence Lab (L6 P15-30) ---
type IterPreset = 'dom' | 'swapped' | 'mild'
const iterPreset = ref<IterPreset>('dom')
const stepsShow = ref(6)

const iterConfig = computed(() => {
  if (iterPreset.value === 'dom') {
    // 3u + v = 5, u + 2v = 5 (L6 P15, P19) -> exact (1, 2)
    return {
      title: '严格对角占优：3u + v = 5, u + 2v = 5（L6 P15 & P19）',
      A: [[3, 1], [1, 2]],
      b: [5, 5],
      exact: [1, 2],
      note: '严格对角占优 ⇒ 谱半径 ρ < 1，Jacobi 与 Gauss–Seidel 都必收敛到 (1, 2)，且 Gauss–Seidel 因为立刻使用最新分量 u_{k+1}，谱半径恰好平方（速度翻倍）！',
    }
  } else if (iterPreset.value === 'swapped') {
    // u + 2v = 5, 3u + v = 5 (L6 P16) -> exact (1, 2), diverges!
    return {
      title: '交换两行破坏对角占优：u + 2v = 5, 3u + v = 5（L6 P16）',
      A: [[1, 2], [3, 1]],
      b: [5, 5],
      exact: [1, 2],
      note: '解还是同一个 (1, 2)，但仅仅交换了两个方程的顺序，对角占优被破坏、谱半径 ρ > 1，迭代轨迹立刻向外螺旋爆炸发散！',
    }
  } else {
    // 2.2u + 1.4v = 5, 1.2u + 2.0v = 5.2 -> exact (1, 2)
    return {
      title: '弱对角占优（慢收敛）：2.2u + 1.4v = 5, 1.2u + 2.0v = 5.2',
      A: [[2.2, 1.4], [1.2, 2.0]],
      b: [5, 5.2],
      exact: [1, 2],
      note: '对角优势越微弱，谱半径越接近 1，收敛所需步数越多；此时 Gauss–Seidel 的 ρ_GS = ρ_J² 加速优势更加明显！',
    }
  }
})

const iterResult = computed(() => {
  const { A, b, exact } = iterConfig.value
  const a11 = A[0][0], a12 = A[0][1], a21 = A[1][0], a22 = A[1][1]

  // Spectral radius for 2x2 Jacobi: B_J = [[0, -a12/a11], [-a21/a22, 0]] -> eig = ±sqrt((a12*a21)/(a11*a22))
  const prod = Math.abs((a12 * a21) / (a11 * a22))
  const rhoJ = Math.sqrt(prod)
  // Spectral radius for 2x2 Gauss-Seidel: B_GS = -(L+D)^{-1}U -> eigenvalues are 0 and (a12*a21)/(a11*a22)
  const rhoGS = prod

  const jac: [number, number][] = [[0, 0]]
  const gs: [number, number][] = [[0, 0]]
  for (let k = 0; k < stepsShow.value; k++) {
    const [ju, jv] = jac[k]
    jac.push([(b[0] - a12 * jv) / a11, (b[1] - a21 * ju) / a22])

    const [_gu, gv] = gs[k]
    const nu = (b[0] - a12 * gv) / a11
    const nv = (b[1] - a21 * nu) / a22
    gs.push([nu, nv])
  }

  const lastJ = jac[jac.length - 1]
  const lastGS = gs[gs.length - 1]
  const errJ = Math.hypot(lastJ[0] - exact[0], lastJ[1] - exact[1])
  const errGS = Math.hypot(lastGS[0] - exact[0], lastGS[1] - exact[1])

  return { jac, gs, rhoJ, rhoGS, errJ, errGS }
})

// Map (u, v) to SVG (viewBox 0 0 520 220)
const iterBounds = computed(() => {
  if (iterPreset.value === 'swapped') return { uMin: -12, uMax: 16, vMin: -12, vMax: 14 }
  return { uMin: -0.4, uMax: 2.6, vMin: -0.4, vMax: 3.1 }
})

function ix(u: number) {
  const { uMin, uMax } = iterBounds.value
  const clamped = Math.max(uMin - 1, Math.min(uMax + 1, u))
  return 45 + ((clamped - uMin) / (uMax - uMin)) * 435
}
function iy(v: number) {
  const { vMin, vMax } = iterBounds.value
  const clamped = Math.max(vMin - 1, Math.min(vMax + 1, v))
  return 195 - ((clamped - vMin) / (vMax - vMin)) * 170
}
</script>

<template>
  <Widget title="条件数 vs 行列式反例实验室 & 线性迭代谱半径实验室（L6 + H4 Q5 / H5 Q3）">
    <div class="ctrl">
      <div class="seg">
        <button type="button" :class="{ on: tab === 'cond' }" @click="tab = 'cond'">① 条件数 vs 行列式（H5 Q3 / H4 Q5）</button>
        <button type="button" :class="{ on: tab === 'iter' }" @click="tab = 'iter'">② Jacobi vs Gauss–Seidel 谱半径实验</button>
      </div>
    </div>

    <!-- TAB 1: CONDITION NUMBER VS DETERMINANT -->
    <template v-if="tab === 'cond'">
      <p class="widget-note">{{ matInfo.desc }}</p>
      <div class="ctrl">
        <div class="seg">
          <button type="button" :class="{ on: matPreset === 'epsI' }" @click="pickMat('epsI')">反例① εI₂（det→0, κ=1）</button>
          <button type="button" :class="{ on: matPreset === 'stretch' }" @click="pickMat('stretch')">反例② diag(M,1/M)（det=1, κ=M²）</button>
          <button type="button" :class="{ on: matPreset === 'shear' }" @click="pickMat('shear')">反例③ 剪切阵（det=1, 极病态）</button>
          <button type="button" :class="{ on: matPreset === 'hilbert' }" @click="pickMat('hilbert')">Hilbert 2×2</button>
        </div>
      </div>

      <div class="ctrl" v-if="matPreset !== 'hilbert'">
        <label v-if="matPreset === 'epsI'">
          缩放因子 ε = {{ param.toFixed(2) }}
          <input type="range" min="0.02" max="1.0" step="0.02" v-model.number="param">
        </label>
        <label v-else>
          拉伸/剪切参数 M = {{ param.toFixed(1) }}
          <input type="range" min="1.0" max="8.0" step="0.2" v-model.number="param">
        </label>
      </div>

      <div class="stats">
        <div class="stat">
          <b :class="Math.abs(matInfo.det) < 0.05 ? 'bad-c' : 'ok-c'">{{ matInfo.det.toFixed(4) }}</b>
          <span>行列式 det(A)</span>
        </div>
        <div class="stat">
          <b :class="matInfo.cond2 > 10 ? 'bad-c' : 'ok-c'">{{ matInfo.cond2.toFixed(2) }}</b>
          <span>条件数 κ₂(A) = σ₁ / σ₂</span>
        </div>
        <div class="stat">
          <b>{{ matInfo.s1.toFixed(2) }} ≤ {{ matInfo.frob.toFixed(2) }} ≤ {{ (Math.SQRT2 * matInfo.s1).toFixed(2) }}</b>
          <span>H4 Q5 实时验证：‖A‖₂ ≤ ‖A‖_F ≤ √r·‖A‖₂</span>
        </div>
      </div>

      <svg viewBox="0 0 520 220" style="width:100%; background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px; margin-top:6px;">
        <!-- Left: Unit Circle -->
        <text x="120" y="20" text-anchor="middle" font-size="12" font-weight="700" style="fill: var(--ink-2);">输入单位圆 ‖x‖₂ = 1</text>
        <line x1="40" y1="112" x2="200" y2="112" style="stroke: var(--line); stroke-width:1.2;" />
        <line x1="120" y1="32" x2="120" y2="192" style="stroke: var(--line); stroke-width:1.2;" />
        <circle cx="120" cy="112" r="56" fill="none" style="stroke: var(--prin); stroke-width:2.2;" />
        <line x1="120" y1="112" x2="176" y2="112" style="stroke: var(--accent); stroke-width:2.5;" />
        <line x1="120" y1="112" x2="120" y2="56" style="stroke: var(--ex); stroke-width:2.5;" />
        <text x="178" y="106" font-size="11" font-weight="700" style="fill: var(--accent);">e₁</text>
        <text x="125" y="54" font-size="11" font-weight="700" style="fill: var(--ex);">e₂</text>

        <!-- Center arrow -->
        <text x="242" y="98" text-anchor="middle" font-size="12" font-weight="700" style="fill: var(--ink-2);">A · x</text>
        <line x1="215" y1="112" x2="262" y2="112" style="stroke: var(--ink-3); stroke-width:2.2;" />
        <polygon points="262,107 272,112 262,117" style="fill: var(--ink-3);" />

        <!-- Right: Image Ellipse -->
        <text x="370" y="20" text-anchor="middle" font-size="12" font-weight="700" style="fill: var(--ink-2);">输出椭圆（长短半轴比 = κ₂）</text>
        <line x1="280" y1="112" x2="495" y2="112" style="stroke: var(--line); stroke-width:1.2;" />
        <line x1="370" y1="30" x2="370" y2="195" style="stroke: var(--line); stroke-width:1.2;" />
        <polygon :points="matInfo.ellipseStr" style="fill: var(--def-bg); stroke: var(--accent); stroke-width:2.3; fill-opacity:0.65;" />
        <line x1="370" y1="112" :x2="matInfo.ae1[0]" :y2="matInfo.ae1[1]" style="stroke: var(--accent); stroke-width:2.4;" />
        <line x1="370" y1="112" :x2="matInfo.ae2[0]" :y2="matInfo.ae2[1]" style="stroke: var(--ex); stroke-width:2.4;" />
        <text x="370" y="208" text-anchor="middle" font-size="11" style="fill: var(--ink-3);">σ₁ = ‖A‖₂ = {{ matInfo.s1.toFixed(3) }}，σ₂ = 1/‖A⁻¹‖₂ = {{ matInfo.s2.toFixed(3) }}</text>
      </svg>
    </template>

    <!-- TAB 2: ITERATIVE METHODS -->
    <template v-else>
      <p class="widget-note">{{ iterConfig.note }}</p>
      <div class="ctrl">
        <div class="seg">
          <button type="button" :class="{ on: iterPreset === 'dom' }" @click="iterPreset = 'dom'">严格对角占优（收敛）</button>
          <button type="button" :class="{ on: iterPreset === 'mild' }" @click="iterPreset = 'mild'">弱对角占优（慢收敛）</button>
          <button type="button" :class="{ on: iterPreset === 'swapped' }" @click="iterPreset = 'swapped'">交换行（发散反例）</button>
        </div>
        <label>
          迭代步数 k = {{ stepsShow }}
          <input type="range" min="1" max="10" step="1" v-model.number="stepsShow">
        </label>
      </div>

      <div class="stats">
        <div class="stat">
          <b :class="iterResult.rhoJ < 1 ? 'ok-c' : 'bad-c'">{{ iterResult.rhoJ.toFixed(3) }}</b>
          <span>Jacobi 谱半径 ρ(B_J)</span>
        </div>
        <div class="stat">
          <b :class="iterResult.rhoGS < 1 ? 'ok-c' : 'bad-c'">{{ iterResult.rhoGS.toFixed(3) }}</b>
          <span>Gauss–Seidel 谱半径 ρ(B_GS)</span>
        </div>
        <div class="stat">
          <b style="color:var(--accent)">{{ iterResult.errJ > 999 ? '>999' : iterResult.errJ.toFixed(4) }}</b>
          <span>Jacobi 第 {{ stepsShow }} 步误差</span>
        </div>
        <div class="stat">
          <b style="color:var(--ex)">{{ iterResult.errGS > 999 ? '>999' : iterResult.errGS.toFixed(4) }}</b>
          <span>Gauss–Seidel 第 {{ stepsShow }} 步误差</span>
        </div>
      </div>

      <svg viewBox="0 0 520 220" style="width:100%; background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px; margin-top:6px;">
        <!-- Axes -->
        <line x1="30" :y1="iy(0)" x2="495" :y2="iy(0)" style="stroke: var(--line); stroke-width:1.2;" />
        <line :x1="ix(0)" y1="15" :x2="ix(0)" y2="205" style="stroke: var(--line); stroke-width:1.2;" />
        <text x="480" :y="iy(0) - 5" font-size="11" style="fill: var(--ink-3);">u</text>
        <text :x="ix(0) + 6" y="26" font-size="11" style="fill: var(--ink-3);">v</text>

        <!-- Exact solution star -->
        <circle :cx="ix(iterConfig.exact[0])" :cy="iy(iterConfig.exact[1])" r="7" style="fill: var(--hw); stroke: var(--paper); stroke-width:2;" />
        <text :x="ix(iterConfig.exact[0]) + 10" :y="iy(iterConfig.exact[1]) - 6" font-size="11.5" font-weight="700" style="fill: var(--hw);">真解 x*=(1, 2)</text>

        <!-- Jacobi trajectory -->
        <polyline
          :points="iterResult.jac.map(p => `${ix(p[0]).toFixed(1)},${iy(p[1]).toFixed(1)}`).join(' ')"
          fill="none"
          style="stroke: var(--accent); stroke-width:2.3; stroke-dasharray: 5,3;"
        />
        <circle
          v-for="(p, idx) in iterResult.jac"
          :key="'jp'+idx"
          :cx="ix(p[0])" :cy="iy(p[1])" r="3.6"
          style="fill: var(--accent);"
        />

        <!-- Gauss-Seidel trajectory -->
        <polyline
          :points="iterResult.gs.map(p => `${ix(p[0]).toFixed(1)},${iy(p[1]).toFixed(1)}`).join(' ')"
          fill="none"
          style="stroke: var(--ex); stroke-width:2.5;"
        />
        <circle
          v-for="(p, idx) in iterResult.gs"
          :key="'gp'+idx"
          :cx="ix(p[0])" :cy="iy(p[1])" r="3.8"
          style="fill: var(--ex);"
        />

        <!-- Legend -->
        <text x="18" y="22" font-size="11.5" font-weight="600" style="fill: var(--accent);">- - - Jacobi 轨迹（用旧值更新）</text>
        <text x="18" y="38" font-size="11.5" font-weight="600" style="fill: var(--ex);">—— Gauss–Seidel 轨迹（立刻用最新值）</text>
      </svg>
    </template>
  </Widget>
</template>
