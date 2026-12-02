import type { Metadata, Viewport } from 'next'
import Script from 'next/script'
import { Noto_Sans_SC, Noto_Serif_SC } from 'next/font/google'
import './globals.css'

const sans = Noto_Sans_SC({ subsets: ['latin'], weight: ['400', '500', '700'], variable: '--font-sans-loaded', display: 'swap' })
const serif = Noto_Serif_SC({ subsets: ['latin'], weight: ['600', '700', '900'], variable: '--font-serif-loaded', display: 'swap' })

export const metadata: Metadata = {
  title: '乡味直达 · 连锁同城配送',
  description: '连锁同城配送小程序高保真 UI：塔层式精品首页、附近快送、送礼专区、礼品卡与礼品册。',
}

export const viewport: Viewport = {
  width: 'device-width',
  initialScale: 1,
  maximumScale: 1,
  userScalable: false,
  themeColor: '#B8422A',
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="zh-CN" className={`${sans.variable} ${serif.variable} bg-background`}>
      <body className="font-sans">
        <Script src="/assets/data.js" strategy="beforeInteractive" />
        <Script src="/assets/app.js" strategy="beforeInteractive" />
        {children}
      </body>
    </html>
  )
}
