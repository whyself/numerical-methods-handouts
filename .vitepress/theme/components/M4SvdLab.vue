<script setup lang="ts">
import { ref, computed } from 'vue'

type TabKey = 'geom' | 'lowrank'
type MatPresetKey = 'spd' | 'sym_neg' | 'shear' | 'rank1'

const tab = ref<TabKey>('geom')
const matKey = ref<MatPresetKey>('shear')
const stage = ref(3.0) // 0=input, 1=V^T, 2=Sigma*V^T, 3=U*Sigma*V^T

interface Mat2Preset {
  name: string
  A: [[number, number], [number, number]]
  eigText: string
  note: string
}

const matPresets: Record<MatPresetKey, Mat2Preset> = {
  spd: {
    name: '对称正定阵',
    A: [[2.1, 0.7], [0.7, 1.3]],
    eigText: 'λ₁ = 2.50, λ₂ = 0.90',
    note: '实对称正定矩阵：特征值全为正，奇异值恰好等于特征值 σᵢ = λᵢ，且左、右奇异向量重合（U = V）。'
  },
  sym_neg: {
    name: '对称含负特征值',
    A: [[1.0, 1.8], [1.8, 1.0]],
    eigText: 'λ₁ = +2.80, λ₂ = −0.80',
    note: 'H5 问题 #1 核心：实对称但含负特征值！奇异值永远非负，满足 σᵢ = |λᵢ|（2.80 与 0.80），U 在负特征方向比 V 多了一个符号翻转！'
  },
  shear: {
    name: 'H5 Q1 剪切反例',
    A: [[1.0, 2.0], [0.0, 1.0]],
    eigText: 'λ₁ = λ₂ = 1.00（代数重数 2）',
    note: 'H5 问题 #1 经典非对称反例！上三角剪切阵特征值全为 1，但单位圆被剧烈拉斜：σ₁ ≈ 2.414, σ₂ ≈ 0.414，彻底打破 σᵢ = |λᵢ|！'
  },
  rank1: {
    name: '秩 1 奇异阵',
    A: [[1.6, 1.2], [0.8, 0.6]],
    eigText: 'λ₁ = 2.20, λ₂ = 0',
    note: '秩亏矩阵（σ₂ = 0）：第二主轴被压扁成 0，整个单位圆塌缩成一条过原点的线段！Stable Rank = 1 = rank(A)。'
  }
}

// Exact analytical 2x2 SVD: A = U * diag(s1, s2) * V^T
function svd2x2(A: [[number, number], [number, number]]) {
  const a = A[0][0], b = A[0][1], c = A[1][0], d = A[1][1]
  // A^T A = [[g11, g12], [g12, g22]]
  const g11 = a * a + c * c
  const g12 = a * b + c * d
  const g22 = b * b + d * d

  const tr = g11 + g22
  const diff = g11 - g22
  const disc = Math.hypot(diff, 2 * g12)
  const l1 = Math.max(0, 0.5 * (tr + disc))
  const l2 = Math.max(0, 0.5 * (tr - disc))
  const s1 = Math.sqrt(l1)
  const s2 = Math.sqrt(l2)

  // Right singular angle thetaV
  const thetaV = 0.5 * Math.atan2(2 * g12, diff)
  const cv = Math.cos(thetaV), sv = Math.sin(thetaV)
  const v1: [number, number] = [cv, sv]
  const v2: [number, number] = [-sv, cv]

  // u1 = A v1 / s1
  const av1: [number, number] = [a * v1[0] + b * v1[1], c * v1[0] + d * v1[1]]
  const u1: [number, number] = s1 > 1e-12 ? [av1[0] / s1, av1[1] / s1] : [1, 0]
  const av2: [number, number] = [a * v2[0] + b * v2[1], c * v2[0] + d * v2[1]]
  let u2: [number, number]
  let detSign = 1
  if (s2 > 1e-10) {
    u2 = [av2[0] / s2, av2[1] / s2]
    detSign = u1[0] * u2[1] - u1[1] * u2[0] >= 0 ? 1 : -1
  } else {
    u2 = [-u1[1], u1[0]]
    detSign = 1
  }
  const thetaU = Math.atan2(u1[1], u1[0])
  return { s1, s2, v1, v2, u1, u2, thetaV, thetaU, detSign }
}

const curSvd = computed(() => svd2x2(matPresets[matKey.value].A))

const geomStats = computed(() => {
  const { s1, s2 } = curSvd.value
  const cond = s2 > 1e-9 ? s1 / s2 : Infinity
  const srank = s1 > 1e-12 ? (s1 * s1 + s2 * s2) / (s1 * s1) : 0
  return { s1, s2, cond, srank }
})

function rotMat(ang: number): [[number, number], [number, number]] {
  const c = Math.cos(ang), s = Math.sin(ang)
  return [[c, -s], [s, c]]
}

function mul2(X: [[number, number], [number, number]], Y: [[number, number], [number, number]]): [[number, number], [number, number]] {
  return [
    [X[0][0] * Y[0][0] + X[0][1] * Y[1][0], X[0][0] * Y[0][1] + X[0][1] * Y[1][1]],
    [X[1][0] * Y[0][0] + X[1][1] * Y[1][0], X[1][0] * Y[0][1] + X[1][1] * Y[1][1]]
  ]
}

const curMat2 = computed(() => {
  const { s1, s2, thetaV, thetaU, detSign } = curSvd.value
  const t1 = Math.max(0, Math.min(1, stage.value))
  const t2 = Math.max(0, Math.min(1, stage.value - 1))
  const t3 = Math.max(0, Math.min(1, stage.value - 2))
  const Rvt = rotMat(-thetaV * t1)
  // If det(U) < 0 (reflection), smoothly scale y by (1 -> detSign*s2) during Sigma stage
  const sy = 1 + (detSign * s2 - 1) * t2
  const sx = 1 + (s1 - 1) * t2
  const S: [[number, number], [number, number]] = [[sx, 0], [0, sy]]
  const Ru = rotMat(thetaU * t3)
  return mul2(Ru, mul2(S, Rvt))
})

function apply2(M: [[number, number], [number, number]], p: [number, number]): [number, number] {
  return [M[0][0] * p[0] + M[0][1] * p[1], M[1][0] * p[0] + M[1][1] * p[1]]
}

const geomSvg = computed(() => {
  const M = curMat2.value
  const { v1, v2 } = curSvd.value
  const cx = 145, cy = 115, sc = 36
  const toSvg = (p: [number, number]) => ({ x: cx + p[0] * sc, y: cy - p[1] * sc })
  const pts: string[] = []
  for (let i = 0; i <= 72; i++) {
    const a = (2 * Math.PI * i) / 72
    const tp = toSvg(apply2(M, [Math.cos(a), Math.sin(a)]))
    pts.push(`${tp.x.toFixed(1)},${tp.y.toFixed(1)}`)
  }
  const p1 = toSvg(apply2(M, v1))
  const p2 = toSvg(apply2(M, v2))
  return { poly: pts.join(' '), p1, p2, cx, cy, sc }
})

// ==================== TAB 2: Low-Rank Approximation & Stable Rank ====================
type ImgKey = 'cross' | 'wave' | 'identity'
const imgKey = ref<ImgKey>('cross')
const rankK = ref(2)

// Build 10x10 structured matrix for clean, fast SVD via Jacobi on A^T A
function buildMatrix10(kind: ImgKey): number[][] {
  const n = 10
  const M: number[][] = Array.from({ length: n }, () => new Array(n).fill(0))
  if (kind === 'cross') {
    // Low-rank block letter "H" + subtle background wave
    for (let i = 0; i < n; i++) {
      for (let j = 0; j < n; j++) {
        let v = 0.08 * Math.sin((i + j) * 0.6)
        if (j === 1 || j === 2 || j === 7 || j === 8) v += 0.92
        if (i === 4 || i === 5) v += 0.85
        M[i][j] = Math.min(1, Math.max(0, v))
      }
    }
  } else if (kind === 'wave') {
    for (let i = 0; i < n; i++) {
      for (let j = 0; j < n; j++) {
        const x = (i - 4.5) / 3.5
        const y = (j - 4.5) / 3.5
        M[i][j] = 0.55 * Math.exp(-(x * x + y * y)) + 0.35 * Math.cos(x * 1.4) * Math.cos(y * 1.1) + 0.25
      }
    }
  } else {
    // Nearly orthonormal / full-rank diagonal + small noise -> high stable rank!
    for (let i = 0; i < n; i++) {
      for (let j = 0; j < n; j++) {
        M[i][j] = i === j ? 1.0 : 0.05 * ((i + j) % 2)
      }
    }
  }
  return M
}

// Symmetric Jacobi eigen-decomposition for n x n matrix
function jacobiSym(S_in: number[][]) {
  const n = S_in.length
  const A = S_in.map(r => [...r])
  const V = Array.from({ length: n }, (_, i) => Array.from({ length: n }, (_, j) => (i === j ? 1 : 0)))
  for (let sweep = 0; sweep < 40; sweep++) {
    let maxOff = 0
    for (let p = 0; p < n; p++) {
      for (let q = p + 1; q < n; q++) {
        const apq = A[p][q]
        if (Math.abs(apq) > maxOff) maxOff = Math.abs(apq)
        if (Math.abs(apq) < 1e-12) continue
        const tau = (A[q][q] - A[p][p]) / (2 * apq)
        const t = tau >= 0 ? 1 / (tau + Math.hypot(1, tau)) : -1 / (-tau + Math.hypot(1, tau))
        const c = 1 / Math.hypot(1, t)
        const s = t * c
        for (let k = 0; k < n; k++) {
          if (k !== p && k !== q) {
            const akp = A[k][p], akq = A[k][q]
            A[k][p] = A[p][k] = c * akp - s * akq
            A[k][q] = A[q][k] = s * akp + c * akq
          }
        }
        const app = A[p][p], aqq = A[q][q]
        A[p][p] = app - t * apq
        A[q][q] = aqq + t * apq
        A[p][q] = A[q][p] = 0
        for (let k = 0; k < n; k++) {
          const vkp = V[k][p], vkq = V[k][q]
          V[k][p] = c * vkp - s * vkq
          V[k][q] = s * vkp + c * vkq
        }
      }
    }
    if (maxOff < 1e-11) break
  }
  const pairs = Array.from({ length: n }, (_, i) => ({
    val: Math.max(0, A[i][i]),
    vec: V.map(row => row[i])
  })).sort((x, y) => y.val - x.val)
  return pairs
}

const lowRankData = computed(() => {
  const A = buildMatrix10(imgKey.value)
  const n = A.length
  // G = A^T A
  const G: number[][] = Array.from({ length: n }, () => new Array(n).fill(0))
  for (let i = 0; i < n; i++) {
    for (let j = 0; j < n; j++) {
      let s = 0
      for (let r = 0; r < n; r++) s += A[r][i] * A[r][j]
      G[i][j] = s
    }
  }
  const eigPairs = jacobiSym(G)
  const sigmas = eigPairs.map(p => Math.sqrt(p.val))
  const Vcols = eigPairs.map(p => p.vec)
  const Ucols = sigmas.map((s, idx) => {
    const v = Vcols[idx]
    if (s < 1e-9) return new Array(n).fill(0)
    return A.map(row => {
      let dot = 0
      for (let j = 0; j < n; j++) dot += row[j] * v[j]
      return dot / s
    })
  })

  // Rank-k reconstruction A_k
  const k = rankK.value
  const Ak: number[][] = Array.from({ length: n }, () => new Array(n).fill(0))
  for (let t = 0; t < k; t++) {
    const s = sigmas[t]
    const u = Ucols[t], v = Vcols[t]
    for (let i = 0; i < n; i++) {
      for (let j = 0; j < n; j++) Ak[i][j] += s * u[i] * v[j]
    }
  }

  const totalSq = sigmas.reduce((acc, s) => acc + s * s, 0)
  const keptSq = sigmas.slice(0, k).reduce((acc, s) => acc + s * s, 0)
  const err2 = k < n ? sigmas[k] : 0
  const errF = Math.sqrt(Math.max(0, totalSq - keptSq))
  const energyRatio = totalSq > 1e-12 ? keptSq / totalSq : 1
  const trueRank = sigmas.filter(s => s > 1e-4).length
  const stableRank = sigmas[0] > 1e-12 ? totalSq / (sigmas[0] * sigmas[0]) : 0

  return { A, Ak, sigmas, err2, errF, energyRatio, trueRank, stableRank }
})

function cellOpacity(val: number) {
  return Math.max(0.04, Math.min(0.96, val))
}
</script>

<template>
  <Widget title="SVD 几何变换、奇异值 vs 特征值（H5 Q1）与低秩截断实验室（H4 Q9）">
    <div class="ctrl">
      <div class="seg">
        <button type="button" :class="{ on: tab === 'geom' }" @click="tab = 'geom'">① 2×2 SVD 几何 & H5 Q1 反例</button>
        <button type="button" :class="{ on: tab === 'lowrank' }" @click="tab = 'lowrank'">② 截断 SVD 压缩 & Stable Rank (H4 Q9)</button>
      </div>
    </div>

    <!-- ==================== TAB 1 ==================== -->
    <template v-if="tab === 'geom'">
      <p class="widget-note">{{ matPresets[matKey].note }}</p>
      <div class="ctrl">
        <div class="seg">
          <button type="button" :class="{ on: matKey === 'spd' }" @click="matKey = 'spd'">对称正定</button>
          <button type="button" :class="{ on: matKey === 'sym_neg' }" @click="matKey = 'sym_neg'">对称含负特征值</button>
          <button type="button" :class="{ on: matKey === 'shear' }" @click="matKey = 'shear'">剪切阵 (H5 Q1反例)</button>
          <button type="button" :class="{ on: matKey === 'rank1' }" @click="matKey = 'rank1'">秩 1 矩阵</button>
        </div>
      </div>

      <div class="ctrl">
        <label style="flex:1; min-width:220px;">
          分解阶段 s = <b>{{ stage.toFixed(2) }}</b>
          <input type="range" min="0" max="3" step="0.05" v-model.number="stage" style="flex:1;" />
        </label>
        <button class="btn" type="button" @click="stage = 0">0 原单位圆</button>
        <button class="btn" type="button" @click="stage = 1">1 Vᵀ 旋转</button>
        <button class="btn" type="button" @click="stage = 2">2 Σ 伸缩</button>
        <button class="btn primary" type="button" @click="stage = 3">3 U 旋转 (Ax)</button>
      </div>

      <div class="stats">
        <div class="stat"><b style="color:var(--accent);">{{ geomStats.s1.toFixed(3) }}, {{ geomStats.s2.toFixed(3) }}</b><span>奇异值 σ₁, σ₂</span></div>
        <div class="stat"><b style="color:var(--exam);">{{ matPresets[matKey].eigText }}</b><span>特征值（对比 |λᵢ|）</span></div>
        <div class="stat"><b>{{ Number.isFinite(geomStats.cond) ? geomStats.cond.toFixed(2) : '∞' }}</b><span>条件数 κ₂ = σ₁/σ₂</span></div>
        <div class="stat"><b class="ok-c">{{ geomStats.srank.toFixed(2) }}</b><span>Stable Rank ‖A‖²_F/‖A‖²₂</span></div>
      </div>

      <div class="two-col" style="display:grid; grid-template-columns: 1.05fr 1fr; gap: 14px; align-items: center; margin-top: 8px;">
        <svg viewBox="0 0 290 230" style="width:100%; max-height:230px; background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px;">
          <!-- Axes -->
          <line x1="16" y1="115" x2="274" y2="115" style="stroke: var(--line); stroke-width:1.2;" />
          <line x1="145" y1="12" x2="145" y2="218" style="stroke: var(--line); stroke-width:1.2;" />
          <!-- Reference unit circle -->
          <circle :cx="geomSvg.cx" :cy="geomSvg.cy" :r="geomSvg.sc" fill="none" style="stroke: var(--ink-3); stroke-width:1.2; stroke-dasharray:4,3; opacity:0.5;" />
          <!-- Transformed ellipse -->
          <polygon
            :points="geomSvg.poly"
            style="fill: var(--prin); fill-opacity: 0.14; stroke: var(--prin); stroke-width: 2.4;"
          />
          <!-- Singular vectors -->
          <line :x1="geomSvg.cx" :y1="geomSvg.cy" :x2="geomSvg.p1.x" :y2="geomSvg.p1.y" style="stroke: var(--accent); stroke-width:3;" />
          <circle :cx="geomSvg.p1.x" :cy="geomSvg.p1.y" r="4.2" style="fill: var(--accent);" />
          <line :x1="geomSvg.cx" :y1="geomSvg.cy" :x2="geomSvg.p2.x" :y2="geomSvg.p2.y" style="stroke: var(--ex); stroke-width:3;" />
          <circle :cx="geomSvg.p2.x" :cy="geomSvg.p2.y" r="4.2" style="fill: var(--ex);" />
          <text :x="geomSvg.p1.x + 6" :y="geomSvg.p1.y - 4" font-size="11" font-weight="700" style="fill: var(--accent);">
            {{ stage < 0.5 ? 'v₁' : stage < 1.5 ? 'e₁' : 'σ₁u₁' }}
          </text>
          <text :x="geomSvg.p2.x + 6" :y="geomSvg.p2.y - 4" font-size="11" font-weight="700" style="fill: var(--ex);">
            {{ stage < 0.5 ? 'v₂' : stage < 1.5 ? 'e₂' : 'σ₂u₂' }}
          </text>
        </svg>

        <div class="out prose" style="font-size:13.5px;">
          <span class="lbl">当前矩阵 A 与 SVD 结论</span>
          <div style="font-family:var(--vp-font-family-mono); margin:6px 0;">
            A = [ [{{ matPresets[matKey].A[0][0] }}, {{ matPresets[matKey].A[0][1] }}], [{{ matPresets[matKey].A[1][0] }}, {{ matPresets[matKey].A[1][1] }}] ]
          </div>
          <p style="margin:6px 0 0;">
            <strong style="color:var(--accent);">橙色主轴</strong>代表最大拉伸方向（倍率 σ₁ = {{ geomStats.s1.toFixed(3) }}），
            <strong style="color:var(--ex);">绿色次轴</strong>代表最小拉伸方向（倍率 σ₂ = {{ geomStats.s2.toFixed(3) }}）。
            不论矩阵是否对称，两根主轴在变换前（v₁ ⊥ v₂）与变换后（u₁ ⊥ u₂）始终保持严格正交！
          </p>
        </div>
      </div>
    </template>

    <!-- ==================== TAB 2 ==================== -->
    <template v-else>
      <p class="widget-note">
        拖动保留秩 k 实时观察 Eckart–Young–Mirsky 定理：截断误差 ‖A−Aₖ‖₂ 严格等于 σₖ₊₁，Frobenius 误差平方等于舍弃奇异值的平方和；比较「低秩结构图」与「近正交对角阵」的 Stable Rank！
      </p>
      <div class="ctrl">
        <div class="seg">
          <button type="button" :class="{ on: imgKey === 'cross' }" @click="imgKey = 'cross'; rankK = 2">字母 H（强低秩）</button>
          <button type="button" :class="{ on: imgKey === 'wave' }" @click="imgKey = 'wave'; rankK = 2">平滑波纹（衰减快）</button>
          <button type="button" :class="{ on: imgKey === 'identity' }" @click="imgKey = 'identity'; rankK = 4">近单位阵（高 Stable Rank）</button>
        </div>
        <label>
          保留秩 k = <b>{{ rankK }}</b> / 10
          <input type="range" min="1" max="10" step="1" v-model.number="rankK" />
        </label>
      </div>

      <div class="stats">
        <div class="stat"><b class="ok-c">{{ (lowRankData.energyRatio * 100).toFixed(1) }}%</b><span>保留能量 Σᵢ≤ₖ σᵢ² / ‖A‖²_F</span></div>
        <div class="stat"><b style="color:var(--accent);">{{ lowRankData.err2.toFixed(3) }}</b><span>2-范数误差 ‖A−Aₖ‖₂ = σₖ₊₁</span></div>
        <div class="stat"><b>{{ lowRankData.errF.toFixed(3) }}</b><span>F-范数误差 ‖A−Aₖ‖_F</span></div>
        <div class="stat"><b style="color:var(--prin);">{{ lowRankData.stableRank.toFixed(2) }} ≤ {{ lowRankData.trueRank }}</b><span>Stable Rank ≤ rank(A)</span></div>
      </div>

      <div class="two-col" style="display:grid; grid-template-columns: 1fr 1fr 1.1fr; gap: 10px; align-items: start; margin-top: 8px;">
        <!-- Original Matrix Heatmap -->
        <div style="background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px; padding:8px;">
          <div style="font-size:12px; color:var(--ink-3); margin-bottom:4px; text-align:center;">原矩阵 A (10×10)</div>
          <svg viewBox="0 0 160 160" style="width:100%;">
            <g v-for="(row, i) in lowRankData.A" :key="'ar'+i">
              <rect
                v-for="(v, j) in row"
                :key="'ac'+i+'-'+j"
                :x="j * 16"
                :y="i * 16"
                width="15"
                height="15"
                rx="2"
                :style="{ fill: 'var(--prin)', fillOpacity: cellOpacity(v) }"
              />
            </g>
          </svg>
        </div>

        <!-- Truncated A_k Heatmap -->
        <div style="background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px; padding:8px;">
          <div style="font-size:12px; color:var(--ink-3); margin-bottom:4px; text-align:center;">最优秩-{{ rankK }} 近似 Aₖ</div>
          <svg viewBox="0 0 160 160" style="width:100%;">
            <g v-for="(row, i) in lowRankData.Ak" :key="'kr'+i">
              <rect
                v-for="(v, j) in row"
                :key="'kc'+i+'-'+j"
                :x="j * 16"
                :y="i * 16"
                width="15"
                height="15"
                rx="2"
                :style="{ fill: 'var(--accent)', fillOpacity: cellOpacity(v) }"
              />
            </g>
          </svg>
        </div>

        <!-- Singular Value Spectrum -->
        <div style="background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px; padding:8px;">
          <div style="font-size:12px; color:var(--ink-3); margin-bottom:4px; text-align:center;">奇异值谱 σ₁…σ₁₀（橙=保留，灰=截断）</div>
          <svg viewBox="0 0 190 160" style="width:100%;">
            <line x1="16" y1="138" x2="182" y2="138" style="stroke: var(--line); stroke-width:1.2;" />
            <g v-for="(s, idx) in lowRankData.sigmas" :key="'sg'+idx">
              <rect
                :x="20 + idx * 16"
                :y="138 - (s / Math.max(1e-6, lowRankData.sigmas[0])) * 116"
                width="11"
                :height="(s / Math.max(1e-6, lowRankData.sigmas[0])) * 116"
                rx="2"
                :style="{ fill: idx < rankK ? 'var(--accent)' : 'var(--line)' }"
              />
              <text :x="25.5 + idx * 16" y="152" text-anchor="middle" font-size="9" style="fill: var(--ink-3);">{{ idx + 1 }}</text>
            </g>
          </svg>
        </div>
      </div>
    </template>
  </Widget>
</template>
