import { readFileSync } from 'node:fs'
import { createRequire } from 'node:module'
import { fileURLToPath } from 'node:url'
import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

const websiteDirectory = fileURLToPath(new URL('.', import.meta.url))
const require = createRequire(import.meta.url)
const fontLicenses = {
  'Inter-OFL.txt': '@fontsource-variable/inter/LICENSE',
  'IBM-Plex-Mono-OFL.txt': '@fontsource/ibm-plex-mono/LICENSE',
}

export default defineConfig({
  base: './',
  plugins: [react(), {
    name: 'font-licenses',
    generateBundle() {
      for (const [name, license] of Object.entries(fontLicenses)) {
        this.emitFile({ type: 'asset', fileName: `licenses/${name}`, source: readFileSync(require.resolve(license)) })
      }
    },
  }],
  envDir: false,
  publicDir: false,
  server: {
    host: '127.0.0.1',
    fs: { allow: [websiteDirectory] },
  },
  preview: { host: '127.0.0.1' },
  build: {
    outDir: fileURLToPath(new URL('../build/website', import.meta.url)),
    emptyOutDir: true,
    assetsInlineLimit: 0,
  },
})
