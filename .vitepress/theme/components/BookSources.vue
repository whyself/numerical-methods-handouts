<script setup lang="ts">
import {computed,ref} from 'vue'
import {chapters, readingNotes} from '../../book'
import {references} from '../../references'
const props=defineProps<{chapter?: number}>()
const section=ref(0)
const kind=ref('全部')
const query=ref('')
const isPdf=(url:string)=>/\.pdf(?:$|[?#])/i.test(url)
const groups=computed(()=>chapters.map(([title],i)=>({
 title,i,rows:references.filter(([id,type,topic,url,tip])=> i===id && (!(props.chapter||section.value)||id===(props.chapter||section.value))
  && (kind.value==='全部'||(kind.value==='PDF'?isPdf(url):kind.value===type)) && (topic+title+tip).toLowerCase().includes(query.value.trim().toLowerCase()))
})).filter(g=>g.rows.length))
const count=computed(()=>groups.value.reduce((n,g)=>n+g.rows.length,0))
</script>
<template>
 <section class="sources">
  <template v-if="!chapter">
    <div class="filters">
      <select aria-label="章节" v-model.number="section"><option value="0">全书</option>
       <option v-for="(entry,i) in chapters.slice(1)" :value="i+1" :key="entry[1]">{{i+1}}　{{entry[0]}}</option>
      </select>
      <input type="search" v-model="query" aria-label="查找资料" placeholder="查找作者或主题">
    </div>
    <div class="types">
     <button type="button" v-for="k in ['全部','PDF','教材','讲义','文章','视频','交互']" :key="k" :aria-pressed="kind===k" @click="kind=k">{{k}}</button>
     <small aria-live="polite">{{count}} 条</small>
    </div>
    <p v-if="!count">没有匹配的资料。<button type="button" @click="section=0;kind='全部';query=''">清除筛选</button></p>
  </template>
  <div v-for="g in groups" :key="g.i">
    <h3 v-if="!chapter">{{String(g.i).padStart(2,'0')}}　{{g.title}}</h3>
    <details v-if="readingNotes[g.i]">
      <summary>看这一组材料时，留意什么</summary>
      <p>{{readingNotes[g.i]}}</p>
    </details>
    <div class="refrow" v-for="r in g.rows" :key="r[3]">
     <span>{{r[1]}}</span>
     <div><a :href="r[3]" target="_blank" rel="noopener noreferrer">{{r[2]}} ↗</a><small v-if="isPdf(r[3])" class="pdf-note">PDF · 可在浏览器或阅读器中保存</small><div class="why">{{r[4]}}</div></div>
    </div>
  </div>
 </section>
</template>
<style scoped>
.sources{margin:18px 0}
.filters,.types{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
input,select,.types button{padding:7px 10px;background:var(--paper);border:1px solid var(--line);border-radius:7px;color:var(--ink);font:inherit;font-size:14px;line-height:1.6}
select,input{flex:1 1 200px;max-width:100%;min-width:0}
.types{margin:12px 0;gap:6px}.types button{padding:4px 9px}.types button[aria-pressed=true]{color:var(--vp-c-bg);background:var(--accent);border-color:var(--accent)}
small{margin-left:auto;color:var(--ink-2)}.refrow{border-top:1px solid var(--line);padding:14px 0;display:grid;grid-template-columns:44px 1fr;align-items:start;gap:12px;font-size:15px;line-height:1.6;overflow-wrap:anywhere}
details{margin:10px 0 12px;padding:10px 14px;background:var(--bg2);border-radius:8px;line-height:1.7;font-size:15px}summary{cursor:pointer;color:var(--ex);font-weight:600}details p{margin:8px 0 0}
.refrow span{font-size:12px;color:var(--ex);background:var(--ex-bg);text-align:center;border-radius:4px;padding:4px 0}
.refrow a{text-decoration:none;font-weight:600}.refrow a:hover{text-decoration:underline}.why{font-size:14px;color:var(--ink-2);margin-top:5px}
.refrow .pdf-note{display:inline-block;margin:0 0 0 9px;padding:1px 7px;border:1px solid var(--line);border-radius:4px;font-size:11px;font-weight:400;color:var(--ink-2)}
</style>
