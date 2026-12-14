# Current State

Last updated: 2026-12-14 (Asia/Calcutta)

## SmartSociety portfolio evidence review

- The live portfolio's SmartSociety card matched the Day 2 complaint results and Aadarsh's implementation commit. Both synthetic screenshots rendered, and the browser opened the public GitHub repository from the card.
- Model research is complete at the browser-screening stage. GPT-6 Luna is the approved first API pilot candidate. The local card now records completed research and planned complaint AI integration. The local build and browser check passed. [Verification and known limits](../portfolio/changes.md#smartsociety-evidence-and-live-link-check)
- The local copy is ready for review. Any publication or SmartSociety integration remains a separate authorized task.

## Approved Cloudflare Pages production release

- Aadarsh approved the named Cloudflare account, new Free Pages project `aadarsh-portfolio`, exact hostname `aadarsh-portfolio.pages.dev`, and manifest beginning `437e95e8cb74`. His approval covered the phone number in both Contact and the downloadable resume.
- Wrangler created the confirmed Pages project. The dashboard published the audited ZIP after the Wrangler upload stopped at an OAuth session error. Cloudflare reports success for production deployment `8a24dcdf-fe4a-42e0-8423-748c6a8cb463`.
- The [public portfolio](https://aadarsh-portfolio.pages.dev/) passed Chrome desktop and mobile checks. All 18 files matched the approved release manifest over HTTPS. [Deployment record and manual commands](../deployment.md)
- No paid plan, custom domain, Git connection, Git commit or push, job application, or additional training was part of this deployment.

## Portfolio portrait replacement

- Aadarsh supplied `Professional Portrait on Navy Gradient.png` to replace only the hero image. The website uses the exact attached PNG and preserves the frame, border, glow, layout, and animations. The previous JPEG remains on disk.
- The production build passed. Windows Chrome before-and-after comparisons passed at 1440 × 1000, 390 × 844, and 320 × 720. [Change record](../portfolio/changes.md#portrait-replacement)
- The update stayed local. No training, application, external profile edit, Git commit or push, or deployment took place.

## Portfolio hero update

- Aadarsh provided the hero introduction, supporting line, **OPEN FOR WORK** status, and the portrait JPEG. The portrait is now the primary visual, surrounded by the original blueprint background accents.
- The Vite production build passed. The Windows-host page passed Chrome layout checks at 1440 × 1000, 768 × 1024, 390 × 844, and 320 × 720. The project sections, contact details, and resume link were preserved. [Changes and checks](../portfolio/changes.md)
- The hero update stayed local. No external account changes, deployment, Git commit or push, applications, or additional training took place.

## Portfolio Contact, CV, and skills update

- Aadarsh confirmed the phone number for the local portfolio Contact section and supplied `Aadarsh tech F.pdf` for the existing CV button. This named attachment matches the preserved original resume by SHA-256. Master v0.1 and its previous phone-free portfolio copy were preserved.
- Developer Tools now uses the six items supported by the supplied resume and confirmed profile. The site reuses the previous layout, project sections and motion behavior.
- The production build passed. Chrome passed checks at 1440 × 1000, 390 × 844, and 320 × 720, including the contact links and hash verification of the downloaded PDF. Normal Windows Chrome showed the updated page. The host Vite server was left running at `http://127.0.0.1:4317/`. [Changes and test results](../portfolio/changes.md)
- Work stayed local. No Git commit, push, Cloudflare deployment, external account change, or additional training was performed.

## Windows Chrome startup

- When the browser issue was reported, neither port 4317 nor the previous preview port 4173 had a listening server. Node.js 24.18.1, npm 12.0.2, and the locked portfolio dependencies were present.
- Vite started in Codex with an AppContainer token and appeared as listening on 127.0.0.1:4317 from the Windows host. The host HTTP request timed out. npm registry access returned ENOTFOUND inside AppContainer and returned PONG on the Windows host.
- Stopped the sandbox test process and started Vite 7.3.8 as a detached Windows host process bound to 127.0.0.1:4317. The host returned HTTP 200 and the existing Windows Chrome window rendered the portfolio at that URL. The development server and verified Chrome tab were left open.
- The fix was the process launch environment. Website source, dependencies, and Windows network settings were preserved. No deployment, external repository change, or additional training was performed.

## Portfolio build and verification

- Aadarsh approved the public profile shortlist, the phone-free master CV v0.1 copy, and then the verified project claims, links, and synthetic-data screenshots after read-only inspection.
- The React/Vite source is in `website/` and the production output is in `build/website/`. The page uses the saved design reference and includes the profile, internship, technical skills, contact, and approved CV download.
- SmartSociety is shown as a complaint-management MVP. The e-commerce storefront is CV-sourced, and the verified GitHub projects provide evidence for the backend and admin frontend. The admin screenshots use sample figures.
- The LunarLander project displays the saved cloud metrics, seed-by-seed results, and both original GIF replays. Workshop code is credited to IIST and Aadarsh is credited for the Colab run and result bundle.
- Chrome 158 passed desktop at 1440×1000 and mobile at 390×844 and 320×720. Local navigation, screenshots, both replays, the evaluation table, the actual CV download, and reduced-motion behavior passed. Four public GitHub links returned HTTP 200 in Chrome. The local Vite development page also rendered.
- The build audit matched all 17 expected files, all 30 published returns, both GIF hashes, and the phone-free PDF. Private job, study, and CV files, raw model/training artifacts, and secret files were outside the build.
- Portfolio work stayed local. No changes were made to external accounts, profiles, inspected repositories, Git history, or deployment. No jobs were applied for and no LunarLander training was started.

## Confirmed in this session

- Name: Aadarsh Rathod.
- This is the personal learning and career repository.
- The preserved resume is `rough/Aadarsh Tech.pdf`; it is one page and visually readable.
- IIST Module 08 and Module 09 theory are complete.
- Module 10 setup is recorded; this session also imported and verified a completed cloud LunarLander run after Aadarsh explicitly changed the scope.
- Primary career direction: MERN Stack / Full Stack Development with AI integration.
- Immediate priority: Full Stack Developer or MERN Stack Developer job; no job search/application is authorized yet.
- Long-term goal: become an AI-powered Full Stack Developer through Machine Learning, Deep Learning, Generative AI, RAG, AI Agents, and Python.
- Aadarsh confirms knowledge of React.js, Node.js, Express.js, MongoDB, REST APIs, JWT, and Razorpay; depth is not yet assessed.
- B.Tech in Artificial Intelligence and Data Science completed in July 2026 from Chameli Devi Group of Institutions, Indore; CGPA 6.9.
- Graduate year: 2026. Availability: immediate joining.
- Location preference: Indore primary; open to relocating to Pune or other suitable IT cities for a good career opportunity.
- Comfortable work modes: remote, hybrid, and work-from-office.
- Approved professional-use details: GitHub account URL, professional email, and Indore location.
- Aadarsh approved the mobile number for CVs, job applications, and the local portfolio Contact section. Public website publication requires separate approval.
- Residential address, private documents, and other sensitive information must not be published.
- Existing resume embedded-link check found email and GitHub only; no LinkedIn hyperlink was present.
- LinkedIn remains pending by Aadarsh's choice and is omitted from the private CV v0.1 draft.
- Private CV v0.1 content, YAML record, and LaTeX source were created from the confirmed profile and existing resume.
- Same-version PDF was compiled at `cv/versions/v0.1/build/Aadarsh-Rathod-CV-v0.1.pdf` with Tectonic 0.17.0+20260731.
- PDF verification passed: one Letter-size page, rendered layout reviewed, project line traced to source line 56, and email/GitHub links verified.
- Direct MiKTeX/pdflatex remains blocked by Windows API error 5 while reading its registry-backed Core/Setup/MPM configuration; no administrator mode or system-security change was used.
- Public-profile changes require Aadarsh's approval; project links must be verified before use.
- Actual LunarLander training is a Module 11 activity. This session did not train locally; it restored and verified Aadarsh's completed cloud result.
- On 2026-12-14, the official IIST LunarLander demo ZIP was downloaded and preserved under `training/lunar-lander/source/`; all requested source files and the matching Colab notebook were present.
- `training/lunar-lander/` now contains the working `train.py`, `cloud_bridge.py`, `requirements-cloud.txt`, `README-CLOUD.md`, matching Colab notebook, validation metadata, and the preserved raw archive/extraction.
- A training-only snapshot was prepared at `training/lunar-lander/output/training-snapshot.zip`. Its manifest contains only `train.py`, `cloud_bridge.py`, `requirements-cloud.txt`, and metadata; personal profile, CV, private documents, `AGENTS.md`, and secrets were excluded.
- Notebook/source hashes match: `train.py` `706EB4E5...F7150A`, `cloud_bridge.py` `9E55F932...F54A1`, and Colab notebook `EB1C566C...87DE7D`. Full hashes are in `training/lunar-lander/output/setup-verification.json`.
- Repository-local Python 3.12.8 setup installed Gymnasium 1.4.0, Box2D 2.3.10, Stable-Baselines3 2.9.2, Torch 2.15.0+cpu, NumPy 2.5.5, Pillow 13.0.0, SWIG 4.5.1, and pygame-ce 2.5.8.
- Headless `LunarLander-v3` render verification passed with `rgb_array` output shape `(400, 600, 3)`.
- Seed `10000` initial observation was retrieved from the actual environment and explained in Hinglish at `training/lunar-lander/output/observation-seed-10000.md`.
- Aadarsh reported that the model was successfully trained in Google Colab and supplied the result ZIP. The preserved receipt independently records a completed CPU/Linux run; the receipt does not encode the hosted provider name.
- `cloud_bridge.py restore` succeeded without overwriting an existing run and restored `training/lunar-lander/runs/cloud-20261214-083131-d2e21d/`, including `cloud-lineage.json`.
- Result lineage is tied to snapshot `477715ed3e32a308a3637baee666bd08800b1c99979ce216bf47b11d88c2de7e`; the restored `train-source.py`, working `train.py`, and snapshot registry all match SHA-256 `706EB4E5BE525B67F0DFD2C86DA2DA546645B1C00A4FFC172E6CFDFAABF7150A`. The working `cloud_bridge.py` matches `9E55F9324623AF860CFEDD9B7A00830A0441D28F01366B80B873927F250F54A1`.
- The cloud receipt records PPO on `LunarLander-v3`, training seed `42`, requested `500,000` steps, actual `501,760` steps, 10 evaluation seeds (`10000`–`10009`), random mean `-187.2260`, starting-policy mean `-698.4163`, and trained mean `221.4895`.
- Both saved models reload successfully with Stable-Baselines3: `starting_model.zip` reports `0` timesteps and `model.zip` reports `501,760` timesteps. The restored model and starting model hashes are recorded in the result manifest.
- The restored `random.gif` and `trained.gif` are readable 450x300 GIFs with 23 and 168 frames respectively. Their presence/readability was verified; no claim is made that every episode lands successfully.
- A local Windows re-evaluation of the reloaded final model was also run without training. It was not bit-exact with the cloud receipt (maximum return difference about `0.906`, with a few episode lengths differing), so the cloud receipt remains the recorded cloud result and the local run is recorded only as a platform-dependent reload check.
- SmartSociety remains a separate project repository. Approved portfolio evidence covers its current complaint-management MVP.
- There is no standing approval for job applications, public-profile changes, subsequent deployments, or GitHub pushes. The specific production release approved above is complete.

## Completed setup

- Added repository rules in `AGENTS.md`.
- Added a short repository entry point in `README.md`.
- Added Markdown, JSON, and YAML versions of the confirmed profile under `profile/`.
- Added source and CV workflow notes.
- Added initial wiki, intent, decision, learner, and session records.

## Not done

- No external account was opened or changed.
- No SmartSociety file or repository was modified. The portfolio review read the approved evidence.
- The original CV source was not overwritten; no final PDF was compiled, exported, uploaded, or published.
- A private CV v0.1 source draft was created; its PDF build remains blocked by local MiKTeX configuration.
- The compiled v0.1 PDF is available through the Tectonic fallback; MiKTeX remains a separate local configuration issue.
- JD-001 was saved with original URL pending; fit assessment and requirement gaps were recorded.
- Private JD-tailored CV v0.2 was created and linked to JD-001, profile/confirmed-profile.json, and master CV v0.1.
- v0.2 PDF was compiled with Tectonic and visually/link verified; no application was submitted.
- No local LunarLander training or retraining was run.
- The native Colab upload/run UI was not independently re-run in this session; the supplied result bundle and receipt were restored and verified. No personal repository files or secrets were uploaded by this workflow.
- The existing root `.git` repository was preserved; no nested Git repository was created, and no commit or push was made.

## Next task

Review the local SmartSociety wording when Aadarsh requests a portfolio release.
