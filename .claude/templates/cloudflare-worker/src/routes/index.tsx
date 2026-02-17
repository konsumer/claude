import { component$ } from '@builder.io/qwik'
import type { DocumentHead } from '@builder.io/qwik-city'

export default component$(() => {
  return (
    <div class="container mx-auto px-4 py-8">
      <div class="hero bg-base-100 rounded-lg shadow-xl">
        <div class="hero-content text-center">
          <div class="max-w-md">
            <h1 class="text-5xl font-bold">Hello from Cloudflare!</h1>
            <p class="py-6">Built with Qwik, Cloudflare Workers, Tailwind CSS, and DaisyUI</p>
            <div class="badge badge-primary badge-lg">Edge Computing</div>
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
            <h2 class="card-title">Cloudflare</h2>
            <p>Serverless at the edge for blazing fast performance</p>
          </div>
        </div>
      </div>
    </div>
  )
})

export const head: DocumentHead = {
  title: 'Cloudflare Worker App',
  meta: [
    {
      name: 'description',
      content: 'Qwik application running on Cloudflare Workers'
    }
  ]
}
