# Colab / Kaggle: isi repo ki training

Training speaking pages10–11 par hi rahegi. CV, teacher, applications, website aur training ka source of truth ek student repo hai. Cloud mein usi repo ka temporary **training-only snapshot** chalega. Model aur results wapas original repo mein aayenge.

## Apne Codex ko ye boliye

> Isi existing student repo mein training/lunar-lander area banao. Workshop ka current AI training demo ZIP download/extract karke uske train.py, cloud_bridge.py, requirements-cloud.txt aur matching Colab/Kaggle notebooks is area mein rakho. Nayi Git repo mat banao. cloud_bridge.py prepare se isi repo ka training-only snapshot ZIP banao. CV, applications, full AGENTS.md, .env ya credentials upload nahi hone chahiye. Mere selected Colab ya Kaggle notebook mein matching .ipynb aur ye snapshot use karwao. Setup, observation aur training chalao; saved model reload karke matched seeds par evaluation aur replay dikhao. Result ZIP download karke cloud_bridge.py restore se isi original repo mein wapas lao. Receipt, actual scores aur next experiment ka reason context/decisions mein save karo.

Agent ke liye local commands, repo root se:

```sh
python training/lunar-lander/cloud_bridge.py prepare --repo .
python training/lunar-lander/cloud_bridge.py restore --repo . --results /path/to/cloud-run-results.zip
```

Prepare output build/training-uploads mein hoga. Sirf3 training source files aur snapshot metadata ZIP mein jaate hain. Original snapshot receipt bhi isi repo ke build area mein rehti hai; restore usi lineage ko check karta hai. Snapshot identity manifest/content se banti hai, isliye Kaggle ke ZIP unpack karne se identity nahi badalti. Run training/lunar-lander/runs mein return hoti hai. Existing run overwrite nahi hota.

## Google Colab

1. Resources se **Colab notebook (.ipynb)** download karo. Colab kholo aur notebook ka upload/import option use karo.
2. Files sidebar se agent ka prepared training snapshot ZIP upload karo. Notebook aur snapshot matching current pack ke hon.
3. Python CPU runtime use karo. Run all chalao. Ek snapshot upload hua ho to notebook path automatically dhoondhegi.
4. Setup pehle Box2D headless render check karega. Phir actual PPO training, matched evaluation aur replay chalega.
5. Final cell result ZIP download karegi. Download block ho to Files/sidebar se displayed result ZIP lo. Runtime close karne se pehle save karo.

## Kaggle

1. Resources se **Kaggle notebook (.ipynb)** download karo. Kaggle notebook editor ke import/upload option se kholo.
2. Prepared training snapshot ZIP ko private notebook input ke roop mein attach karo. Unrelated personal repo files upload nahi chahiye.
3. Account mein internet access available/enabled ho; Python CPU session use karo. Run all chalao. Kaggle ZIP ko unpack kar sakta hai; notebook /kaggle/input mein ZIP ya extracted snapshot.json folder dono dhoondhegi. Training copy /kaggle/working mein banegi.
4. Scores/replays inspect karo. Notebook ke Output/Files area se displayed result ZIP download karo. Notebook version/output save karne ka platform option available ho to use karo.
5. Original repo par Codex se restore aur receipt/model verification karwao.

## Run settings

- Default500,000steps aur10evaluation episodes. Actual step count rollout batch ki wajah se round ho sakta hai.
- Pehla setup smoke test: TRAINING_STEPS=2048, EVALUATION_EPISODES=2. Ye successful landing ka proof nahi.
- GPU, API key ya paid model API required nahi. Runtime resources, internet access aur time limits platform/account par depend karte hain.
- Compatible managed-runtime PyTorch retain hota hai; missing/incompatible ho to CPU setup use hota hai. Actual versions receipt mein recorded hain. Python3.10–3.13 supported setup; verification Python3.12 par hui.
- Snapshot/notebook hashes mismatch hon to matching current pack download karke fresh snapshot banao. New experiment naya output folder use karega.

## Verification boundary

cloud-validation.json exact checks deta hai. Colab ke ZIP auto-discovery aur Kaggle ke extracted read-only input auto-discovery ke saath dono notebooks ke common code cells local Python notebook kernel mein execute hote hain: dependency installation, headless render,2048-step actual training,2matched evaluation episodes, saved-model reload, GIFs, ZIP export aur original repo restore. Hosted Colab/Kaggle upload, account/session permissions aur download UI ko is local test ka result mat samjho; native hosted run separately check hoti hai.

sample/ mein pehle ki actual501,760-step CPU run, saved model,10-seed results aur recorded replay hai. Class mein jo naya run ho, uski apni receipt aur scores dikhao.

[Colab FAQ](https://research.google.com/colaboratory/faq.html) · [Kaggle notebook guide](https://www.kaggle.com/docs/notebooks) · [Gymnasium LunarLander](https://gymnasium.farama.org/environments/box2d/lunar_lander/) · [SB3 PPO](https://stable-baselines3.readthedocs.io/en/master/modules/ppo.html)
