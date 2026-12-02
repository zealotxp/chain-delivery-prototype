/** @type {import('next').NextConfig} */
const nextConfig = {
  output: 'export',
  // 原型页面脚本直接操作 DOM，关闭严格模式避免开发环境重复执行
  reactStrictMode: false,
  images: { unoptimized: true },
}

export default nextConfig
