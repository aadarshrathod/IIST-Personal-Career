import { useEffect, useState } from 'react'
import run from './lunar-results.json'
import randomGif from './assets/lander-random.gif'
import randomPoster from './assets/lander-random-poster.png'
import trainedGif from './assets/lander-trained.gif'
import trainedPoster from './assets/lander-trained-poster.png'

const policies = [
  { label: 'Random policy', key: 'random' },
  { label: 'Untrained PPO', key: 'initial' },
  { label: 'Trained PPO', key: 'trained' },
]
const scoreFormat = new Intl.NumberFormat('en-US', {
  minimumFractionDigits: 2, maximumFractionDigits: 2, signDisplay: 'exceptZero',
})
const stepsFormat = new Intl.NumberFormat('en-US')
const score = value => scoreFormat.format(value).replace('-', '−')

function Replays() {
  const [playing, setPlaying] = useState(null)

  useEffect(() => {
    const motion = window.matchMedia('(prefers-reduced-motion: reduce)')
    const stopForReducedMotion = event => {
      if (event.matches) setPlaying(null)
    }
    motion.addEventListener('change', stopForReducedMotion)
    return () => motion.removeEventListener('change', stopForReducedMotion)
  }, [])

  const first = run.episodes[0]
  const replays = [
    { key: 'random', label: 'Random policy', gif: randomGif, poster: randomPoster, result: 'the lander crashes' },
    { key: 'trained', label: 'Trained PPO', gif: trainedGif, poster: trainedPoster, result: 'the lander reaches the landing pad' },
  ]

  return (
    <div className="replay-grid" aria-label={`Replays for evaluation seed ${first.seed}`}>
      {replays.map(replay => {
        const isPlaying = playing === replay.key
        return (
          <figure className="replay" key={replay.key}>
            <div className="replay-media">
              <img
                width="450" height="300" loading="lazy" decoding="async"
                src={isPlaying ? replay.gif : replay.poster}
                alt={`${replay.label} on seed ${first.seed}: ${replay.result}.`}
              />
              <button
                type="button" className="replay-control"
                aria-label={`${isPlaying ? 'Stop' : 'Play'} ${replay.label} replay`}
                onClick={() => setPlaying(isPlaying ? null : replay.key)}
              >
                <span className={isPlaying ? 'stop-icon' : 'play-icon'} aria-hidden="true" />
                {isPlaying ? 'Stop' : 'Play replay'}
              </button>
            </div>
            <figcaption>
              <strong>{replay.label}</strong>
              <span className="mono">{score(first[replay.key])} <span>return</span></span>
            </figcaption>
          </figure>
        )
      })}
    </div>
  )
}

function Evaluation() {
  return (
    <div className="evaluation">
      <div className="evaluation-header">
        <h4>Mean episode return</h4>
        <p className="mono">{run.episodes.length} matched seeds · {run.episodes[0].seed}–{run.episodes.at(-1).seed}</p>
      </div>
      <dl className="result-grid">
        {policies.map(({ label, key }) => (
          <div key={key} className={`result result-${key}`}>
            <dt>{label}</dt>
            <dd>{score(run.means[key])}</dd>
          </div>
        ))}
      </dl>
      <details className="seed-details">
        <summary>View evaluation by seed</summary>
        <table>
          <caption className="sr-only">Episode return for each policy at every evaluation seed</caption>
          <thead>
            <tr><th scope="col">Seed</th><th scope="col">Random</th><th scope="col">Untrained PPO</th><th scope="col">Trained PPO</th></tr>
          </thead>
          <tbody>
            {run.episodes.map(episode => (
              <tr key={episode.seed}>
                <th scope="row">{episode.seed}</th>
                {policies.map(({ key }) => <td key={key}>{score(episode[key])}</td>)}
              </tr>
            ))}
          </tbody>
        </table>
      </details>
    </div>
  )
}

export function LunarCaseStudy() {
  return (
    <article className="card lunar-card" id="lunarlander" aria-labelledby="lunar-title">
      <header className="case-header">
        <p className="eyebrow">Reinforcement learning · Dec 2026</p>
        <div className="case-title">
          <h3 id="lunar-title">LunarLander with PPO</h3>
          <div className="step-count"><strong>{stepsFormat.format(run.actualSteps)}</strong><span>training steps</span></div>
        </div>
        <p>I ran the IIST workshop’s LunarLander training in Google Colab and brought back the results bundle, including the saved checkpoints, evaluation scores, and replays.</p>
      </header>
      <div className="case-body">
        <p className="replay-heading eyebrow">Random vs. trained · seed {run.episodes[0].seed}</p>
        <Replays />
        <Evaluation />
        <div className="case-notes">
          <section>
            <h4>Training and evaluation</h4>
            <p>
              Proximal Policy Optimization (PPO) learns which thrusters to fire from rewards
              collected in simulation. Its clipped objective discourages large changes to the
              policy after each batch of experience.
            </p>
            <p>
              On CPU, the workshop script collected rollouts across {run.environments} LunarLander-v3
              environments from training seed {run.trainingSeed}. The {stepsFormat.format(run.requestedSteps)}-step request
              finished at {stepsFormat.format(run.actualSteps)} because PPO collects complete rollouts.
              The script reloaded the saved model and evaluated it deterministically against the
              random and untrained policies on the same ten seeds.
            </p>
          </section>
          <section>
            <h4>Workshop credit and my role</h4>
            <p>
              IIST provided the notebook, training script, and evaluation workflow. I ran the
              workshop code in Colab and supplied the output bundle used for this comparison.
            </p>
            <p>
              The trained policy averaged {score(run.means.trained)} over these ten episodes.
              The replay pair shows one matched seed.
            </p>
            <a className="text-link" href="https://stable-baselines3.readthedocs.io/en/master/modules/ppo.html">Stable-Baselines3 PPO <span aria-hidden="true">↗</span></a>
          </section>
        </div>
      </div>
    </article>
  )
}
