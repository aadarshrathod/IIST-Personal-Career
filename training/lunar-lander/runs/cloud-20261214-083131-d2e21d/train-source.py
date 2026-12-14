"""Real CPU PPO training, matched evaluation, saved weights and replay GIFs."""
from __future__ import annotations

import argparse
import csv
from datetime import datetime, timezone
import hashlib
from importlib.metadata import version
import json
import os
from pathlib import Path
import platform
import statistics
import time

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import gymnasium as gym
import numpy as np
from PIL import Image
import torch
from stable_baselines3 import PPO
from stable_baselines3.common.callbacks import BaseCallback
from stable_baselines3.common.env_util import make_vec_env

ENV_ID = "LunarLander-v3"


def rollout(model: PPO | None, seed: int, capture: bool = False):
    env = gym.make(ENV_ID, render_mode="rgb_array" if capture else None)
    frames = []
    total, steps = 0.0, 0
    try:
        obs, _ = env.reset(seed=seed)
        env.action_space.seed(seed + 200_000)
        while True:
            if capture and steps % 3 == 0:
                frame = Image.fromarray(env.render()).resize((450, 300), Image.Resampling.BILINEAR)
                frames.append(frame.quantize(colors=64))
            action = env.action_space.sample() if model is None else int(model.predict(obs, deterministic=True)[0])
            obs, reward, terminated, truncated, _ = env.step(action)
            total += float(reward)
            steps += 1
            if terminated or truncated:
                break
        if capture:
            frames.append(Image.fromarray(env.render()).resize((450, 300)).quantize(colors=64))
        return {"seed": seed, "return": total, "steps": steps,
                "terminated": bool(terminated), "truncated": bool(truncated)}, frames
    finally:
        env.close()


def evaluate(model: PPO | None, seeds: list[int]):
    return [rollout(model, seed)[0] for seed in seeds]


def save_replay(model: PPO | None, seed: int, path: Path):
    result, frames = rollout(model, seed, capture=True)
    frames[0].save(path, save_all=True, append_images=frames[1:], duration=60, loop=0)
    return result


class TrainingLog(BaseCallback):
    def __init__(self, out: Path):
        super().__init__()
        self.out, self.next_log = out, 0
        self.recent = []

    def _on_training_start(self):
        self.file = (self.out / "training.csv").open("w", newline="")
        self.writer = csv.writer(self.file)
        self.writer.writerow(["training_step", "episode_return", "episode_length"])
        self.next_log = self.num_timesteps + 25_000

    def _on_step(self):
        for info in self.locals.get("infos", []):
            if "episode" in info:
                row = info["episode"]
                self.writer.writerow([self.num_timesteps, row["r"], row["l"]])
                self.recent.append(float(row["r"]))
                self.recent = self.recent[-20:]
        if self.num_timesteps >= self.next_log:
            self.file.flush()
            mean = statistics.mean(self.recent) if self.recent else None
            print(f"Training steps: {self.num_timesteps}; recent episode mean: {mean}", flush=True)
            self.model.save(self.out / "checkpoint")
            self.next_log += 25_000
        return True

    def _on_training_end(self):
        self.file.close()


def write_report(out: Path, receipt: dict):
    random_rows, trained_rows = receipt["random"], receipt["trained"]
    rows = "".join(f"<tr><td>{a['seed']}</td><td>{a['return']:.1f}</td><td>{b['return']:.1f}</td></tr>"
                   for a, b in zip(random_rows, trained_rows))
    before, after = receipt["random_mean"], receipt["trained_mean"]
    text = f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>LunarLander: actual training run</title>
<style>body{{font:18px/1.6 system-ui;background:#f4f1e8;color:#171919;max-width:1100px;margin:32px auto;padding:20px}}
h1{{font-size:clamp(30px,5vw,52px);line-height:1.1}}.replays{{display:grid;grid-template-columns:1fr 1fr;gap:24px}}img{{width:100%}}
table{{border-collapse:collapse;width:100%}}td,th{{padding:8px;text-align:left}}.score{{font-size:24px;font-weight:700}}a{{color:inherit}}
@media(max-width:650px){{.replays{{grid-template-columns:1fr}}}}</style>
<h1>Moon par lander utarna seekho.</h1><p>Actual PPO training run. {receipt['training_steps_this_run']:,} new steps on CPU.</p>
<p class="score">Matched-seed average return: random {before:.1f}, trained {after:.1f}.</p>
<div class="replays"><section><h2>Bina training: random</h2><img src="random.gif" alt="Random-policy LunarLander replay"></section>
<section><h2>Training ke baad: PPO</h2><img src="trained.gif" alt="Trained PPO LunarLander replay"></section></div>
<p>Dono replays first evaluation seed {receipt['evaluation_seeds'][0]} ke hain. Best episode choose nahi kiya.
One run simulation demo hai; har landing successful hona ya dusre seeds par same score aana guaranteed nahi.</p>
<table><thead><tr><th>Evaluation seed</th><th>Random return</th><th>Trained return</th></tr></thead><tbody>{rows}</tbody></table>
<p>Starting PPO policy mean: {receipt['untrained_mean']:.1f}. The random baseline and the policy at the start of this run are separate comparisons.</p>
<p><a href="receipt.json">Versions, seed, actual steps aur full result</a> · <a href="training.csv">Training episodes CSV</a></p>
<p>This is a toy lander simulation, not a physical rover or a real lunar mission.</p></html>"""
    (out / "index.html").write_text(text)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--steps", type=int, default=50_000, help="New training steps; rollouts may round upward")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--episodes", type=int, default=10)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--resume", type=Path, help="Continue your own saved PPO checkpoint into a new output folder")
    args = parser.parse_args()
    if args.steps < 1 or not 1 <= args.episodes <= 100:
        parser.error("steps must be positive; episodes must be between 1 and 100")
    torch.set_num_threads(1)
    out = args.out or Path("runs") / datetime.now().strftime("%Y%m%d-%H%M%S")
    out.mkdir(parents=True, exist_ok=False)
    (out / "train-source.py").write_bytes(Path(__file__).read_bytes())
    seeds = list(range(10_000, 10_000 + args.episodes))
    start = time.monotonic()
    train_env = make_vec_env(ENV_ID, n_envs=4, seed=args.seed)
    try:
        if args.resume:
            model = PPO.load(args.resume, env=train_env, device="cpu")
            model.set_random_seed(args.seed)
        else:
            model = PPO("MlpPolicy", train_env, device="cpu", seed=args.seed, n_steps=512,
                        batch_size=64, n_epochs=4, gamma=0.999, gae_lambda=0.98,
                        ent_coef=0.01, learning_rate=3e-4, policy_kwargs={"net_arch": [64, 64]}, verbose=0)
        initial_steps = model.num_timesteps
        print("Evaluating random baseline and starting policy on the same seeds...", flush=True)
        random_rows = evaluate(None, seeds)
        untrained_rows = evaluate(model, seeds)
        model.save(out / "starting_model")
        print(f"Training PPO: requested {args.steps:,} new steps, CPU, seed {args.seed}", flush=True)
        log = TrainingLog(out)
        try:
            model.learn(total_timesteps=args.steps, reset_num_timesteps=not bool(args.resume), callback=log)
        except KeyboardInterrupt:
            model.save(out / "interrupted")
            print(f"Interrupted checkpoint saved in {out}; this is not a completed comparison.", flush=True)
            raise
        model.save(out / "model")
        # The comparison runs from reloaded bytes, not only the in-memory policy.
        reloaded = PPO.load(out / "model.zip", device="cpu")
        trained_rows = evaluate(reloaded, seeds)
        print("Rendering first matched evaluation seed...", flush=True)
        random_replay = save_replay(None, seeds[0], out / "random.gif")
        trained_replay = save_replay(reloaded, seeds[0], out / "trained.gif")
        assert abs(random_replay["return"] - random_rows[0]["return"]) < 1e-4
        assert abs(trained_replay["return"] - trained_rows[0]["return"]) < 1e-4
        receipt = {
            "status": "completed", "environment": ENV_ID, "training_seed": args.seed,
            "evaluation_seeds": seeds, "requested_new_steps": args.steps,
            "initial_model_steps": initial_steps, "actual_model_steps": model.num_timesteps,
            "training_steps_this_run": model.num_timesteps - initial_steps,
            "device": "cpu", "n_envs": 4, "elapsed_seconds": round(time.monotonic() - start, 2),
            "versions": {name: version(name) for name in ["gymnasium", "stable-baselines3", "torch", "numpy", "pillow"]},
            "python": platform.python_version(), "platform": platform.system(),
            "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "random": random_rows, "starting_policy": untrained_rows, "trained": trained_rows,
            "random_mean": statistics.mean(x["return"] for x in random_rows),
            "untrained_mean": statistics.mean(x["return"] for x in untrained_rows),
            "trained_mean": statistics.mean(x["return"] for x in trained_rows),
            "resume_from": str(args.resume) if args.resume else None,
            "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
        }
        (out / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
        write_report(out, receipt)
        print(json.dumps({"report": str(out / "index.html"), "random_mean": receipt["random_mean"],
                          "trained_mean": receipt["trained_mean"], "actual_steps": model.num_timesteps}), flush=True)
    finally:
        train_env.close()


if __name__ == "__main__":
    main()
