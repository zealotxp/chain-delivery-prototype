import type { Metadata } from 'next'
import { notFound } from 'next/navigation'
import { ProtoScreen } from '@/components/proto-screen'
import { getPage } from '@/lib/pages'

export const metadata: Metadata = { title: '首页 · 乡味直达' }

export default function Home() {
  const page = getPage('home')
  if (!page || !page.screen) notFound()
  return <ProtoScreen slug="home" screen={page.screen} js={page.js} />
}
