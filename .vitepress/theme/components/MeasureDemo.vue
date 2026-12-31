<script setup lang="ts">
import { ref,computed } from 'vue'
const middle=ref(4)
const mode=ref(0)
const choices=['二次插值','最小二乘','绝对误差和','最大误差']
const explanation=[
 '允许曲线弯曲，三个读数就都能保留。中间的读数一变，两侧的预测也跟着变。',
 '固定斜率为 1，让三个残差的平方和最小。中间读数的变化量有三分之一分给了截距。',
 '两端测得的直线不动。对这组三点，把偏差留在中间一点，就能使绝对误差之和最小。',
 '让两端和中点分担误差。把直线再往上或往下挪，最坏的偏差都会增大。'
]
const sample=computed(()=>[1,middle.value,3])
function fit(x:number){
 const delta=middle.value-2
 return x+1+delta*[x*(2-x),1/3,0,1/2][mode.value]
}
const px=(x:number)=>50+x*174, py=(y:number)=>260-y*46
const curve=computed(()=>Array.from({length:121},(_,j)=>[px(j/60),py(fit(j/60))].join(',')).join(' '))
const fmt=(v:number)=>Number(v.toFixed(3))
</script>
<template>
  <div class="demo">
    <div class="line"><span>在 x = 0.5 处的预测</span><strong aria-live="polite">{{fmt(fit(.5))}}</strong></div>
    <svg viewBox="0 0 448 300" role="img" aria-label="三个黑点是观测值，橙色圆点是半路的预测值，竖线表示偏差">
      <g fill="var(--ink-2)" font-size="14">
        <g v-for="k in [0,1,2,3,4,5]" :key="k">
          <path :d="'M34 '+py(k)+' H427'" stroke="var(--line)" />
          <text x="12" :y="py(k)+5">{{k}}</text>
        </g>
        <text v-for="x in [0,.5,1,1.5,2]" :key="x" :x="px(x)" y="285" text-anchor="middle">{{x}}</text>
      </g>
      <path :d="'M137 15 V260'" stroke="var(--accent)" stroke-dasharray="4 5"/>
      <polyline :points="curve" stroke="var(--ex)" fill="none" stroke-width="3.4"/>
      <g v-for="(v,i) in sample" :key="i">
        <line :x1="px(i)" :x2="px(i)" :y1="py(v)" :y2="py(fit(i))" stroke="var(--accent)" stroke-width="3"/>
        <circle :cx="px(i)" :cy="py(v)" r="5.8" fill="var(--ink)"/>
      </g>
      <circle cx="137" :cy="py(fit(.5))" r="6.5" stroke="var(--paper)" stroke-width="2" fill="var(--accent)"/>
    </svg>
    <div class="modes"><button type="button" v-for="(v,i) in choices" :key="v" :aria-pressed="mode===i" @click="mode=i">{{v}}</button></div>
    <label>中点读数 <input aria-label="中点读数" v-model.number="middle" type="range" min="1" max="5" step=".1"><output>{{middle.toFixed(1)}}</output><button type="button" @click="middle=4;mode=0">复位</button></label>
    <div class="note">{{explanation[mode]}}</div>
  </div>
</template>
<style scoped>
.demo{padding:clamp(14px,2vw,26px);border:1px solid var(--line);border-radius:16px;background:var(--paper);font-size:14px;color:var(--ink-2);box-shadow:0 10px 34px #59412509}
.line,label,.modes{display:flex;align-items:center;gap:10px}.line{justify-content:space-between;font-weight:600}.line strong{font:600 30px/1.1 Georgia,serif;color:var(--accent);font-variant-numeric:tabular-nums}
svg{width:100%;display:block;margin:4px auto 8px;max-height:305px}.modes{display:grid;grid-template-columns:repeat(4,1fr);gap:5px}
button{cursor:pointer;font-size:13px;color:var(--ink-2);font-family:inherit}
.modes button{background:var(--bg2);border-radius:7px;line-height:1.45;padding:9px 2px}
.modes button[aria-pressed=true]{background:var(--ex);color:var(--paper);font-weight:600}
label{margin-top:15px;line-height:26px}input{accent-color:var(--ex);min-width:30px;flex:1;cursor:pointer}
output{font-variant-numeric:tabular-nums;font-weight:bold}label button{color:var(--accent)}.note{margin-top:9px;line-height:1.7;font-size:14px;min-height:3.4em}
@media(max-width:520px){.modes{grid-template-columns:1fr 1fr}.note{min-height:5em}}
</style>
