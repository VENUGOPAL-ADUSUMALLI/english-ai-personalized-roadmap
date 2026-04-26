import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { signupUser } from '../services/authService'

const defaultForm = {
  name: '',
  email: '',
  password: '',
}

function Signup() {
  const [formData, setFormData] = useState(defaultForm)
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
      await signupUser(formData)
      navigate('/assessment')
    } catch (apiError) {
      setError(getErrorMessage(apiError))
    } finally {
      setIsSubmitting(false)
    }
  }

  return (
    <main className="page auth-page">
      <section className="auth-panel">
        <p className="eyebrow">Create account</p>
        <h1>Start practicing with VoiceBridge.</h1>

        <form autoComplete="off" className="auth-form" onSubmit={handleSubmit}>
          <label>
            Name
            <input
              autoComplete="new-password"
              name="name"
              onChange={handleChange}
              required
              type="text"
              value={formData.name}
            />
          </label>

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
              minLength="8"
              name="password"
              onChange={handleChange}
              required
              type="password"
              value={formData.password}
            />
          </label>

          {error && <p className="form-error">{error}</p>}

          <button className="button" disabled={isSubmitting} type="submit">
            {isSubmitting ? 'Creating account...' : 'Sign up'}
          </button>
        </form>

        <p className="auth-switch">
          Already have an account? <Link to="/login">Log in</Link>
        </p>
      </section>
    </main>
  )
}

function getErrorMessage(error) {
  const data = error.response?.data

  if (!data) {
    return 'Unable to connect to the server.'
  }
  if (typeof data === 'string') {
    return data
  }
  if (data.detail) {
    return data.detail
  }

  return Object.entries(data)
    .map(([field, messages]) => `${field}: ${[].concat(messages).join(' ')}`)
    .join(' ')
}

export default Signup
