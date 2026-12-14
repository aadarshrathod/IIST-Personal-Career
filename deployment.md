# Portfolio deployment

14 December 2026 (Asia/Calcutta)

## Production

- Public URL: [aadarsh-portfolio.pages.dev](https://aadarsh-portfolio.pages.dev/)
- Cloudflare Pages project `aadarsh-portfolio` in Aadarshrathod04@gmail.com’s Account, ID ending `7823). Free static Direct Upload with the production branch label `main`.
- Successful deployment ID `8a24dcdf-fe4a-42e0-8423-748c6a8cb463`. [Deployment-specific URL](https://8a24dcdf.aadarsh-portfolio.pages.dev/)
- Aadarsh approved this exact project, hostname, and release, including the portrait, public Contact number, and the same number in the downloadable resume.

## Published build

- App version `1.0.0`, built with Vite `7.3.8` under Node.js `24.18.1`.
- Static output directory `build/website/` with 18 files totaling 2,704,684 bytes.
- SHA-256 of the local file manifest `437e95e8cb7421f8c2849b918217721957668d49b06e9085e348226bd23b6677`. The manifest is stored outside the upload directory at `build/deployment-qa/release-manifest.json`.
- The audit matched the portrait, project screenshots, two LunarLander GIFs, and supplied resume to the website assets. The upload contained only `index.html`, bundled assets, and font licenses.
- SHA-256 of the dashboard upload ZIP `48904f009dc032b9fc13472441b0bea708790d358fa1ce9d53622ecce0fe131f`. The 18 files were stored at the root of the ZIP with their relative paths. The ZIP is at `build/deployment-qa/approved-portfolio-437e95e8cb74.zip` locally.

## Commands run

```powershell
npm run build --prefix website
npm exec --yes --package=wrangler@4.173.1 -- wrangler --version
npm exec --yes --package=wrangler@4.173.1 -- wrangler login --scopes account:read user:read pages:write
npm exec --yes --package=wrangler@4.173.1 -- wrangler whoami --json
npm exec --yes --package=wrangler@4.173.1 -- wrangler pages project list --json
python build/deployment-qa/audit-build.py
npm exec --yes --package=wrangler@4.173.1 -- wrangler pages project create aadarsh-portfolio --production-branch=main --force
```

`npm run build` compiled the React site locally. Wrangler verified the login and listed the account’s Pages projects. The audit checked the upload directory against the asset list and recorded every file’s checksum. The create command reserved the Pages project and hostname. The first create attempt delegated to Workers and stopped before any upload. The one-time `--force` flag kept project creation on Pages. [Wrangler’s delegation change](https://github.com/cloudflare/workers-sdk/pull/15004)

The Wrangler upload command below stopped when its OAuth session became unavailable.

```powershell
npm exec --yes --package=wrangler@4.173.1 -- wrangler pages deploy "<absolute path to build/website>" --project-name=aadarsh-portfolio --branch=main
```

The successful upload used the Cloudflare dashboard under **aadarsh-portfolio → Create deployment**. The browser selected the verified ZIP. Cloudflare reported **18/18 files uploaded**, then **Deploy site** published the release to the production hostname. This used the existing signed-in dashboard session. [Cloudflare Direct Upload](https://developers.cloudflare.com/pages/get-started/direct-upload/)

## Live checks

| Check | Result |
| --- | --- |
| Public page and assets | Windows Chrome opened the confirmed HTTPS URL. Independently fetched all 18 live files and confirmed every SHA-256 matched the approved manifest. |
| Desktop and mobile layout | Chrome 158 passed at 1440 × 1000, 390 × 844, and 320 × 720 with no horizontal overflow or page errors. The profile photo decoded and matched the supplied PNG. |
| Motion | The desktop blueprint animation ran. Reduced-motion emulation disabled it. The two LunarLander GIFs stayed paused initially and both play/stop controls worked. Served GIF hashes matched the originals. |
| Contact and project links | Contact showed the approved phone and email with the correct `tel:` and `mailto:` targets. The GitHub profile and all three project repositories returned HTTP 200. |
| Resume | The existing button downloaded `Aadarsh-Rathod-Resume.pdf` on all three viewports. The file hash matched the approved supplied PDF. |

## Manual updates

Run the build from the repo root. Review and approve the contents of `build/website/` before each release. Use Wrangler with a valid login or open **Create deployment** on the existing project and upload a ZIP containing only the approved output files.

```powershell
npm run build --prefix website
$buildPath = (Resolve-Path 'build/website').Path
$scratch = Join-Path ([System.IO.Path]::GetTempPath()) ("portfolio-pages-" + [guid]::NewGuid())
New-Item -ItemType Directory -Path $scratch | Out-Null
$previousAccount = $env:CLOUDFLARE_ACCOUNT_ID
Push-Location $scratch
try {
    $env:CLOUDFLARE_ACCOUNT_ID = 'ea4dc704712e85894c2edcd4af9b7823'
    npm exec --yes --package=wrangler@4.173.1 -- wrangler whoami
    npm exec --yes --package=wrangler@4.173.1 -- wrangler pages deploy $buildPath --project-name=aadarsh-portfolio --branch=main
} finally {
    $env:CLOUDFLARE_ACCOUNT_ID = $previousAccount
    Pop-Location
}
```

The deploy command uploads the files from `$buildPath` and publishes them to the existing project. `--project-name` selects the Cloudflare project and `--branch=main` selects its production release. Running from a temporary directory keeps Wrangler away from repository metadata and local Functions directories. If Wrangler needs sign-in, run the login command above before deploying. Creating the project is a one-time step. [Wrangler Pages commands](https://developers.cloudflare.com/workers/wrangler/commands/pages/)

## Limits and scope

- Uses the Cloudflare-provided HTTPS hostname and manual static uploads. No paid plan, custom domain, Git provider connection, or Cloudflare Functions were used.
- Mobile checks were performed in Chrome emulation. Contact links were checked without sending email or placing a call.
- No private repository data, study notes, secret files, other CV versions, or raw training artifacts were uploaded. No unrelated Cloudflare services were changed and no Git commit or push was made.
