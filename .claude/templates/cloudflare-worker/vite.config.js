import { defineConfig } from 'vite'
import { qwikCity } from '@builder.io/qwik-city/vite'
import { qwikVite } from '@builder.io/qwik/optimizer'
import tailwindcss from '@tailwindcss/vite'

export default defineConfig(async () => {
  const { getPlatformProxy } = await import('wrangler')
  const platform = await getPlatformProxy()

  return {
    plugins: [qwikCity({ platform }), qwikVite(), tailwindcss()],
    dev: {
      headers: {
        'Cache-Control': 'public, max-age=0'
      }
    },
    preview: {
      headers: {
        'Cache-Control': 'public, max-age=600'
      }
    },
    server: {
      port: 5173
    }
  }
})
