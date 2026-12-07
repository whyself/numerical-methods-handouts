<script setup lang="ts">
import { ref } from 'vue'
import { withBase } from 'vitepress'

const props = defineProps<{
  src: string
  title: string
  caption?: string
  poster?: string
}>()

const videoEl = ref<HTMLVideoElement | null>(null)
const rate = ref(1)
const loop = ref(true)

const videoUrl = withBase(props.src)
const posterUrl = props.poster ? withBase(props.poster) : undefined

function setRate(r: number) {
  rate.value = r
  if (videoEl.value) videoEl.value.playbackRate = r
}

function replay() {
  if (!videoEl.value) return
  videoEl.value.currentTime = 0
  videoEl.value.play()
}
</script>

<template>
  <div class="widget">
    <div class="widget-h">
      <span class="badge manim">Manim 几何直觉</span>
      <span v-html="title" />
    </div>
    <div class="widget-b">
      <div class="manim-frame">
        <video
          ref="videoEl"
          :src="videoUrl"
          :poster="posterUrl"
          controls
          playsinline
          muted
          :loop="loop"
          preload="metadata"
        />
      </div>
      <div class="ctrl" style="justify-content: space-between; margin-top: 10px;">
        <div class="ctrl" style="margin: 0;">
          <button class="btn" type="button" @click="replay">从头重播</button>
          <div class="seg">
            <button type="button" :class="{ on: rate === 0.5 }" @click="setRate(0.5)">0.5×</button>
            <button type="button" :class="{ on: rate === 1 }" @click="setRate(1)">1×</button>
            <button type="button" :class="{ on: rate === 1.5 }" @click="setRate(1.5)">1.5×</button>
          </div>
          <label><input type="checkbox" v-model="loop"> 循环播放</label>
        </div>
      </div>
      <p v-if="caption" class="widget-note" style="margin: 6px 0 0;" v-html="caption" />
    </div>
  </div>
</template>

<style scoped>
.manim-frame {
  background: #14161a;
  border-radius: 10px;
  overflow: hidden;
  border: 1px solid var(--line);
}
.manim-frame video {
  display: block;
  width: 100%;
  max-height: 440px;
  object-fit: contain;
}
</style>
