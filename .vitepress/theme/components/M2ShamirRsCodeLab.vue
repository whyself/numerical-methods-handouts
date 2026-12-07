<script setup lang="ts">
import { ref, computed } from 'vue'

// All finite-field arithmetic in F_17 (prime q = 17)
const Q = 17
function mod(a: number): number {
  return ((a % Q) + Q) % Q
}
function modInv(a: number): number {
  const x = mod(a)
  for (let i = 1; i < Q; i++) {
    if ((x * i) % Q === 1) return i
  }
  return 1
}
function evalPoly(coeffs: number[], x: number): number {
  let s = 0
  let p = 1
  for (const c of coeffs) {
    s = mod(s + c * p)
    p = mod(p * x)
  }
  return s
}

// Lagrange interpolation at target x0 over F_17
function lagrangeAt(pts: { x: number; y: number }[], x0: number): number {
  let res = 0
  for (let i = 0; i < pts.length; i++) {
    let num = 1
    let den = 1
    for (let j = 0; j < pts.length; j++) {
      if (i === j) continue
      num = mod(num * (x0 - pts[j].x))
      den = mod(den * (pts[i].x - pts[j].x))
    }
    res = mod(res + pts[i].y * num * modInv(den))
  }
  return res
}

// Fit degree-1 line through 2 distinct points over F_17 -> [a0, a1]
function fitLine(p1: { x: number; y: number }, p2: { x: number; y: number }): [number, number] {
  const a1 = mod((p2.y - p1.y) * modInv(p2.x - p1.x))
  const a0 = mod(p1.y - a1 * p1.x)
  return [a0, a1]
}

// ================= TAB SWITCH =================
const tab = ref<'shamir' | 'rs'>('shamir')

// ================= MODE A: SHAMIR (t=3, N=5) over F_17 =================
const secret = ref(9)
const coeffA1 = ref(4)
const coeffA2 = ref(3)
const selectedShares = ref<boolean[]>([true, true, false, false, false])

const shamirShares = computed(() => {
  const c = [secret.value, coeffA1.value, coeffA2.value]
  return [1, 2, 3, 4, 5].map(x => ({ x, y: evalPoly(c, x) }))
})

const activeShares = computed(() => shamirShares.value.filter((_, i) => selectedShares.value[i]))

const shamirStatus = computed(() => {
  const k = activeShares.value.length
  if (k >= 3) {
    const first3 = activeShares.value.slice(0, 3)
    const recovered = lagrangeAt(first3, 0)
    return {
      unlocked: true,
      recovered,
      msg: `已凑齐 ${k} ≥ 3 份份额！用任意 3 个点在 𝔽₁₇ 上做拉格朗日插值，唯一恢复出秘密 p(0) = ${recovered}！`,
    }
  }
  if (k === 2) {
    return {
      unlocked: false,
      recovered: null,
      msg: `目前仅有 2 < 3 份份额：任取 𝔽₁₇ 中的 17 个候选秘密 s' ∈ {0,…,16}，都能与这 2 个点唯一确定一条不同的二次多项式（右图展示其中 5 条）——敌手获得零比特信息！`,
    }
  }
  return {
    unlocked: false,
    recovered: null,
    msg: `目前仅有 ${k} < 3 份份额，自由度严重不足，秘密 s = p(0) 在 𝔽₁₇ 上完全均匀隐藏。`,
  }
})

// Candidate ghost polynomials passing through the 2 selected shares and (0, s')
const candidateCurves = computed(() => {
  if (activeShares.value.length !== 2) return []
  const sChoices = [1, 5, 9, 13, 16]
  return sChoices.map(sCand => {
    const pts = [{ x: 0, y: sCand }, activeShares.value[0], activeShares.value[1]]
    const vals = [0, 1, 2, 3, 4, 5].map(x => ({ x, y: lagrangeAt(pts, x) }))
    return { sCand, vals }
  })
})

function toggleShare(i: number) {
  selectedShares.value[i] = !selectedShares.value[i]
}

function randomizeShamir() {
  secret.value = (secret.value * 7 + 3) % Q
  coeffA1.value = ((coeffA1.value * 5 + 2) % (Q - 1)) + 1
  coeffA2.value = ((coeffA2.value * 11 + 4) % (Q - 1)) + 1
}

// ================= MODE B: REED-SOLOMON (d=1 line over F_17) =================
// Message p(x) = m0 + m1 * x (degree d = 1)
const rsMode = ref<'correct' | 'detect'>('correct') // correct: n=4 (n >= d+2k+1), detect: n=3 (n >= d+k+1, A2 Bonus)
const m0 = ref(2)
const m1 = ref(3)
const corruptDelta = ref<number[]>([0, 0, 7, 0]) // default 1 error at x=3

const rsPoints = computed(() => {
  const n = rsMode.value === 'correct' ? 4 : 3
  return Array.from({ length: n }, (_, i) => {
    const x = i + 1
    const truth = evalPoly([m0.value, m1.value], x)
    const recv = mod(truth + corruptDelta.value[i])
    return { x, truth, recv, corrupted: corruptDelta.value[i] !== 0 }
  })
})

const errCount = computed(() => rsPoints.value.filter(p => p.corrupted).length)

// Enumerate all pairs of received points -> candidate lines and how many received points they agree with
const rsAnalysis = computed(() => {
  const pts = rsPoints.value
  const n = pts.length
  const map = new Map<string, { a0: number; a1: number; agrees: number[] }>()
  for (let i = 0; i < n; i++) {
    for (let j = i + 1; j < n; j++) {
      const [a0, a1] = fitLine({ x: pts[i].x, y: pts[i].recv }, { x: pts[j].x, y: pts[j].recv })
      const key = `${a0},${a1}`
      if (!map.has(key)) {
        const agrees = pts.filter(p => evalPoly([a0, a1], p.x) === p.recv).map(p => p.x)
        map.set(key, { a0, a1, agrees })
      }
    }
  }
  const candidates = Array.from(map.values()).sort((u, v) => v.agrees.length - u.agrees.length)
  const best = candidates[0]
  const topLines = candidates.filter(c => c.agrees.length === best.agrees.length)

  if (rsMode.value === 'detect') {
    if (best.agrees.length === 3) {
      return {
        status: 'ok' as const,
        headline: `无错（3 点共线）：唯一拟合直线 p(x) = ${best.a0} + ${best.a1}x (mod 17)`,
        detail: '所有 3 个接收点落在同一条直线上，Bob 判定未发生错误并直接解码。',
        candidates,
      }
    }
    return {
      status: 'warn' as const,
      headline: `检测到篡改！（A2 Bonus 检错模式：3 点不共线，但无法唯一纠错）`,
      detail: `n = d + k + 1 = 3 个点足以保证 1 处篡改必破坏共线性（100% 检错）；但任意两点都各定一条直线（共 ${topLines.length} 条竞争直线各过 2 点），无法分辨谁被改坏！`,
      candidates,
    }
  }

  // n = 4 correction mode (d=1, k=1 -> d + 2k + 1 = 4)
  if (best.agrees.length === 4) {
    return {
      status: 'ok' as const,
      headline: `无错（4 点全共线）：唯一解 p(x) = ${best.a0} + ${best.a1}x (mod 17)`,
      detail: '全部 4 个点精确落在同一直线上。',
      candidates,
    }
  }
  if (best.agrees.length === 3 && topLines.length === 1) {
    const badX = pts.find(p => !best.agrees.includes(p.x))?.x
    return {
      status: 'ok' as const,
      headline: `纠错成功！唯一过 3 点直线：p(x) = ${best.a0} + ${best.a1}x (mod 17)，揪出错误位置 x = ${badX}`,
      detail: '满足 n = 4 ≥ d + 2k + 1：正确直线过至少 3 点，任何其他直线至多与正确直线交于 1 点，不可能凑出 3 个接收点！',
      candidates,
    }
  }
  return {
    status: 'bad' as const,
    headline: `解码失败（歧义）！被篡改 ${errCount.value} 个点，已超出 k = 1 纠错极限`,
    detail: `当前有 ${topLines.length} 条不同直线并列最多只过 ${best.agrees.length} 个点，违反 n ≥ d + 2k + 1，无法唯一恢复原消息！`,
    candidates,
  }
})

function bumpCorrupt(idx: number) {
  corruptDelta.value[idx] = (corruptDelta.value[idx] + 5) % Q
}
function clearCorrupt() {
  corruptDelta.value = [0, 0, 0, 0]
}
function preset1Err() {
  corruptDelta.value = [0, 0, 7, 0]
}
function preset2Err() {
  corruptDelta.value = [0, 6, 7, 0]
}

// SVG mapping for F_17 grid (x in [0..5], y in [0..16])
const GW = 360
const GH = 220
function gx(x: number, maxX = 5): number {
  return 34 + (x / maxX) * (GW - 52)
}
function gy(y: number): number {
  return 16 + ((16 - y) / 16) * (GH - 42)
}
</script>

<template>
  <Widget title="有限域 𝔽₁₇ 多项式编码实验室：Shamir 秘密分享 & Reed–Solomon 纠错 / 检错">
    <div class="ctrl">
      <div class="seg">
        <button type="button" :class="{ on: tab === 'shamir' }" @click="tab = 'shamir'">Shamir (3, 5) 秘密分享（m &lt; n）</button>
        <button type="button" :class="{ on: tab === 'rs' }" @click="tab = 'rs'">Reed–Solomon 纠错 / 检错（m &gt; n）</button>
      </div>
    </div>

    <!-- ==================== TAB 1: SHAMIR ==================== -->
    <div v-if="tab === 'shamir'">
      <p class="widget-note">{{ shamirStatus.msg }}</p>

      <div class="ctrl">
        <label>
          真实秘密 s = p(0) = <b>{{ secret }}</b>
          <input type="range" min="0" max="16" step="1" v-model.number="secret" />
        </label>
        <button class="btn" type="button" @click="randomizeShamir">随机更换多项式</button>
        <button class="btn" type="button" @click="selectedShares = [true, true, false, false, false]">只拿 2 份（保密演示）</button>
        <button class="btn primary" type="button" @click="selectedShares = [true, false, true, false, true]">凑齐 3 份（解密还原）</button>
      </div>

      <div class="ctrl" style="gap: 8px;">
        <span style="font-size:13px; color:var(--ink-2);">点击勾选你持有的份额：</span>
        <button
          v-for="(sh, idx) in shamirShares"
          :key="sh.x"
          type="button"
          class="btn"
          :class="{ primary: selectedShares[idx] }"
          @click="toggleShare(idx)"
        >
          份额 #{{ sh.x }}：({{ sh.x }}, {{ sh.y }})
        </button>
      </div>

      <div class="stats">
        <div class="stat"><b>{{ activeShares.length }} / 3</b><span>已收集份额 / 门限</span></div>
        <div class="stat">
          <b :class="shamirStatus.unlocked ? 'ok-c' : 'bad-c'">{{ shamirStatus.unlocked ? shamirStatus.recovered : '未知 (0~16等可能)' }}</b>
          <span>恢复出的秘密 p(0)</span>
        </div>
        <div class="stat"><b>{{ secret }} + {{ coeffA1 }}x + {{ coeffA2 }}x²</b><span>真实多项式 (mod 17)</span></div>
      </div>

      <div style="background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px; padding:10px; margin-top:8px;">
        <div style="font-size:12.5px; color:var(--ink-3); margin-bottom:4px;">
          𝔽₁₇ 离散取值图：x = 0 纵轴藏着秘密 s（2 份份额时，不同候选秘密 s' 各对应一条相容二次曲线）
        </div>
        <svg :viewBox="`0 0 ${GW} ${GH}`" style="width:100%; max-height:225px; display:block;">
          <!-- x=0 secret line -->
          <line :x1="gx(0, 5)" y1="12" :x2="gx(0, 5)" :y2="GH - 26" style="stroke: var(--hw); stroke-width:2; stroke-dasharray: 4 3;" />
          <line x1="34" :y1="GH - 26" :x2="GW - 18" :y2="GH - 26" style="stroke: var(--line); stroke-width:1.2;" />

          <!-- Candidate ghost curves when exactly 2 shares chosen -->
          <g v-for="(cand, ci) in candidateCurves" :key="'cc'+ci">
            <polyline
              :points="cand.vals.map(pt => `${gx(pt.x, 5)},${gy(pt.y)}`).join(' ')"
              fill="none"
              style="stroke: var(--prin); stroke-width:1.4; stroke-dasharray: 4 3; opacity: 0.55;"
            />
            <circle :cx="gx(0, 5)" :cy="gy(cand.sCand)" r="3.2" style="fill: var(--prin); opacity: 0.75;" />
          </g>

          <!-- True polynomial polyline if unlocked -->
          <polyline
            v-if="shamirStatus.unlocked"
            :points="[{ x: 0, y: secret }, ...shamirShares].map(pt => `${gx(pt.x, 5)},${gy(pt.y)}`).join(' ')"
            fill="none"
            style="stroke: var(--ex); stroke-width:2.5;"
          />
          <circle v-if="shamirStatus.unlocked" :cx="gx(0, 5)" :cy="gy(secret)" r="5.5" style="fill: var(--ex); stroke: var(--vp-c-bg); stroke-width:1.5;" />

          <!-- 5 share points -->
          <g v-for="(sh, idx) in shamirShares" :key="'pt'+sh.x">
            <circle
              :cx="gx(sh.x, 5)"
              :cy="gy(sh.y)"
              :r="selectedShares[idx] ? 5.5 : 3.5"
              :style="{
                fill: selectedShares[idx] ? 'var(--accent)' : 'var(--line)',
                stroke: selectedShares[idx] ? 'var(--ink)' : 'none',
                strokeWidth: 1.5
              }"
            />
          </g>

          <text v-for="x in [0, 1, 2, 3, 4, 5]" :key="'tx'+x" :x="gx(x, 5)" :y="GH - 8" text-anchor="middle" font-size="10.5" style="fill:var(--ink-3);">
            {{ x === 0 ? 'x=0(秘密)' : `x=${x}` }}
          </text>
          <text x="28" :y="gy(16) + 4" text-anchor="end" font-size="10" style="fill:var(--ink-3);">16</text>
          <text x="28" :y="gy(8) + 4" text-anchor="end" font-size="10" style="fill:var(--ink-3);">8</text>
          <text x="28" :y="gy(0) + 4" text-anchor="end" font-size="10" style="fill:var(--ink-3);">0</text>
        </svg>
      </div>
    </div>

    <!-- ==================== TAB 2: REED-SOLOMON ==================== -->
    <div v-else>
      <div class="ctrl">
        <div class="seg">
          <button type="button" :class="{ on: rsMode === 'correct' }" @click="rsMode = 'correct'">纠错模式 n=4（d=1, k=1 · A4 Q2）</button>
          <button type="button" :class="{ on: rsMode === 'detect' }" @click="rsMode = 'detect'">检错模式 n=3（d=1, k=1 · A2 Bonus）</button>
        </div>
        <button class="btn" type="button" @click="clearCorrupt">无错 (e=0)</button>
        <button class="btn primary" type="button" @click="preset1Err">篡改 1 点 (e=1)</button>
        <button v-if="rsMode === 'correct'" class="btn" type="button" @click="preset2Err">篡改 2 点 (e=2 歧义)</button>
      </div>

      <p class="widget-note">
        发送端用一次多项式 <b>p(x) = {{ m0 }} + {{ m1 }}x (mod 17)</b>（2 个信息符号，d=1）在 x = 1..{{ rsPoints.length }} 处采样发送。点击下方任意接收包可模拟敌方篡改：
      </p>

      <div class="ctrl" style="gap: 8px;">
        <button
          v-for="(pt, idx) in rsPoints"
          :key="'rsb'+pt.x"
          type="button"
          class="btn"
          :style="pt.corrupted ? { borderColor: 'var(--warn)', color: 'var(--warn)' } : {}"
          @click="bumpCorrupt(idx)"
        >
          x={{ pt.x }}：收到 {{ pt.recv }} {{ pt.corrupted ? `(原 ${pt.truth} ✗)` : '(正确 ✓)' }}
        </button>
      </div>

      <div class="out prose" :style="{ borderLeft: '4px solid ' + (rsAnalysis.status === 'ok' ? 'var(--ex)' : rsAnalysis.status === 'warn' ? 'var(--hw)' : 'var(--warn)'), marginTop: '8px' }">
        <b :class="rsAnalysis.status === 'ok' ? 'ok-c' : 'bad-c'">{{ rsAnalysis.headline }}</b>
        <div style="font-size:13px; color:var(--ink-2); margin-top:4px;">{{ rsAnalysis.detail }}</div>
      </div>

      <div style="background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px; padding:10px; margin-top:10px;">
        <div style="font-size:12.5px; color:var(--ink-3); margin-bottom:4px;">
          直线拟合几何示意（𝔽₁₇ 坐标）：绿点 = 正确接收，红点 = 被篡改，绿虚线 = 真实消息直线
        </div>
        <svg :viewBox="`0 0 ${GW} ${GH}`" style="width:100%; max-height:215px; display:block;">
          <line x1="34" :y1="GH - 26" :x2="GW - 18" :y2="GH - 26" style="stroke: var(--line); stroke-width:1.2;" />
          <!-- True message line -->
          <polyline
            :points="rsPoints.map(pt => `${gx(pt.x, 4.5)},${gy(pt.truth)}`).join(' ')"
            fill="none"
            style="stroke: var(--ex); stroke-width:2.4; stroke-dasharray: 5 3;"
          />
          <!-- Corrupted vertical deviation bars -->
          <line
            v-for="pt in rsPoints.filter(p => p.corrupted)"
            :key="'errbar'+pt.x"
            :x1="gx(pt.x, 4.5)"
            :y1="gy(pt.truth)"
            :x2="gx(pt.x, 4.5)"
            :y2="gy(pt.recv)"
            style="stroke: var(--warn); stroke-width:2; stroke-dasharray: 3 2;"
          />
          <!-- True points ghost -->
          <circle
            v-for="pt in rsPoints.filter(p => p.corrupted)"
            :key="'tr'+pt.x"
            :cx="gx(pt.x, 4.5)"
            :cy="gy(pt.truth)"
            r="4.2"
            fill="none"
            style="stroke: var(--ex); stroke-width:2;"
          />
          <!-- Received points -->
          <g v-for="pt in rsPoints" :key="'rp'+pt.x">
            <circle
              :cx="gx(pt.x, 4.5)"
              :cy="gy(pt.recv)"
              r="5.5"
              :style="{ fill: pt.corrupted ? 'var(--warn)' : 'var(--ex)', stroke: 'var(--vp-c-bg)', strokeWidth: 1.5 }"
            />
            <text :x="gx(pt.x, 4.5)" :y="gy(pt.recv) - 9" text-anchor="middle" font-size="10.5" :style="{ fill: pt.corrupted ? 'var(--warn)' : 'var(--ex)', fontWeight: 700 }">
              {{ pt.recv }}
            </text>
          </g>

          <text v-for="pt in rsPoints" :key="'rl'+pt.x" :x="gx(pt.x, 4.5)" :y="GH - 8" text-anchor="middle" font-size="10.5" style="fill:var(--ink-3);">
            α{{ pt.x }}={{ pt.x }}
          </text>
          <text x="28" :y="gy(16) + 4" text-anchor="end" font-size="10" style="fill:var(--ink-3);">16</text>
          <text x="28" :y="gy(8) + 4" text-anchor="end" font-size="10" style="fill:var(--ink-3);">8</text>
          <text x="28" :y="gy(0) + 4" text-anchor="end" font-size="10" style="fill:var(--ink-3);">0</text>
        </svg>
      </div>
    </div>
  </Widget>
</template>
