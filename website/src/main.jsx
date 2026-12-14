import { createRoot } from 'react-dom/client'
import '@fontsource/ibm-plex-mono/latin-400.css'
import './styles.css'
import { LanderArtwork } from './LanderArtwork'
import { LunarCaseStudy } from './LunarCaseStudy'
import { ProjectCards } from './ProjectCards'
import cvUrl from './assets/Aadarsh-Rathod-Resume-2026-12-14.pdf'
import mark from './assets/mark.png'
import portrait from './assets/aadarsh-rathod-portrait.png'

const github = 'https://github.com/aadarshrathod'
const email = 'aadarshrathod04@gmail.com'
const phone = '6265147973'
const skills = [
  { category: 'Frontend', items: ['JavaScript', 'HTML', 'CSS', 'React', 'Tailwind CSS'] },
  { category: 'Backend & data', items: ['Node.js', 'Express', 'MongoDB', 'REST APIs'] },
  { category: 'Auth & payments', items: ['JWT', 'Razorpay'] },
  { category: 'Developer Tools', items: ['Git', 'GitHub', 'Postman', 'Axios', 'Multer', 'npm'] },
]

function Header() {
  return (
    <header className="site-header">
      <div className="nav-shell">
        <a className="wordmark" href="#top" aria-label="Aadarsh Rathod, home">
          <img src={mark} alt="" width="32" height="32" />
          <span>Aadarsh Rathod</span>
        </a>
        <nav aria-label="Main navigation">
          <a href="#work">Work</a>
          <a href="#about">About</a>
          <a href="#skills">Skills</a>
        </nav>
        <a className="nav-contact" href="#contact">Contact <span aria-hidden="true">↗</span></a>
      </div>
    </header>
  )
}

function Hero() {
  return (
    <section className="hero" aria-labelledby="hero-name">
      <div className="wrap hero-inner">
        <div className="hero-copy">
          <div className="hero-meta">
            <p className="eyebrow hero-role">MERN / Full-stack developer</p>
            <p className="eyebrow hero-status">OPEN FOR WORK</p>
          </div>
          <h1 id="hero-name">Aadarsh<br /><span>Rathod</span></h1>
          <p className="hero-lead">
            I build scalable web applications using the MERN stack and explore AI-powered solutions.
            Currently looking for exciting opportunities to contribute, learn, and grow.
          </p>
          <p className="hero-support">I’m learning to bring AI into full-stack applications.</p>
          <div className="hero-actions">
            <a className="button button-primary" href={cvUrl} download="Aadarsh-Rathod-Resume.pdf">
              Download CV <span aria-hidden="true">↓</span>
            </a>
            <a className="button button-quiet" href="#work">Explore my work <span aria-hidden="true">↘</span></a>
          </div>
        </div>
        <div className="hero-visual">
          <LanderArtwork />
          <div className="portrait-frame">
            <div className="portrait-window">
              <img src={portrait} alt="Aadarsh Rathod" width="1199" height="1312" fetchPriority="high" />
            </div>
          </div>
        </div>
      </div>
    </section>
  )
}

function About() {
  return (
    <section id="about" className="section-divider about-section" aria-labelledby="about-title">
      <div>
        <h2 id="about-title">About me</h2>
        <p className="about-lead">I’m a full-stack developer based in Indore.</p>
        <p>I completed a B.Tech in Artificial Intelligence and Data Science at Chameli Devi Group of Institutions in July 2026.</p>
      </div>
      <article className="card experience">
        <p className="eyebrow">Jul–Nov 2026</p>
        <h3>MERN Stack Developer Intern</h3>
        <p className="experience-company">Logical softTech · Indore</p>
        <p>
          I worked on e-commerce order processing, including stock updates and cart clearing
          after a successful order. I contributed to Razorpay order creation and payment
          verification, and debugged JWT-protected requests and CORS issues.
        </p>
      </article>
    </section>
  )
}

function Skills() {
  return (
    <section id="skills" className="section-divider skills-section" aria-labelledby="skills-title">
      <h2 id="skills-title">Technical skills</h2>
      <div className="skill-grid">
        {skills.map(({ category, items }) => (
          <article className="card skill-card" key={category}>
            <h3>{category}</h3>
            <ul className="tag-list">
              {items.map(item => <li key={item}>{item}</li>)}
            </ul>
          </article>
        ))}
      </div>
    </section>
  )
}

function Footer() {
  return (
    <footer id="contact" className="site-footer">
      <div className="wrap footer-content">
        <div className="contact-details">
          <h2>Contact</h2>
          <a className="contact-link" href={`mailto:${email}`}>{email}</a>
          <a className="contact-link" href={`tel:${phone}`}>{phone}</a>
        </div>
        <a className="button button-outline" href={github}>GitHub profile <span aria-hidden="true">↗</span></a>
      </div>
      <div className="wrap footer-bottom">
        <a className="wordmark" href="#top" aria-label="Aadarsh Rathod, back to top">
          <img src={mark} alt="" width="28" height="28" />
          <span>Aadarsh Rathod</span>
        </a>
        <a href="#top">Back to top <span aria-hidden="true">↑</span></a>
      </div>
    </footer>
  )
}

function App() {
  return (
    <div id="top">
      <a className="skip-link" href="#main">Skip to content</a>
      <Header />
      <main id="main">
        <Hero />
        <div className="wrap content">
          <section id="work" aria-labelledby="work-title">
            <div className="section-heading">
              <h2 id="work-title">Selected work</h2>
              <p>Full-stack projects and a reinforcement learning experiment.</p>
            </div>
            <LunarCaseStudy />
            <ProjectCards />
          </section>
          <About />
          <Skills />
        </div>
      </main>
      <Footer />
    </div>
  )
}

createRoot(document.getElementById('root')).render(<App />)
