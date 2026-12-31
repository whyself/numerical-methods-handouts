<script setup lang="ts">
import {ref, watch} from 'vue'
import {qaState} from '../lib/store'
const shown=ref(false)
watch(()=>qaState.version,()=>shown.value=qaState.revealed)
</script>
<template>
  <section class="check">
    <button type="button" :aria-expanded="shown" @click="shown = !shown">
      <small>想一想</small>
      <span><slot name="q" /></span>
      <b>{{ shown ? '收起 −' : '看解答 +' }}</b>
    </button>
    <div class="answer" v-show="shown"><slot /></div>
  </section>
</template>
<style scoped>
.check {border:1px solid var(--line);border-radius:10px;margin:24px 0;background:var(--paper);overflow:hidden}
button{width:100%;text-align:left;display:flex;flex-wrap:wrap;align-items:baseline;gap:10px;color:var(--ink);font-weight:550;font-size:16px;padding:16px;line-height:1.8}
button span{flex:1 1 220px;min-width:0}button small,button b{color:var(--ex);font-size:14px;font-weight:600}
button:hover{background:var(--ex-bg)}button:focus-visible{outline:2px solid var(--ex);outline-offset:-3px}
.answer{border-top:1px solid var(--line);padding:0 18px;font-size:16px}
@media print{.answer{display:block!important}button b{display:none}}
</style>
