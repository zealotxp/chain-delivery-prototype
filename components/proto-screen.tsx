'use client'

import { useEffect, useRef } from 'react'

type Props = { slug: string; screen: string; js: string }

declare global {
  interface Window { __protoRan?: string }
}

export function ProtoScreen({ slug, screen, js }: Props) {
  const screenRef = useRef<HTMLDivElement>(null)

  useEffect(() => {
    if (window.__protoRan === slug) return
    window.__protoRan = slug
    // 以全局作用域执行原型页面脚本，保持原有交互逻辑不变
    const el = document.createElement('script')
    el.textContent = js
    document.body.appendChild(el)

    const page = screenRef.current?.querySelector<HTMLElement>('.page')
    if (!page) return
    const onScroll = () => screenRef.current?.classList.toggle('is-scrolled', page.scrollTop > 8)
    page.addEventListener('scroll', onScroll, { passive: true })

    const io = new IntersectionObserver(
      (entries) => entries.forEach((e) => e.isIntersecting && e.target.classList.add('in')),
      { root: page, threshold: 0.08 },
    )
    const watch = () =>
      page.querySelectorAll('.tower, .prod-card, .article-card, .store-card, .card, .gc-card, .book-card, .list, .form')
        .forEach((n) => { if (!n.classList.contains('rv')) { n.classList.add('rv'); io.observe(n) } })
    watch()
    const mo = new MutationObserver(watch)
    mo.observe(page, { childList: true, subtree: true })
    return () => { page.removeEventListener('scroll', onScroll); io.disconnect(); mo.disconnect() }
  }, [slug, js])

  return (
    <div className="stage">
      <div className="phone">
        <div ref={screenRef} className={`screen screen-${slug}`} dangerouslySetInnerHTML={{ __html: screen }} />
      </div>
      <aside className="stage-note">
        <b>乡味直达 · 高保真 UI</b>
        连锁同城配送小程序，以 375px 为设计基准。桌面端以手机框预览，手机端自动全屏。
        <br />
        <br />
        五底栏、页面跳转、表单、列表、按钮反馈均可点击体验；数据为本地模拟数据。
      </aside>
    </div>
  )
}
