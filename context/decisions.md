# Decisions

Last updated: 2026-12-14 (Asia/Calcutta)

## 2026-12-12 - Module 10 scope

- The current task is limited to personal-career repository setup and confirmed profile setup.
- The preserved resume is the initial profile source.
- Module 08 and Module 09 theory are recorded as complete.
- Module 11 is the phase for actual LunarLander training; it is deferred.
- SmartSociety is a separate repository and must not be modified.
- External actions remain approval-gated: applications, public profile changes, deployment, and GitHub push.
- This folder has no `.git` directory, so no local Git initialization, commit, or push was performed.

## 2026-12-12 - Career direction confirmed

- Primary direction is MERN Stack / Full Stack Development with AI integration.
- Immediate priority is a Full Stack Developer or MERN Stack Developer job.
- Longer-term capability goal is AI-powered full-stack development through Machine Learning, Deep Learning, Generative AI, RAG, AI Agents, and Python.
- React.js, Node.js, Express.js, MongoDB, REST APIs, JWT, and Razorpay are user-confirmed knowledge areas; depth remains to be assessed.
- This goal statement does not authorize job searching, applications, public-profile changes, or outreach.

## 2026-12-12 - Education and availability confirmed

- B.Tech in Artificial Intelligence and Data Science was completed in July 2026 at Chameli Devi Group of Institutions, Indore.
- CGPA is 6.9.
- Aadarsh is a 2026 graduate and available for immediate joining.
- Preferred location/work mode is still open and must be asked separately.

## 2026-12-12 - Location preference confirmed

- Primary location preference is Indore.
- Aadarsh is open to relocating to Pune or other suitable IT cities for a good career opportunity.
- Comfortable work modes are remote, hybrid, and work-from-office.
- Immediate joining availability remains confirmed.

## 2026-12-12 - Professional-use details approved

- GitHub account URL `https://github.com/aadarshrathod` is approved for professional use.
- The professional email and Indore, Madhya Pradesh, India location are approved for CV/professional profile use.
- The mobile number may be taken from the resume for CVs and job applications only; it must not be published on public websites.
- Residential address, private documents, and other sensitive information must not be published.
- Project links must be verified before use, and any public-profile change requires approval.
- Read-only verification of the current resume's embedded links found the email and GitHub URL, but no LinkedIn hyperlink.

## 2026-12-12 - LinkedIn held pending

- LinkedIn remains pending by Aadarsh's choice.
- It is omitted from CV v0.1 and no LinkedIn URL will be guessed or published.

## 2026-12-12 - Private CV v0.1 source setup

- Created a private source-backed CV content snapshot, YAML record, and LaTeX source using the confirmed profile and preserved resume.
- Omitted LinkedIn, unverified project links, SmartSociety, residential address, private documents, and other sensitive data.
- LaTeX PDF compilation was attempted but blocked by MiKTeX access-denied errors during fresh user-configuration setup.
- No PDF was presented as final, and no external sharing or application use is authorized.

## 2026-12-12 - CV v0.1 compiled and verified

- Kept the same v0.1 LaTeX source and compiled `build/Aadarsh-Rathod-CV-v0.1.pdf` with Tectonic 0.17.0+20260731 because direct MiKTeX/pdflatex format generation remains blocked.
- Verified one Letter-size page, spacing, page breaks, absence of clipping/overlap, the E-Commerce project line, and two embedded links: the approved email and GitHub URL.
- Original resume SHA-256 remains E85BF6C3BD0FDF88BB808764E535FAD6005489FA0390262B9609A7200AA8CEC8; it was not modified.
- MiKTeX next step, if direct pdflatex is required: complete a user-scoped MiKTeX setup or use a permitted local Tectonic bundle/cache; administrator mode is not required for the Tectonic result and was not used.

## 2026-12-12 - JD-001 and CV v0.2

- Saved the user-provided MERN / Full Stack Developer JD as JD-001 with original URL pending.
- Created an evidence-based fit assessment. Core MERN, REST/backend, frontend integration, JWT/protected routes, reusable React components, and Postman testing are supported.
- Recorded gaps for jQuery, database performance, schema/documentation, unit testing, and Agile/Scrum/methodology evidence.
- Created v0.2 as a tailored private draft while preserving master v0.1.
- Compiled and verified v0.2 with Tectonic. No unsupported skills, project links, LinkedIn URL, SmartSociety claim, or application action was added.

## 2026-12-14 - LunarLander setup-only verification

- The official IIST training ZIP was preserved in the existing repository; no new Git repository was created and SmartSociety remained untouched.
- The working training area uses the matching `train.py`, `cloud_bridge.py`, `requirements-cloud.txt`, `README-CLOUD.md`, and `IIST-LunarLander-Colab.ipynb`. The notebook metadata hashes match the working source files.
- `cloud_bridge.py prepare` created `training/lunar-lander/output/training-snapshot.zip`. The snapshot contains only the three training source files plus `snapshot.json`; profile, CV, private documents, full `AGENTS.md`, and secrets are excluded by design.
- Local setup and the headless Box2D render smoke check passed. Seed `10000` initial observation was retrieved from the actual `LunarLander-v3` environment and recorded.
- Hosted Colab setup remains pending because the native file-picker `Open` action could not be completed through automation. This is not recorded as a successful hosted run.
- Actual training, model generation, evaluation, replay, results restore, commit, and push were not performed.

## 2026-12-14 - LunarLander cloud result restored and verified

- Aadarsh explicitly changed the scope for this session by confirming that a Google Colab LunarLander run had completed and asking for its result ZIP to be restored. No local training or retraining was authorized or performed.
- `training/lunar-lander/output/cloud-20261214-083131-d2e21d-results.zip` was restored with the existing `cloud_bridge.py` workflow to `training/lunar-lander/runs/cloud-20261214-083131-d2e21d/`. The bridge rejected neither lineage nor identity, and the unique run was not overwritten.
- Snapshot lineage `477715ed3e32a308a3637baee666bd08800b1c99979ce216bf47b11d88c2de7e` and source hash `706EB4E5BE525B67F0DFD2C86DA2DA546645B1C00A4FFC172E6CFDFAABF7150A` were verified. Restored `train-source.py`, working `train.py`, and the snapshot registry agree; working `cloud_bridge.py` is `9E55F9324623AF860CFEDD9B7A00830A0441D28F01366B80B873927F250F54A1`.
- The cloud receipt records `500,000` requested and `501,760` actual PPO steps, CPU device, training seed `42`, ten matched evaluation seeds, random mean `-187.2260`, starting-policy mean `-698.4163`, and trained mean `221.4895`.
- Full cloud receipt rewards by seed (`random / starting-policy / trained`) are: `10000: -121.6825 / -579.4799 / 217.3479`; `10001: -400.7964 / -572.5347 / 235.7705`; `10002: -153.7578 / -577.5503 / 260.3997`; `10003: -108.1321 / -914.3061 / 192.0061`; `10004: -107.5973 / -813.7897 / 215.9527`; `10005: -118.9565 / -761.4957 / 204.1165`; `10006: -262.9550 / -611.9961 / 208.4606`; `10007: -192.5729 / -674.0176 / 235.7201`; `10008: -149.4557 / -883.9387 / 203.0039`; `10009: -256.3540 / -595.0546 / 242.1165`.
- `starting_model.zip` and `model.zip` both reload successfully; their recorded timestep counts are `0` and `501,760`. `training.csv` is present with 1,306 logged rows and a last logged step of `501,040`.
- `random.gif` and `trained.gif` were verified as readable 450x300 GIFs with 23 and 168 frames. This verifies replay artifacts, not universal successful landing.
- A local Windows evaluation of the reloaded model was intentionally not treated as a cloud-result replacement because it differed slightly from the Linux receipt (maximum return difference about `0.906`, and a few episode lengths differed). The cloud receipt remains authoritative for the recorded cloud run.
- No next experiment was selected; the reason is that this session was limited to result restoration and verification, and Aadarsh explicitly said not to retrain.
- No public profile, external account, deployment, application, SmartSociety repository, commit, or push was changed.
