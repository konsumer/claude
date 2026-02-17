import { component$, Slot, useSignal, $ } from '@builder.io/qwik'
import type { RequestHandler } from '@builder.io/qwik-city'

export const onGet: RequestHandler = async ({ cacheControl }) => {
  cacheControl({
    staleWhileRevalidate: 60 * 60 * 24 * 7,
    maxAge: 5
  })
}

export default component$(() => {
  const themes = ['light', 'dark', 'cupcake']
  const currentThemeIndex = useSignal(0)

  const toggleTheme = $(() => {
    currentThemeIndex.value = (currentThemeIndex.value + 1) % themes.length
  })

  return (
    <div data-theme={themes[currentThemeIndex.value]}>
      {/* Navbar */}
      <div class="navbar bg-base-100 shadow-lg">
        <div class="flex-1">
          <a class="btn btn-ghost text-xl">Cloudflare App</a>
        </div>
        <div class="flex-none">
          <button class="btn btn-square btn-ghost" onClick$={toggleTheme}>
            <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" class="inline-block w-5 h-5 stroke-current">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z"></path>
            </svg>
          </button>
        </div>
      </div>

      {/* Main Content */}
      <main class="min-h-screen bg-base-200">
        <Slot />
      </main>
    </div>
  )
})
