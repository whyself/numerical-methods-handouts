<script setup lang="ts">
import { qaState } from '../lib/store'

function toggle() {
  qaState.revealed = !qaState.revealed
  qaState.version++
}
</script>

<template>
  <button class="btn" type="button" @click="toggle">{{ qaState.revealed ? '收起全部思考题答案' : '展开全部思考题答案' }}</button>
</template>
