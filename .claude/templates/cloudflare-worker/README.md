# Cloudflare Worker Application

A Qwik application optimized for deployment on Cloudflare Workers/Pages, styled with modern Tailwind CSS and DaisyUI.

## Tech Stack

- **Runtime:** Cloudflare Workers (edge computing)
- **Framework:** Qwik + QwikCity
- **Styling:** Tailwind CSS + DaisyUI (inline config)
- **Deployment:** Wrangler (Cloudflare CLI)
- **Code Style:** StandardJS (via Prettier)

## Setup

```bash
npm install
```

## Development

Run the development server with Cloudflare Workers emulation:

```bash
npm run dev
```

Visit http://localhost:5173

## Production

Build for production:

```bash
npm run build
```

Preview production build locally:

```bash
npm run preview
```

Deploy to Cloudflare Pages:

```bash
npm run deploy
```

## Testing

```bash
npm test
```

## Formatting

This project uses StandardJS code style (no semicolons, single quotes) via Prettier:

```bash
npm run fmt
```

## Features

- ⚡ Qwik for instant-on performance and resumability
- 🌍 Cloudflare Workers for global edge computing
- 🎨 Modern Tailwind CSS (v4-style inline config, no tailwind.config.js)
- 🌼 DaisyUI for beautiful pre-built components
- 🌙 Theme switching (light/dark/cupcake)
- 📦 Zero JavaScript by default (progressive enhancement)
- 🚀 Deploy to 300+ cities worldwide

## Project Structure

```
├── src/
│   ├── routes/                    # Page components (file-based routing)
│   ├── components/                # Reusable components
│   ├── root.tsx                   # App root
│   ├── global.css                 # Global styles with inline Tailwind config
│   ├── entry.cloudflare-pages.tsx # Cloudflare Workers entry point
│   └── entry.*.tsx                # Other entry points
├── adapters/
│   └── cloudflare-pages/          # Cloudflare Pages adapter
├── public/                        # Static assets
│   ├── _headers                   # Cloudflare Pages headers config
│   └── _redirects                 # Cloudflare Pages redirects config
├── wrangler.jsonc                 # Cloudflare Workers configuration
└── .assetsignore                  # Files to exclude from deployment
```

## Deployment

### First Time Setup

1. Login to Cloudflare:
   ```bash
   npx wrangler login
   ```

2. Deploy:
   ```bash
   npm run deploy
   ```

### Continuous Deployment

Connect your repository to Cloudflare Pages for automatic deployments:

1. Go to [Cloudflare Pages dashboard](https://dash.cloudflare.com/?to=/:account/pages)
2. Create a new project from your Git repository
3. Set build command: `npm run build`
4. Set build output directory: `dist`

## Environment Variables

Add secrets via Wrangler:

```bash
npx wrangler secret put MY_SECRET
```

Or set environment variables in the Cloudflare dashboard.

## Cloudflare Bindings

Uncomment and configure in `wrangler.jsonc` to use:

- **KV** - Key-Value storage
- **D1** - SQL database
- **R2** - Object storage
- **Durable Objects** - Stateful objects
- **AI** - AI models
- **Vectorize** - Vector database

Example:

```jsonc
{
  "kv_namespaces": [
    {
      "binding": "MY_KV",
      "id": "your-kv-namespace-id"
    }
  ]
}
```

Access in your code via `platform.env.MY_KV`.
