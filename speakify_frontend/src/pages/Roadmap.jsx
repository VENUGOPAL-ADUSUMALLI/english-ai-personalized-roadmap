import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { fetchRoadmap } from '../services/roadmapService'

function Roadmap() {
  const [roadmap, setRoadmap] = useState(null)
  const [error, setError] = useState('')
  const [isLoading, setIsLoading] = useState(true)

  useEffect(() => {
    async function loadRoadmap() {
      try {
        const data = await fetchRoadmap()
        setRoadmap(data)
      } catch (apiError) {
        if (apiError.response?.status === 401) {
          setError('Please log in to view your roadmap.')
        } else {
          setError('Unable to load your roadmap right now.')
        }
      } finally {
        setIsLoading(false)
      }
    }

    loadRoadmap()
  }, [])

  if (isLoading) {
    return (
      <main className="page">
        <p className="status-text">Loading roadmap...</p>
      </main>
    )
  }

  if (roadmap?.is_generating) {
    return (
      <main className="page">
        <div className="empty-state">
          <p className="status-text">We are generating your AI-personalized audio roadmap...</p>
          <p>This may take a minute. Please refresh the page in a moment.</p>
        </div>
      </main>
    )
  }

  return (
    <main className="page roadmap-page">
      <section className="assessment-header">
        <div>
          <p className="eyebrow">Roadmap</p>
          <h1>Your personalized roadmap.</h1>
          <p className="header-copy">
            Lessons are built around real-world speaking situations, with
            transcripts and vocabulary matched to your assessment.
          </p>
        </div>
        <div className="roadmap-badges">
          {roadmap?.level && <p className="progress-pill">{roadmap.level}</p>}
          {roadmap?.is_personalized && (
            <p className="progress-pill personalized-pill">AI personalized</p>
          )}
        </div>
      </section>

      {error && (
        <div className="form-error">
          <p>{error}</p>
          {error.toLowerCase().includes('log in') && (
            <Link to="/login">Go to login</Link>
          )}
        </div>
      )}

      {!error && !roadmap?.is_generating && roadmap?.lessons?.length === 0 && (
        <div className="empty-state">
          <p className="status-text">No lessons are available yet.</p>
          <Link className="button" to="/assessment">
            Take the assessment
          </Link>
        </div>
      )}

      {roadmap?.lessons?.length > 0 && (
        <div className="lesson-list">
          {roadmap.lessons.map((lesson) => (
            <article className="lesson-card unlocked" key={lesson.id}>
              <div className="lesson-day">
                <span>Day</span>
                <strong>{lesson.day_number}</strong>
              </div>

              <div className="lesson-content">
                <div className="lesson-title-row">
                  <h2>{lesson.topic}</h2>
                  {lesson.is_completed ? (
                    <span className="lesson-status" style={{ color: 'var(--success)', fontWeight: '600' }}>Completed ✓</span>
                  ) : (
                    <span className="lesson-status">Open lesson</span>
                  )}
                </div>
                {lesson.scenario && (
                  <p className="lesson-meta">Scenario: {lesson.scenario}</p>
                )}
                {lesson.target_skill && (
                  <p className="lesson-meta">Focus: {lesson.target_skill}</p>
                )}
                <p>{lesson.script}</p>
                <Link className="button lesson-button" to={`/lesson/${lesson.id}`}>
                  {lesson.is_completed ? 'Review lesson' : 'Open lesson'}
                </Link>
              </div>
            </article>
          ))}
        </div>
      )}
    </main>
  )
}

export default Roadmap
