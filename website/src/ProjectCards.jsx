import adminDashboard from './assets/admin-dashboard.png'
import societyResident from './assets/smartsociety-resident.png'
import societyCaretaker from './assets/smartsociety-caretaker.png'

const github = 'https://github.com/aadarshrathod'

function RepoLink({ name, label }) {
  return <a className="text-link" href={`${github}/${name}`}>{label} <span aria-hidden="true">↗</span></a>
}

function Tags({ items }) {
  return <ul className="tag-list">{items.map(item => <li key={item}>{item}</li>)}</ul>
}

function Screenshot({ src, alt, caption, width = 1184, height = 616, className = '' }) {
  return (
    <figure className={`project-media ${className}`}>
      <a href={src} target="_blank" rel="noopener noreferrer" aria-label={`Open full-size screenshot: ${caption}`}>
        <img src={src} alt={alt} width={width} height={height} loading="lazy" decoding="async" />
      </a>
      <figcaption>{caption}</figcaption>
    </figure>
  )
}

function SmartSociety() {
  return (
    <article className="card project-card project-wide" aria-labelledby="smart-title">
      <div className="project-gallery">
        <Screenshot src={societyResident} alt="SmartSociety resident complaint form and complaint status list" caption="Resident view · synthetic demo data" />
        <Screenshot src={societyCaretaker} alt="SmartSociety caretaker queue with complaint status controls" caption="Caretaker view · synthetic demo data" />
      </div>
      <div className="project-body">
        <p className="eyebrow">Complaint management MVP</p>
        <h3 id="smart-title">SmartSociety</h3>
        <p>
          I built the resident complaint form and caretaker queue for a local society management
          prototype. Caretakers can move a complaint from Pending to In Progress to Resolved,
          and residents can see the updated status after reload.
        </p>
        <p>
          The Express API validates input and checks demo roles on the server. The saved verification
          records 2 of 2 API tests passing and confirms status persistence across browser reloads.
          Duplicate submissions remain a known gap.
        </p>
        <p>
          AI model research is complete and included a two-model test on synthetic complaints.
          AI integration for complaint categorization and summarization is planned.
        </p>
        <Tags items={['React', 'Vite', 'Express', 'MongoDB', 'Mongoose']} />
        <RepoLink name="SmartSociety" label="SmartSociety on GitHub" />
      </div>
    </article>
  )
}

function Commerce() {
  return (
    <article className="card project-card" aria-labelledby="commerce-title">
      <figure className="flow-diagram">
        <ol aria-label="Order workflow">
          <li><span>Cart</span><span aria-hidden="true">→</span></li>
          <li><span>Verify payment</span><span aria-hidden="true">→</span></li>
          <li><span>Update stock</span></li>
        </ol>
        <figcaption>E-commerce order flow</figcaption>
      </figure>
      <div className="project-body">
        <p className="eyebrow">Storefront and backend</p>
        <h3 id="commerce-title">E-commerce application</h3>
        <p>
          My CV documents work on the React catalog, product details, authentication,
          cart, wishlist, and checkout. The linked repository contains the Express and MongoDB backend.
        </p>
        <p>
          I worked on cart and order processing, including stock changes, cart clearing after an
          order, and Razorpay order creation and signature verification.
        </p>
        <Tags items={['React', 'Express', 'MongoDB', 'REST APIs', 'Razorpay']} />
        <RepoLink name="E-commerce-admin-dashbord" label="E-commerce backend on GitHub" />
      </div>
    </article>
  )
}

function AdminDashboard() {
  return (
    <article className="card project-card" aria-labelledby="admin-title">
      <Screenshot src={adminDashboard} alt="E-commerce admin dashboard with sidebar, statistics and recent orders" caption="Admin dashboard · sample figures" width={1280} height={820} className="admin-media" />
      <div className="project-body">
        <p className="eyebrow">Administration frontend</p>
        <h3 id="admin-title">E-commerce admin dashboard</h3>
        <p>
          I built the dashboard layout, admin login screen, guarded routes, and product
          management views. The dashboard includes sample stats, recent orders, and low-stock widgets.
        </p>
        <Tags items={['React', 'React Router', 'JWT', 'REST APIs']} />
        <RepoLink name="Admin-Pannel-" label="Admin frontend on GitHub" />
      </div>
    </article>
  )
}

export function ProjectCards() {
  return <div className="project-grid"><SmartSociety /><Commerce /><AdminDashboard /></div>
}
