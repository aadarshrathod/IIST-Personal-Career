# Aadarsh Rathod’s portfolio

React and Vite source. Use a normal Windows PowerShell session in this directory with Node.js 20.19+ or 22.12+. Run `npm ci` for a fresh checkout or when the lockfile changes.

```powershell
npm ci
npm run dev -- --host 127.0.0.1 --port 4317 --strictPort
```

Open http://127.0.0.1:4317/ in Chrome and keep PowerShell running. The Codex AppContainer can bind the port while regular Chrome times out on loopback. To serve a production build locally, stop the dev server or use a second terminal.

```powershell
npm run build
npm run preview
```

The preview URL is http://127.0.0.1:4173/. The static output is in `../build/website/`. Vite bundles explicit imports under `src/` and emits notices for the two self-hosted fonts.

## Content and media

- The CV button serves the unchanged PDF Aadarsh supplied as `Aadarsh tech F.pdf` on 14 December 2026. The previous phone-free copy of master CV v0.1 is preserved under `src/assets/`.
- The LunarLander replay files match run `cloud-20261214-083131-d2e21d` byte for byte. `src/lunar-results.json` contains the selected run parameters and returns from the saved receipt. Replay posters use the last frames of the original GIFs. Visitors choose when to play each GIF.
- The SmartSociety screenshots show the actual React UI from commit `297eb96` with synthetic complaint responses. The admin screenshot shows the actual React UI from `9010b2c` with a synthetic browser session and the dashboard’s built-in sample figures. The storefront description comes from the approved CV and the linked e-commerce repository is the backend.
- The portfolio uses the approved GitHub profile and three checked repository URLs. LinkedIn is pending.
- The [source register](../sources/README.md) records the underlying run and project evidence.
