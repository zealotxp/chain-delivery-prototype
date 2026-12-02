import type { Metadata } from 'next'
import { notFound } from 'next/navigation'
import { ProtoScreen } from '@/components/proto-screen'
import { getPage, pageSlugs } from '@/lib/pages'

export const dynamicParams = false

export function generateStaticParams() {
  return pageSlugs().map((slug) => ({ slug }))
}

export async function generateMetadata({ params }: { params: Promise<{ slug: string }> }): Promise<Metadata> {
  const { slug } = await params
  const page = getPage(slug)
  return { title: page ? page.title.replace('连锁同城配送小程序原型', '乡味直达') : '乡味直达' }
}

export default async function Page({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params
  const page = getPage(slug)
  if (!page || !page.screen) notFound()
  return <ProtoScreen slug={slug} screen={page.screen} js={page.js} />
}
