# Current State

Last updated: 2026-12-14 (Asia/Calcutta)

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
- Mobile number is restricted to CVs and job applications; it must not be published on public websites.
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
- SmartSociety is a separate GitHub repository for an AI-powered Society Management System and is out of scope.
- No job application, public-profile change, deployment, or GitHub push is approved.

## Completed setup

- Added repository rules in `AGENTS.md`.
- Added a short repository entry point in `README.md`.
- Added Markdown, JSON, and YAML versions of the confirmed profile under `profile/`.
- Added source and CV workflow notes.
- Added initial wiki, intent, decision, learner, and session records.

## Not done

- No external account was opened or changed.
- No SmartSociety file or repository was touched.
- The original CV source was not overwritten; no final PDF was compiled, exported, uploaded, or published.
- A private CV v0.1 source draft was created; its PDF build remains blocked by local MiKTeX configuration.
- The compiled v0.1 PDF is available through the Tectonic fallback; MiKTeX remains a separate local configuration issue.
- JD-001 was saved with original URL pending; fit assessment and requirement gaps were recorded.
- Private JD-tailored CV v0.2 was created and linked to JD-001, profile/confirmed-profile.json, and master CV v0.1.
- v0.2 PDF was compiled with Tectonic and visually/link verified; no application was submitted.
- No local LunarLander training or retraining was run.
- The native Colab upload/run UI was not independently re-run in this session; the supplied result bundle and receipt were restored and verified. No personal repository files or secrets were uploaded by this workflow.
- The existing root `.git` repository was preserved; no nested Git repository was created, and no commit or push was made.

## Next question - ask only this one

What was Aadarsh's actual contribution to SmartSociety, and what is allowed to be stated publicly?

Do not ask the other open questions until Aadarsh answers this one.
