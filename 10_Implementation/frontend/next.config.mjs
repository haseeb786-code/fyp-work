const pages = process.env.CAREASSIST_PAGES === '1';
/** @type {import('next').NextConfig} */
const config = pages ? { output: 'export', basePath: '/fyp-work', trailingSlash: true, images: { unoptimized: true } } : {};
export default config;
