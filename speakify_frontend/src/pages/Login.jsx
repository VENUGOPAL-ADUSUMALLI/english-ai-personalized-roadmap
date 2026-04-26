import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { loginUser } from '../services/authService'

function Login() {
  const [formData, setFormData] = useState({ email: '', password: '' })
  const [error, setError] = useState('')
  const [isSubmitting, setIsSubmitting] = useState(false)
  const navigate = useNavigate()

  function handleChange(event) {
    const { name, value } = event.target
    setFormData((current) => ({ ...current, [name]: value }))
  }

  async function handleSubmit(event) {
    event.preventDefault()
    setError('')
    setIsSubmitting(true)

    try {
      await loginUser(formData)
      navigate('/')
    } catch (apiError) {
      const detail = apiError.response?.data?.non_field_errors?.[0]
      setError(detail || apiError.response?.data?.detail || 'Login failed.')
    } finally {
      setIsSubmitting(false)
    }
  }

  return (
    <main className="page auth-page">
      <section className="auth-panel">
        <p className="eyebrow">Welcome back</p>
        <h1>Log in to VoiceBridge.</h1>

        <form autoComplete="off" className="auth-form" onSubmit={handleSubmit}>
          <label>
            Email
            <input
              autoComplete="new-password"
              name="email"
              onChange={handleChange}
              required
              type="email"
              value={formData.email}
            />
          </label>

          <label>
            Password
            <input
              autoComplete="new-password"
              name="password"
              onChange={handleChange}
              required
              type="password"
              value={formData.password}
            />
          </label>

          {error && <p className="form-error">{error}</p>}

          <button className="button" disabled={isSubmitting} type="submit">
            {isSubmitting ? 'Logging in...' : 'Log in'}
          </button>
        </form>

        <p className="auth-switch">
          New to VoiceBridge? <Link to="/signup">Create an account</Link>
        </p>
      </section>
    </main>
  )
}

export default Login
