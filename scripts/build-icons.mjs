import { readFileSync, writeFileSync, mkdirSync, existsSync } from 'node:fs'
import { join, dirname } from 'node:path'
import { fileURLToPath } from 'node:url'
import { Resvg } from '@resvg/resvg-js'

const root = join(dirname(fileURLToPath(import.meta.url)), '..')
const src = join(root, 'node_modules/lucide-static/icons')
const out = join(root, 'public/icons')
mkdirSync(out, { recursive: true })

// 原型图标名 → Lucide 图标（保持原有功能含义）
const MAP = {
  home: 'house', grid: 'layout-grid', nearby: 'bike', life: 'mountain-snow', mine: 'user-round',
  search: 'search', cart: 'shopping-cart', back: 'chevron-left', right: 'chevron-right',
  up: 'chevrons-up', down: 'chevron-down', more: 'ellipsis', dot: 'ellipsis-vertical',
  target: 'circle-dot', close: 'x', check: 'check', plus: 'plus', minus: 'minus', trash: 'trash-2',
  gift: 'gift', card: 'credit-card', book: 'book-open', truck: 'truck', store: 'store',
  clock: 'clock', star: 'star', edit: 'pencil-line', location: 'map-pin', warn: 'triangle-alert',
  info: 'info', shield: 'shield-check', money: 'banknote', users: 'users', box: 'box', leaf: 'leaf',
  cake: 'cake-slice', wine: 'wine', send: 'send', qr: 'qr-code', scan: 'scan-line',
  service: 'headset', refresh: 'refresh-cw', note: 'notebook-text', tag: 'tag', sparkles: 'sparkles',
  filter: 'list-filter', share: 'share-2', phone: 'phone', heart: 'heart', package: 'package',
  wallet: 'wallet', list: 'clipboard-list', camera: 'camera', megaphone: 'megaphone', user: 'user-round',
}

for (const [name, lucide] of Object.entries(MAP)) {
  const file = join(src, lucide + '.svg')
  if (!existsSync(file)) { console.warn('missing', lucide); continue }
  const svg = readFileSync(file, 'utf8')
    .replace(/stroke="currentColor"/g, 'stroke="#000"')
    .replace(/stroke-width="2"/g, 'stroke-width="1.75"')
  const png = new Resvg(svg, { fitTo: { mode: 'width', value: 96 } }).render().asPng()
  writeFileSync(join(out, name + '.png'), png)
}
console.log('icons:', Object.keys(MAP).length)
