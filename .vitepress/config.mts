import { defineConfig } from 'vitepress'
import container from 'markdown-it-container'

// 提示框类型 → 默认标签
const BOXES: Record<string, string> = {
  def: '定义',
  prin: '直觉',
  ex: '示例',
  warn: '易错',
  exam: '核心',
  hw: '作业母题',
  variant: '变式预测'
}

// 解析容器标题：`::: def [自定义标签] 标题文字 @L10(Fall) P5–8 {#anchor}`
function parseTitle(info: string, md: any) {
  let s = info.trim(), tag = '', page = '', id = ''
  const mid = s.match(/\s*\{#([A-Za-z0-9_-]+)\}\s*$/)
  if (mid) { id = mid[1]; s = s.slice(0, mid.index) }
  const mt = s.match(/^\[([^\]]+)\]\s*/)
  if (mt) { tag = mt[1]; s = s.slice(mt[0].length) }
  const mp = s.match(/\s*@((?:L\d+(?:-AI|\(Fall\))?\s+)?P.+)$/)
  if (mp) {
    page = mp[1].replace(/\s+@/g, ' · ').trim()
    s = s.slice(0, mp.index)
  }
  return {
    id,
    tag,
    title: s ? md.renderInline(s) : '',
    page: page ? `<span class="src">${page}</span>` : ''
  }
}

export default defineConfig({
  lang: 'zh-CN',
  title: '计算方法可视化讲义',
  description: '南京大学《计算方法 (Fall 2026)》· 几何直觉 · 交互实验 · A1–A7 作业母题全解',
  base: process.env.VITEPRESS_BASE || '/',
  cleanUrls: true,
  srcExclude: ['AUTHORING.md', 'README.md', 'VIDEO_REFERENCES.md', 'manim/**'],
  lastUpdated: true,
  markdown: {
    math: true,
    config(md) {
      for (const [name, label] of Object.entries(BOXES)) {
        md.use(container, name, {
          render(tokens: any[], idx: number) {
            const t = tokens[idx]
            if (t.nesting !== 1) return '</div>\n'
            const { id, tag, title, page } = parseTitle(t.info.trim().slice(name.length), md)
            const finalId = id || (typeof t.attrGet === 'function' ? t.attrGet('id') : '') || ''
            const idAttr = finalId ? ` id="${finalId}"` : ''
            return `<div${idAttr} class="box ${name}"><div class="box-h"><span class="tag">${tag || label}</span><span>${title}</span>${page}</div>\n`
          }
        })
      }
      // 先想再看：标题是问题，正文是答案
      md.use(container, 'qa', {
        render(tokens: any[], idx: number) {
          const t = tokens[idx]
          if (t.nesting !== 1) return '</QaCard>\n'
          const { title, page } = parseTitle(t.info.trim().slice(2), md)
          return `<QaCard><template #q>${title}${page}</template>\n`
        }
      })
      md.use(container, 'tldr', { render: (tk: any[], i: number) => tk[i].nesting === 1 ? '<div class="tldr">\n' : '</div>\n' })
      md.use(container, 'recap', { render: (tk: any[], i: number) => tk[i].nesting === 1 ? '<div class="recap">\n' : '</div>\n' })
      md.use(container, 'card', {
        render(tokens: any[], idx: number) {
          const t = tokens[idx]
          if (t.nesting !== 1) return '</div>\n'
          const { title } = parseTitle(t.info.trim().slice(4), md)
          return `<div class="card"><b>${title}</b>\n`
        }
      })
    }
  },
  themeConfig: {
    nav: [
      { text: '首页', link: '/' },
      {
        text: '课程模块 (M1–M7)',
        items: [
          { text: 'M1 求根与迭代收敛', link: '/modules/m1-root-finding' },
          { text: 'M2 插值、编码与最优逼近', link: '/modules/m2-interpolation-approx' },
          { text: 'M3 线性系统、投影与正交分解', link: '/modules/m3-linear-systems' },
          { text: 'M4 特征值、SVD 与矩阵分解', link: '/modules/m4-eigen-svd' },
          { text: 'M5 自动微分与共轭梯度', link: '/modules/m5-opt-ad-cg' },
          { text: 'M6 随机游走与谱图论', link: '/modules/m6-spectral-graph' },
          { text: 'M7 等效电阻与线性规划（A7）', link: '/modules/m7-resistance-lp' }
        ]
      },
      { text: '作业母题反查 (A1–A7)', link: '/homework/index' }
    ],
    sidebar: [
      {
        text: '课程七大核心模块',
        items: [
          { text: 'M1 求根与迭代收敛（L1 · A1–A2）', link: '/modules/m1-root-finding' },
          { text: 'M2 插值、编码与最优逼近（L2–L3 · A2–A4）', link: '/modules/m2-interpolation-approx' },
          { text: 'M3 线性系统、投影与正交分解（L4–L6 · A2–A5）', link: '/modules/m3-linear-systems' },
          { text: 'M4 特征值、SVD 与矩阵分解（L7–L9F · A4–A5）', link: '/modules/m4-eigen-svd' },
          { text: 'M5 自动微分与共轭梯度（L10F/L9 · A4–A5）', link: '/modules/m5-opt-ad-cg' },
          { text: 'M6 随机游走与谱图论（L10–L11 · A6）', link: '/modules/m6-spectral-graph' },
          { text: 'M7 等效电阻与线性规划（A7）', link: '/modules/m7-resistance-lp' }
        ]
      },
      {
        text: '历次作业母题索引',
        items: [
          { text: 'A1–A7 全 33 题精准反查总表', link: '/homework/index' }
        ]
      }
    ],
    outline: { level: [2, 3], label: '本页目录' },
    docFooter: { prev: '上一节', next: '下一节' },
    lastUpdated: { text: '最后更新' },
    darkModeSwitchLabel: '外观',
    lightModeSwitchTitle: '切换到浅色',
    darkModeSwitchTitle: '切换到深色',
    sidebarMenuLabel: '目录',
    returnToTopLabel: '回到顶部',
    search: {
      provider: 'local',
      options: {
        translations: {
          button: { buttonText: '搜索讲义', buttonAriaLabel: '搜索讲义' },
          modal: {
            noResultsText: '没有找到结果',
            resetButtonTitle: '清除',
            footer: { selectText: '选择', navigateText: '切换', closeText: '关闭' }
          }
        }
      }
    }
  }
})
