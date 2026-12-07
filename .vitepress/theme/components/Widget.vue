<script setup lang="ts">
defineProps<{ title: string; badge?: string }>()
</script>

<template>
  <div class="widget">
    <div class="widget-h"><span class="badge">{{ badge || '交互实验' }}</span><span v-html="title" /></div>
    <div class="widget-b"><slot /></div>
  </div>
</template>
