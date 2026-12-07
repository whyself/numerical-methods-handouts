<script setup lang="ts">
defineProps<{ p: string }>()
</script>

<template>
  <span class="src ignore-header">{{ p.startsWith('L') || p.startsWith('P') ? p : 'P' + p }}</span>
</template>
