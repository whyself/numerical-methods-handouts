<script setup lang="ts">
import {withBase} from 'vitepress'
import {chapters, chapterLink, parts, appendix} from '../../book'
</script>
<template>
  <div class="cover">
    <section class="hero">
      <div class="start">
        <div class="folio">南京大学　·　2026 秋季学期</div>
        <h1>计算方法</h1>
        <div class="english" lang="en">Numerical Methods</div>
        <p>一条两公里长的路上，三个传感器依次读到 1、4、3。离起点半公里的地方，读数应该是多少？</p>
        <p>试着换一种拟合方法。三次观测没有变，预测却变了。我们就从这个差别开始。</p>
        <a class="begin" :href="withBase(chapterLink(0))">读引言　→</a>
        <a class="resume" href="#chapters">浏览全书</a>
      </div>
      <MeasureDemo />
    </section>
    <section id="chapters">
      <div class="tocHead"><h2>讲义目录</h2><span>三篇　/　十三章</span></div>
      <div v-for="(part,k) in parts" :key="k" class="part">
        <div class="topic">
          <small>{{ ['上篇','中篇','下篇'][k] }}</small>
          <h3>{{part.title}}</h3>
          <p>{{ ['怎样从有限的采样，推断没有测过的地方？','矩阵作用一次，哪些方向变化最大？反复作用，哪些差别会留下来？','目标和约束写清楚了，怎样求出最好的解，又怎样证明它最优？'][k] }}</p>
        </div>
        <div class="rows">
          <a v-for="i in part.end-part.start+1" :key="i" :href="withBase(chapterLink(part.start+i-1))">
            <em>{{ String(part.start+i-1).padStart(2,'0') }}</em>
            <div><strong>{{chapters[part.start+i-1][0]}}</strong><span>{{chapters[part.start+i-1][2]}}</span></div>
            <span class="arrow" aria-hidden="true">↗</span>
          </a>
        </div>
      </div>
      <div class="part">
        <div class="topic"><small>附录</small><h3>练习与资料</h3></div>
        <div class="rows">
          <a v-for="(item,i) in appendix" :key="i" :href="withBase(item.link)">
            <em>{{i?'B':'A'}}</em><div><strong>{{item.text}}</strong><span>{{i?'课程课件、教材章节、作者文章与公开课':'七次作业解析与 2024 年期末回忆卷'}}</span></div><span class="arrow">↗</span>
          </a>
        </div>
      </div>
    </section>
  </div>
</template>
<style scoped>
.cover{max-width:1160px;width:90%;margin:auto;padding-bottom:70px;color:var(--ink)}
.hero{display:grid;grid-template-columns:.95fr 1.08fr;align-items:center;gap:7%;padding:64px 0 72px}
.folio,small{color:var(--ex);font-size:14px;font-weight:650;letter-spacing:.08em}
h1,h2,h3{font-family:var(--book-serif);font-weight:700}
h1{font-size:clamp(46px,5.8vw,84px);letter-spacing:.035em;line-height:1.25;margin:23px 0 0}
.english{font:italic 26px Georgia,serif;color:var(--ink-2);margin:4px 0 34px}
p{font-size:18px;line-height:1.95;color:var(--ink-2);margin:0 0 14px;max-width:25em}
.start a{display:inline-block;padding:12px 20px;margin:15px 12px 0 0;font-size:15px;font-weight:600}
.begin{color:#fff;background:var(--accent);border-radius:8px}.begin:hover{filter:brightness(1.12)}
.resume{color:var(--ex)}.resume:hover{text-decoration:underline}
.tocHead{display:flex;align-items:baseline;justify-content:space-between;padding:0 0 18px;border-bottom:2px solid var(--ink)}
h2{font-size:31px;line-height:1.4}.tocHead span,.rows div span{color:var(--ink-2);font-size:14px}
.part{display:grid;grid-template-columns:32% 1fr;gap:7%;padding:28px 0;border-bottom:1px solid var(--ink-3)}
.topic{padding:14px 0}h3{font-size:25px;line-height:1.5;margin:5px 0 14px}.topic p{font-size:16px}
.rows a{display:flex;align-items:baseline;gap:22px;padding:14px 3px;line-height:1.85;border-bottom:1px solid var(--line)}
.rows a:last-child{border:0}.rows strong,.rows div span{display:block}.rows strong{font-size:18px;font-weight:600}
.rows em{min-width:1.35em;font:italic 20px Georgia;color:var(--accent)}.rows a:hover strong{color:var(--ex)}
.arrow{margin-left:auto;color:var(--ink-3)}.rows a:hover .arrow{color:var(--ex)}
@media(max-width:810px){.part,.hero{display:block}.hero{padding:28px 0 40px}.start{margin-bottom:32px}.start p{font-size:16px}.english{font-size:22px;margin:6px 0 20px}h1{margin-top:14px}.part{padding:18px 0}.topic p{margin-bottom:0}.rows a{gap:10px}.rows strong{font-size:16px}h2{font-size:26px}h3{font-size:22px}}
</style>
