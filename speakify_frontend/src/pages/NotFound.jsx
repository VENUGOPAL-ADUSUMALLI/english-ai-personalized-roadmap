import { Link } from 'react-router-dom'

function NotFound() {
  return (
    <main className="page">
      <section className="intro">
        <p className="eyebrow">404</p>
        <h1>Page not found.</h1>
        <Link className="button" to="/">
          Go home
        </Link>
      </section>
    </main>
  )
}

export default NotFound
