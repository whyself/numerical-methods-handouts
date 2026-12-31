import DefaultTheme from 'vitepress/theme'
import type { Theme } from 'vitepress'
import Layout from './Layout.vue'
import './custom.css'
import './book.css'

const modules = import.meta.glob('./components/*.vue', { eager: true }) as Record<string, any>

export default {
  extends: DefaultTheme,
  Layout,
  enhanceApp({ app }) {
    for (const path in modules) {
      const name = path.split('/').pop()!.replace('.vue', '')
      app.component(name, modules[path].default)
    }
  }
} satisfies Theme
