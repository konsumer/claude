import { defineConfig } from 'vite'
import { qwikCity } from '@builder.io/qwik-city/vite'
import { qwikVite } from '@builder.io/qwik/optimizer'
import tailwindcss from '@tailwindcss/vite'

export default defineConfig(() => {
  return {
    plugins: [qwikCity(), qwikVite(), tailwindcss()],
    build: {
      ssr: true,
      rollupOptions: {
        input: ['../../src/entry.cloudflare-pages.tsx', '@qwik-city-plan']
      },
      outDir: '../../dist'
    }
  }
})
