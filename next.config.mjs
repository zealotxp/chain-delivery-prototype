/** @type {import('next').NextConfig} */
const nextConfig = {
  // 原型页面脚本直接操作 DOM，关闭严格模式避免开发环境重复执行
  reactStrictMode: false,
  // 保留原型全部跳转地址（xxx.html?query）
  async rewrites() {
    return [{ source: '/:slug([a-z][a-z-]*)\\.html', destination: '/:slug' }]
  },
  async headers() {
    return [
      {
        source: '/:path*',
        headers: [
          { key: 'X-Content-Type-Options', value: 'nosniff' },
          { key: 'Referrer-Policy', value: 'strict-origin-when-cross-origin' },
          { key: 'Permissions-Policy', value: 'camera=(), microphone=(), geolocation=()' },
        ],
      },
    ]
  },
}

export default nextConfig
