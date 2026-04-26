import { NavLink, Link, useNavigate } from 'react-router-dom'
import { getUser, logoutUser } from '../services/authService'

function Navbar() {
  const navigate = useNavigate()
  const user = getUser()

  function handleLogout() {
    logoutUser()
    navigate('/')
  }

  return (
    <header className="navbar">
      <Link className="brand" to="/">
        🌉 VoiceBridge
      </Link>
      <nav aria-label="Main navigation">
        <NavLink className={({ isActive }) => (isActive ? 'active' : '')} to="/">
          Home
        </NavLink>
        <NavLink className={({ isActive }) => (isActive ? 'active' : '')} to="/assessment">
          Assessment
        </NavLink>
        <NavLink className={({ isActive }) => (isActive ? 'active' : '')} to="/roadmap">
          Roadmap
        </NavLink>
        <NavLink className={({ isActive }) => (isActive ? 'active' : '')} to="/progress">
          Progress
        </NavLink>
      </nav>
      <div className="nav-actions">
        {user ? (
          <>
            <span className="nav-user">👤 {user.name}</span>
            <button className="button button-ghost" onClick={handleLogout} type="button">
              Logout
            </button>
          </>
        ) : (
          <nav aria-label="Auth navigation" className="auth-links">
            <NavLink className={({ isActive }) => (isActive ? 'active' : '')} to="/signup">
              Sign up
            </NavLink>
            <NavLink className={({ isActive }) => (isActive ? 'active' : '')} to="/login">
              Log in
            </NavLink>
          </nav>
        )}
      </div>
    </header>
  )
}

export default Navbar
