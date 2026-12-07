<script setup lang="ts">
import { ref, computed } from 'vue'

type FftTab = 'roots' | 'mod5'
const tab = ref<FftTab>('roots')

// --- Tab 1: Complex N-th Roots of Unity & Butterfly Halving ---
const N = ref<4 | 8 | 16>(8)
const selectedK = ref(1)

function setN(v: 4 | 8 | 16) {
  N.value = v
  selectedK.value = Math.min(selectedK.value, v / 2 - 1)
}

const roots = computed(() => {
  const n = N.value
  const arr = []
  for (let k = 0; k < n; k++) {
    const angle = (2 * Math.PI * k) / n
    arr.push({
      k,
      re: Math.cos(angle),
      im: Math.sin(angle),
      angleDeg: Math.round((360 * k) / n),
    })
  }
  return arr
})

const halfN = computed(() => N.value / 2)
const pairIdx = computed(() => selectedK.value % halfN.value)
const oppIdx = computed(() => pairIdx.value + halfN.value)
const sqIdx = computed(() => (2 * pairIdx.value) % N.value)

function rx(re: number, cx: number, r: number) { return cx + re * r }
function ry(im: number, cy: number, r: number) { return cy - im * r }

// --- Tab 2: Mod 5 FFT / IFFT & Polynomial Multiplication (Homework #3 Q3) ---
type Mod5Mode = 'eval' | 'ifft' | 'mul'
const mod5Mode = ref<Mod5Mode>('eval')

// Editable coefficients mod 5: default p(x) = 0 + 3x + 2x^2 + 0x^3, q(x) = 3 + 4x + 0x^2 + 0x^3 (= 3 - x mod 5)
const pCoeffs = ref<[number, number, number, number]>([0, 3, 2, 0])
const qCoeffs = ref<[number, number, number, number]>([3, 4, 0, 0])
const yVals = ref<[number, number, number, number]>([0, 0, 1, 4])

function mod5(v: number) {
  return ((v % 5) + 5) % 5
}

// 4-point NTT mod 5 with omega (3 for forward, 2 for inverse)
function fft4Mod5(a: [number, number, number, number], omega: number) {
  // Even: [a0, a2], Odd: [a1, a3], omega^2 mod 5 = 4 (which is -1 mod 5!)
  const w2 = mod5(omega * omega) // 4
  const E0 = mod5(a[0] + a[2])
  const E1 = mod5(a[0] + w2 * a[2])
  const O0 = mod5(a[1] + a[3])
  const O1 = mod5(a[1] + w2 * a[3])

  const w0 = 1
  const w1 = mod5(omega)
  const out0 = mod5(E0 + w0 * O0)
  const out2 = mod5(E0 - w0 * O0)
  const out1 = mod5(E1 + w1 * O1)
  const out3 = mod5(E1 - w1 * O1)
  return {
    evenIn: [a[0], a[2]],
    oddIn: [a[1], a[3]],
    E: [E0, E1],
    O: [O0, O1],
    out: [out0, out1, out2, out3] as [number, number, number, number],
  }
}

const pTrace = computed(() => fft4Mod5(pCoeffs.value, 3))
const qTrace = computed(() => fft4Mod5(qCoeffs.value, 3))

const ifftTrace = computed(() => {
  const raw = fft4Mod5(yVals.value, 2) // omega^{-1} = 2 mod 5
  // Multiply by 4^{-1} = 4 mod 5
  const norm = raw.out.map((v) => mod5(v * 4)) as [number, number, number, number]
  return { ...raw, norm }
})

const mulTrace = computed(() => {
  const pHat = pTrace.value.out
  const qHat = qTrace.value.out
  const rHat = pHat.map((v, i) => mod5(v * qHat[i])) as [number, number, number, number]
  const inv = fft4Mod5(rHat, 2)
  const rCoeffs = inv.out.map((v) => mod5(v * 4)) as [number, number, number, number]
  return { pHat, qHat, rHat, rCoeffs }
})

function fmtPoly(c: number[]) {
  const terms: string[] = []
  for (let i = 0; i < c.length; i++) {
    const v = mod5(c[i])
    if (v === 0) continue
    if (i === 0) terms.push(`${v}`)
    else if (i === 1) terms.push(v === 1 ? 'x' : `${v}x`)
    else terms.push(v === 1 ? `x^${i}` : `${v}x^${i}`)
  }
  return terms.length ? terms.join(' + ') : '0'
}

function resetHw3Q3() {
  pCoeffs.value = [0, 3, 2, 0]
  qCoeffs.value = [3, 4, 0, 0]
  yVals.value = [0, 0, 1, 4]
}
</script>

<template>
  <Widget title="单位根对称性、FFT 蝶形分治 & 模 5 数论变换实验室（L5 核心 + H3 Q3）">
    <div class="ctrl">
      <div class="seg">
        <button type="button" :class="{ on: tab === 'roots' }" @click="tab = 'roots'">① 复平面单位根折半与蝶形合并</button>
        <button type="button" :class="{ on: tab === 'mod5' }" @click="tab = 'mod5'">② Homework #3 问题 #3（mod 5 FFT 演练器）</button>
      </div>
    </div>

    <!-- TAB 1: COMPLEX ROOTS -->
    <template v-if="tab === 'roots'">
      <p class="widget-note">点击或拖动选择配对下标 k：互为相反数的两个 N 次单位根 z = ωᴺᵏ 与 −z = ωᴺᵏ⁺ᴺ/² 平方后精准落到同一个 N/2 次单位根 z² = ωᴺ/²ᵏ，这就是 FFT 规模减半与蝶形成对计算的几何秘密！</p>
      <div class="ctrl">
        <div class="seg">
          <button type="button" :class="{ on: N === 4 }" @click="setN(4)">N = 4</button>
          <button type="button" :class="{ on: N === 8 }" @click="setN(8)">N = 8</button>
          <button type="button" :class="{ on: N === 16 }" @click="setN(16)">N = 16</button>
        </div>
        <label>
          配对下标 k = {{ pairIdx }}（范围 0…{{ halfN - 1 }}）
          <input type="range" min="0" :max="halfN - 1" step="1" v-model.number="selectedK">
        </label>
      </div>

      <div class="stats">
        <div class="stat"><b style="color:var(--accent)">ω_{{ N }}^{{ pairIdx }}</b><span>正根 z（{{ roots[pairIdx].angleDeg }}°）</span></div>
        <div class="stat"><b style="color:var(--prin)">−z = ω_{{ N }}^{{ oppIdx }}</b><span>对称负根（{{ roots[oppIdx].angleDeg }}°）</span></div>
        <div class="stat"><b class="ok-c">z² = ω_{{ halfN }}^{{ pairIdx }}</b><span>平方后合并到同一子问题节点</span></div>
        <div class="stat"><b>{{ Math.log2(N) }} 层</b><span>递归深度 log₂N（每层 O(N) 蝶形）</span></div>
      </div>

      <svg viewBox="0 0 520 225" style="width:100%; background: var(--vp-c-bg); border:1px solid var(--line); border-radius:10px; margin-top:6px;">
        <!-- Left circle: N-th roots of unity -->
        <text x="125" y="20" text-anchor="middle" font-size="12" font-weight="700" style="fill: var(--ink-2);">左：{{ N }} 次单位根（成对 z 与 −z）</text>
        <line x1="35" y1="122" x2="215" y2="122" style="stroke: var(--line); stroke-width:1.2;" />
        <line x1="125" y1="32" x2="125" y2="212" style="stroke: var(--line); stroke-width:1.2;" />
        <circle cx="125" cy="122" r="76" fill="none" style="stroke: var(--prin); stroke-width:1.6; opacity:0.55;" />
        <!-- Diameter joining z and -z -->
        <line
          :x1="rx(roots[pairIdx].re, 125, 76)" :y1="ry(roots[pairIdx].im, 122, 76)"
          :x2="rx(roots[oppIdx].re, 125, 76)" :y2="ry(roots[oppIdx].im, 122, 76)"
          stroke-dasharray="4,3"
          style="stroke: var(--hw); stroke-width:2;"
        />
        <g v-for="r in roots" :key="'r'+r.k" @click="selectedK = r.k % halfN" style="cursor:pointer;">
          <circle
            :cx="rx(r.re, 125, 76)" :cy="ry(r.im, 122, 76)"
            :r="r.k === pairIdx || r.k === oppIdx ? 7.5 : 4.2"
            :style="{
              fill: r.k === pairIdx ? 'var(--accent)' : r.k === oppIdx ? 'var(--prin)' : 'var(--ink-3)',
              stroke: 'var(--paper)', strokeWidth: 1.5
            }"
          />
        </g>
        <text :x="rx(roots[pairIdx].re, 125, 92)" :y="ry(roots[pairIdx].im, 122, 92) + 4" text-anchor="middle" font-size="11" font-weight="700" style="fill:var(--accent);">z</text>
        <text :x="rx(roots[oppIdx].re, 125, 92)" :y="ry(roots[oppIdx].im, 122, 92) + 4" text-anchor="middle" font-size="11" font-weight="700" style="fill:var(--prin);">−z</text>

        <!-- Middle squaring arrow -->
        <text x="260" y="96" text-anchor="middle" font-size="12" font-weight="700" style="fill: var(--ex);">z ↦ z²</text>
        <line x1="226" y1="112" x2="292" y2="112" style="stroke: var(--ex); stroke-width:2.5;" />
        <polygon points="292,107 302,112 292,117" style="fill: var(--ex);" />
        <text x="262" y="132" text-anchor="middle" font-size="10.5" style="fill: var(--ink-3);">2 点合一</text>
        <text x="262" y="148" text-anchor="middle" font-size="10.5" style="fill: var(--ink-3);">规模减半</text>

        <!-- Right: Butterfly unit -->
        <text x="410" y="20" text-anchor="middle" font-size="12" font-weight="700" style="fill: var(--ink-2);">右：第 k = {{ pairIdx }} 组蝶形合并</text>
        <!-- Boxes E_k, O_k -->
        <rect x="316" y="48" width="62" height="36" rx="7" style="fill: var(--prin-bg); stroke: var(--prin); stroke-width:1.5;" />
        <text x="347" y="70" text-anchor="middle" font-size="12" font-weight="700" style="fill: var(--prin);">E_{{ pairIdx }}</text>
        <rect x="316" y="142" width="62" height="36" rx="7" style="fill: var(--ex-bg); stroke: var(--ex); stroke-width:1.5;" />
        <text x="347" y="164" text-anchor="middle" font-size="12" font-weight="700" style="fill: var(--ex);">O_{{ pairIdx }}</text>

        <!-- Boxes a_hat_k, a_hat_{k+N/2} -->
        <rect x="436" y="48" width="68" height="36" rx="7" style="fill: var(--def-bg); stroke: var(--accent); stroke-width:1.5;" />
        <text x="470" y="70" text-anchor="middle" font-size="12" font-weight="700" style="fill: var(--accent);">â_{{ pairIdx }}</text>
        <rect x="436" y="142" width="68" height="36" rx="7" style="fill: var(--def-bg); stroke: var(--accent); stroke-width:1.5;" />
        <text x="470" y="164" text-anchor="middle" font-size="12" font-weight="700" style="fill: var(--accent);">â_{{ oppIdx }}</text>

        <!-- Butterfly cross lines -->
        <line x1="378" y1="66" x2="436" y2="66" style="stroke: var(--ink-2); stroke-width:1.8;" />
        <line x1="378" y1="74" x2="436" y2="152" style="stroke: var(--ink-2); stroke-width:1.8;" />
        <line x1="378" y1="152" x2="436" y2="74" style="stroke: var(--ex); stroke-width:2.0;" />
        <line x1="378" y1="160" x2="436" y2="160" style="stroke: var(--warn); stroke-width:2.0;" />

        <text x="408" y="102" text-anchor="middle" font-size="10.5" font-weight="700" style="fill: var(--ex);">+ω_{{ N }}^{{ pairIdx }}</text>
        <text x="408" y="176" text-anchor="middle" font-size="10.5" font-weight="700" style="fill: var(--warn);">−ω_{{ N }}^{{ pairIdx }}</text>

        <text x="410" y="205" text-anchor="middle" font-size="11" style="fill: var(--ink-3);">合并后直接算出 p(z) 与 p(−z) 两个值！</text>
      </svg>
    </template>

    <!-- TAB 2: MOD 5 FFT (HW3 Q3) -->
    <template v-else>
      <p class="widget-note">在有限域 ℤ₅ 中，ω = 3 恰好扮演复数虚数单位 i 的角色（3⁴ ≡ 1，3² ≡ 4 ≡ −1，1+3+4+2 ≡ 0 mod 5），逆根 ω⁻¹ ≡ 2，归一化因子 4⁻¹ ≡ 4 (mod 5)。</p>
      <div class="ctrl">
        <div class="seg">
          <button type="button" :class="{ on: mod5Mode === 'eval' }" @click="mod5Mode = 'eval'">Q3(2) 正变换 FFT 求值</button>
          <button type="button" :class="{ on: mod5Mode === 'ifft' }" @click="mod5Mode = 'ifft'">Q3(3) 逆变换 IFFT 插值</button>
          <button type="button" :class="{ on: mod5Mode === 'mul' }" @click="mod5Mode = 'mul'">Q3(4) 模 5 多项式乘法</button>
        </div>
        <button type="button" class="btn" @click="resetHw3Q3">恢复作业原题参数</button>
      </div>

      <!-- Q3(2) Forward FFT -->
      <template v-if="mod5Mode === 'eval'">
        <div class="ctrl">
          <label v-for="i in 4" :key="'pc'+i">
            a_{{ i - 1 }}
            <select v-model.number="pCoeffs[i - 1]">
              <option v-for="v in [0,1,2,3,4]" :key="v" :value="v">{{ v }}</option>
            </select>
          </label>
          <span class="muted" style="font-size:13px;">当前多项式：p(x) = {{ fmtPoly(pCoeffs) }} (mod 5)</span>
        </div>
        <div class="out prose">
          <span class="lbl">4 点递归 FFT（ω = 3, 节点序列 {1, 3, 4, 2} mod 5）：</span>
          <div>① <b>偶奇拆分</b>：偶子序列 a⁽ᵉ⁾ = ({{ pTrace.evenIn.join(', ') }})，奇子序列 a⁽ᵒ⁾ = ({{ pTrace.oddIn.join(', ') }})</div>
          <div>② <b>2 点子变换（ω² = 4 ≡ −1）</b>：E = (a₀+a₂, a₀−a₂) = <b>({{ pTrace.E.join(', ') }})</b>，O = (a₁+a₃, a₁−a₃) = <b>({{ pTrace.O.join(', ') }})</b></div>
          <div>③ <b>蝶形合并（k=0 用 ω⁰=1，k=1 用 ω¹=3）</b>：</div>
          <div style="font-family: var(--vp-font-family-mono); font-size:13px; margin-top:4px;">
            p(1) = E₀ + 1·O₀ ≡ <b>{{ pTrace.out[0] }}</b> &nbsp;|&nbsp;
            p(3) = E₁ + 3·O₁ ≡ <b>{{ pTrace.out[1] }}</b> &nbsp;|&nbsp;
            p(4) = E₀ − 1·O₀ ≡ <b>{{ pTrace.out[2] }}</b> &nbsp;|&nbsp;
            p(2) = E₁ − 3·O₁ ≡ <b>{{ pTrace.out[3] }}</b>
          </div>
          <div style="margin-top:6px;">最终点值结果：<b class="ok-c">{ {{ pTrace.out.join(', ') }} } (mod 5)</b></div>
        </div>
      </template>

      <!-- Q3(3) Inverse FFT -->
      <template v-else-if="mod5Mode === 'ifft'">
        <div class="ctrl">
          <label v-for="(pt, i) in [1, 3, 4, 2]" :key="'yv'+i">
            p({{ pt }})
            <select v-model.number="yVals[i]">
              <option v-for="v in [0,1,2,3,4]" :key="v" :value="v">{{ v }}</option>
            </select>
          </label>
        </div>
        <div class="out prose">
          <span class="lbl">4 点逆 FFT（ω⁻¹ ≡ 2 mod 5，最后乘 4⁻¹ ≡ 4 mod 5）：</span>
          <div>① <b>偶奇拆分</b>：偶部 ({{ ifftTrace.evenIn.join(', ') }})，奇部 ({{ ifftTrace.oddIn.join(', ') }})</div>
          <div>② <b>2 点子变换（(ω⁻¹)² = 4 ≡ −1）</b>：E = <b>({{ ifftTrace.E.join(', ') }})</b>，O = <b>({{ ifftTrace.O.join(', ') }})</b></div>
          <div>③ <b>蝶形合并（ω⁻¹ = 2）</b>：未归一化结果 = ({{ ifftTrace.out.join(', ') }})</div>
          <div>④ <b>归一化（整体 × 4 mod 5）</b>：系数 (a₀, a₁, a₂, a₃) = <b class="ok-c">({{ ifftTrace.norm.join(', ') }})</b></div>
          <div style="margin-top:4px;">还原多项式：<b class="ok-c">p(x) = {{ fmtPoly(ifftTrace.norm) }} (mod 5)</b></div>
        </div>
      </template>

      <!-- Q3(4) Polynomial Multiplication -->
      <template v-else>
        <div class="ctrl">
          <span style="font-size:13px; color:var(--ink-2);">p(x) = {{ fmtPoly(pCoeffs) }}，q(x) = {{ fmtPoly(qCoeffs) }}（3 − x ≡ 3 + 4x mod 5）</span>
        </div>
        <div class="out prose">
          <span class="lbl">模 5 FFT 乘法三步曲（N = 4 满足 deg(pq) = 3 &lt; 4，无回绕）：</span>
          <div>① <b>正变换求点值</b>：FFT(p) = <b>({{ mulTrace.pHat.join(', ') }})</b>，FFT(q) = <b>({{ mulTrace.qHat.join(', ') }})</b></div>
          <div>② <b>逐点相乘 (mod 5)</b>：r̂ = p̂ ⊙ q̂ = <b>({{ mulTrace.rHat.join(', ') }})</b></div>
          <div>③ <b>逆 FFT 还原系数</b>：IFFT(r̂) = <b class="ok-c">({{ mulTrace.rCoeffs.join(', ') }})</b></div>
          <div style="margin-top:6px;">乘积多项式：<b class="ok-c">p(x)q(x) ≡ {{ fmtPoly(mulTrace.rCoeffs) }} (mod 5)</b></div>
        </div>
      </template>
    </template>
  </Widget>
</template>
