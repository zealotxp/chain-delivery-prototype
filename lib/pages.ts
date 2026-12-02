import data from './pages.json'

export type ProtoPage = { title: string; screen?: string; body?: string; style?: string; js: string }

const pages = data as Record<string, ProtoPage>

export const getPage = (slug: string): ProtoPage | undefined => pages[slug]
export const pageSlugs = () => Object.keys(pages).filter((s) => s !== 'index')
