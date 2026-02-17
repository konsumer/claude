import { component$, useSignal, useTask$ } from '@builder.io/qwik'
import type { DocumentHead } from '@builder.io/qwik-city'

export default component$(() => {
  const serverStatus = useSignal('checking...')

  useTask$(async () => {
    try {
      const res = await fetch('/api/health')
      const data = await res.json()
      serverStatus.value = data.status.toUpperCase()
    } catch (err) {
      serverStatus.value = 'ERROR'
      console.error(err)
    }
  })

  return (
    <div class="container mx-auto px-4 py-8">
      <div class="hero bg-base-100 rounded-lg shadow-xl">
        <div class="hero-content text-center">
          <div class="max-w-md">
            <h1 class="text-5xl font-bold">Hello from Qwik!</h1>
            <p class="py-6">Built with Qwik, Tailwind CSS, and DaisyUI</p>
            <div class="stats shadow">
              <div class="stat">
                <div class="stat-title">Server Status</div>
                <div class="stat-value text-sm">{serverStatus.value}</div>
              </div>
            </div>
            <div class="mt-6">
              <button class="btn btn-primary">Get Started</button>
            </div>
          </div>
        </div>
      </div>

      {/* Example Cards */}
      <div class="grid grid-cols-1 md:grid-cols-3 gap-4 mt-8">
        <div class="card bg-base-100 shadow-xl">
          <div class="card-body">
            <h2 class="card-title">Qwik</h2>
            <p>Resumable framework with instant-on performance</p>
          </div>
        </div>
        <div class="card bg-base-100 shadow-xl">
          <div class="card-body">
            <h2 class="card-title">DaisyUI</h2>
            <p>Beautiful component library built on Tailwind</p>
          </div>
        </div>
        <div class="card bg-base-100 shadow-xl">
          <div class="card-body">
            <h2 class="card-title">Server Functions</h2>
            <p>Built-in server-side capabilities with Qwik</p>
          </div>
        </div>
      </div>
    </div>
  )
})

export const head: DocumentHead = {
  title: 'Qwik App',
  meta: [
    {
      name: 'description',
      content: 'Fullstack web application with Qwik'
    }
  ]
}
