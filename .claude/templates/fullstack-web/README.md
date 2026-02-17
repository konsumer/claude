# Qwik Web Application

A fullstack web application built entirely with Qwik, styled with modern Tailwind CSS and DaisyUI.

## Tech Stack

- **Framework:** Qwik + QwikCity (handles both frontend and backend)
- **Styling:** Tailwind CSS + DaisyUI (inline config)
- **Code Style:** StandardJS (via Prettier)

## Setup

```bash
npm install
```

## Development

Run the development server:

```bash
npm run dev
```

Visit http://localhost:5173

Qwik's dev server handles both frontend rendering and API routes!

## Production

Build for production:

```bash
npm run build
```

Preview production build locally:

```bash
npm run preview
```

Start production server:

```bash
npm start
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
- 🎨 Modern Tailwind CSS (v4-style inline config, no tailwind.config.js)
- 🌼 DaisyUI for beautiful pre-built components
- 🌙 Theme switching (light/dark/cupcake)
- 🔧 Built-in server-side capabilities (no Express needed!)
- 📦 Zero JavaScript by default (progressive enhancement)
- 🚀 API routes via Qwik's route handlers

## Project Structure

```
├── src/
│   ├── routes/          # Page components and API routes (file-based routing)
│   │   ├── api/         # API endpoints (server-side)
│   │   ├── index.tsx    # Home page
│   │   └── layout.tsx   # Layout wrapper
│   ├── components/      # Reusable components
│   ├── root.tsx         # App root
│   ├── global.css       # Global styles with inline Tailwind config
│   └── entry.*.tsx      # Entry points for different environments
└── public/              # Static assets
```

## Server-Side Features

Qwik provides built-in server-side capabilities:

### API Routes

Create API endpoints in `src/routes/api/`:

```typescript
// src/routes/api/health/index.ts
import type { RequestHandler } from '@builder.io/qwik-city'

export const onGet: RequestHandler = async ({ json }) => {
  json(200, { status: 'ok' })
}
```

### Server Functions

Use `server$()` for server-side logic in components:

```typescript
import { server$ } from '@builder.io/qwik-city'

const getData = server$(async () => {
  // This runs on the server!
  const data = await database.query()
  return data
})
```

### Route Handlers

Add server-side logic to any route:

```typescript
// In any route file
export const onGet: RequestHandler = async ({ cacheControl }) => {
  cacheControl({
    maxAge: 3600
  })
}
```
