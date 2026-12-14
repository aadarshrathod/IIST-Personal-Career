# Portfolio changes

14 December 2026 (Asia/Calcutta)

## Changes

- Added the user-confirmed phone number, `6265147973`, to Contact as a telephone link. The email and GitHub links remain in Contact.
- Connected the existing Download CV button to the PDF Aadarsh provided, `Aadarsh tech F.pdf`. The source is preserved in `rough/` and the portfolio copy is `website/src/assets/Aadarsh-Rathod-Resume-2026-12-14.pdf`. The file is byte-identical to the repository's preserved original `rough/Aadarsh Tech.pdf`. Master CV v0.1 and its previous phone-free portfolio copy were preserved.
- Added Developer Tools with Git, GitHub, Postman, Axios, Multer, and npm. All six appear in the supplied PDF and the confirmed profile. The original three cards retain their desktop columns, with the new card beneath them. Mobile keeps the single-column layout.
- Preserved the hero, project sections, colors, typography, and animations. Website source changes are in `website/src/main.jsx` and `website/src/styles.css`. The PDF exception in `.gitignore` applies only to the named portfolio asset.

## Actual verification

| Check | Observed result |
| --- | --- |
| Windows host and normal Chrome | The existing Vite process served the app and PDF from `127.0.0.1:4317` with HTTP 200. The regular Windows Chrome tab reloaded and showed the new CV target, Developer Tools, and telephone link. |
| Chrome desktop, 1440 × 1000 | The developer tools and contact details rendered without horizontal overflow. The phone link resolved to `tel:6265147973` and the email and GitHub targets matched the profile. The actual CV download matched the supplied PDF hash. |
| Chrome mobile emulation, 390 × 844 and 320 × 720 | The cards stacked in one column, contact details and navigation were usable, and neither viewport had horizontal overflow. The actual CV download matched the supplied PDF hash at both sizes. |
| Project and motion regression | All four existing project headings still rendered. The desktop hero animation ran with normal motion preference. Reduced-motion emulation disabled it, and the project replay GIFs stayed paused by default. |
| PDF and production build | The supplied one-page PDF rendered cleanly and retained its email and GitHub links. `npm run build --prefix website` completed. The supplied PDF is the sole PDF in the production output, and the old master and phone-free copy passed hash checks. |

The browser checks reported zero page or HTTP errors. The downloaded filename was `Aadarsh-Rathod-Resume.pdf`. The SHA-256 of the supplied, archived, bundled, and downloaded PDF was `e85bf6c3bd0fdf88bb808764e535fad6005489fa0390262b9609a7200aa8cec8`.

## Local access

[Open the local portfolio](http://127.0.0.1:4317/). The Windows host server and the regular Chrome tab were left open. The work stayed local, with no Git commit, push, or Cloudflare deployment.

## Hero portrait and copy

14 December 2026 (Asia/Calcutta)

- Replaced the hero description with Aadarsh's supplied MERN and AI introduction. Placed the supplied AI learning line directly beneath it in a smaller type size.
- Added the **OPEN FOR WORK** badge alongside the existing role label. The previous hero had no availability badge.
- Used Aadarsh's supplied WhatsApp JPEG as the primary hero visual. A compact frame, subtle electric-blue glow, and the existing blueprint grid and orbit surround it. The portrait sits to the right of the copy on desktop and below it on phones. The CSS crop keeps the portrait centered while preserving the original JPEG bytes.
- The hero changes are in `website/src/main.jsx` and `website/src/styles.css`. The portrait is stored at `website/src/assets/aadarsh-rathod-portrait.jpeg`. The project sections, contact details, and resume link are unchanged.

The local Windows host served the updated page for Chrome 158 checks at 1440 × 1000, 768 × 1024, 390 × 844, and 320 × 720. Each check confirmed the exact supplied copy, status badge, original photo bytes, portrait placement, and all four project headings, with no horizontal overflow or page errors. Reduced-motion emulation disabled the hero background animation. The production build passed. Changes remained local.

## Portrait replacement

14 December 2026 (Asia/Calcutta)

- Replaced the hero image source with the supplied `Professional Portrait on Navy Gradient.png`. Copied the PNG byte for byte to `website/src/assets/aadarsh-rathod-portrait.png`. The previous JPEG remains in the source folder.
- Kept the display frame, image positioning rules, electric-blue border, glow, and animations. Website code changes were limited to the portrait import and the new image's intrinsic dimensions.
- Compared before and after in Windows Chrome 158 at 1440 × 1000, 390 × 844, and 320 × 720. Frame measurements, image positioning, border, glow, page copy, and animation matched at each size. The new photo rendered without browser errors or horizontal overflow.
- The production build passed. The browser response and the bundled image both matched the supplied PNG's SHA-256 `489b368d63523d2a7e6782b5afca1de62f89237029e0348b2cb9066f88e7bfbe`.
