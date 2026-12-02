// 将 prototype-html/*.html 原型页面抽取为 React 可渲染的数据（结构 / 文案 / 脚本保持不变）
import { readFileSync, writeFileSync, readdirSync, mkdirSync } from 'node:fs'
import { join, dirname } from 'node:path'
import { fileURLToPath } from 'node:url'

const root = join(dirname(fileURLToPath(import.meta.url)), '..')
const srcDir = join(root, 'prototype-html')
const pages = {}

// 仅替换装饰性 emoji 为 PNG 图标/图片，文本内容不变
const decor = (html) =>
  html
    .replace('<div class="avatar">👤</div>', '<div class="avatar"><img src="/images/avatar.png" alt="用户头像"></div>')
    .replace(/📢 /g, '<i data-icon="megaphone" data-size="13"></i> ')

for (const file of readdirSync(srcDir).filter((f) => f.endsWith('.html'))) {
  const raw = readFileSync(join(srcDir, file), 'utf8')
  const slug = file.replace(/\.html$/, '')
  const title = (/<title>([^<]*)<\/title>/.exec(raw) || [])[1] || slug

  if (slug === 'index') {
    const style = (/<style>([\s\S]*?)<\/style>/.exec(raw) || [])[1] || ''
    const body = (/<body>([\s\S]*?)<\/body>/.exec(raw) || [])[1] || ''
    pages[slug] = { title, style, body: decor(body), js: '' }
    continue
  }

  const start = raw.indexOf('<div class="screen">') + '<div class="screen">'.length
  const endMarker = '<div class="toast" id="toast"></div>'
  const end = raw.indexOf(endMarker) + endMarker.length
  const screen = raw.slice(start, end)
  const scripts = [...raw.matchAll(/<script>([\s\S]*?)<\/script>/g)].map((m) => m[1])
  pages[slug] = { title, screen: decor(screen), js: decor(scripts.join('\n')) }
}

mkdirSync(join(root, 'lib'), { recursive: true })
writeFileSync(join(root, 'lib/pages.json'), JSON.stringify(pages))
console.log('pages:', Object.keys(pages).length)
