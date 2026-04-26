import { useEffect, useMemo, useState } from 'react'
import { Link } from 'react-router-dom'
import { fetchProgress } from '../services/progressService'

function Progress() {
  const [progressData, setProgressData] = useState(null)
  const [error, setError] = useState('')
  const [isLoading, setIsLoading] = useState(true)

  useEffect(() => {
    async function loadProgress() {
      try {
        const data = await fetchProgress()
        setProgressData(data)
      } catch (apiError) {
        if (apiError.response?.status === 401) {
          setError('Please log in to view your progress.')
        } else {
          setError('Unable to load progress right now.')
        }
      } finally {
        setIsLoading(false)
      }
    }

    loadProgress()
  }, [])

  const completedLessons = useMemo(() => {
    return progressData?.progress?.filter((item) => item.completed) || []
  }, [progressData])

  const streak = useMemo(() => {
    if (!progressData?.progress?.length) {
      return 0
    }

    const sortedProgress = progressData.progress
      .slice()
      .sort((a, b) => a.day_number - b.day_number)

    let count = 0
    for (const item of sortedProgress) {
      if (!item.completed) {
        break
      }

      count += 1
    }

    return count
  }, [progressData])

  if (isLoading) {
    return (
      <main className="page">
        <p className="status-text">Loading progress...</p>
      </main>
    )
  }

  return (
    <main className="page progress-page">
      <section className="assessment-header">
        <div>
          <p className="eyebrow">Progress</p>
          <h1>Your learning progress.</h1>
        </div>
        {progressData?.level && <p className="progress-pill">{progressData.level}</p>}
      </section>

      {error && (
        <div className="form-error">
          <p>{error}</p>
          {error.toLowerCase().includes('log in') && (
            <Link to="/login">Go to login</Link>
          )}
        </div>
      )}

      {progressData && (
        <>
          <section className="progress-summary">
            <article>
              <span>Completed</span>
              <strong>
                {progressData.completed_lessons}/{progressData.total_lessons}
              </strong>
            </article>
            <article>
              <span>Progress</span>
              <strong>{progressData.completion_percentage}%</strong>
            </article>
            <article>
              <span>Streak</span>
              <strong>{streak} days</strong>
            </article>
          </section>

          <section className="progress-meter" aria-label="Progress percentage">
            <div style={{ width: `${progressData.completion_percentage}%` }} />
          </section>

          {progressData.total_lessons > 0 && progressData.completed_lessons === progressData.total_lessons && (
            <section className="completion-banner" style={{
              background: 'linear-gradient(135deg, #fef3c7 0%, #fde68a 100%)',
              border: '1.5px solid #f59e0b',
              borderRadius: 'var(--radius-lg)',
              padding: '2rem',
              marginTop: '2rem',
              boxShadow: 'var(--shadow-md)',
              textAlign: 'center'
            }}>
              <h2 style={{ color: '#92400e', margin: '0 0 1rem', fontSize: '1.75rem' }}>🎉 Congratulations!</h2>
              <p style={{ color: '#b45309', margin: '0 0 1.5rem', fontWeight: '500', fontSize: '1.1rem' }}>
                You have completed all the lessons in your current roadmap. Ready for the next challenge?
              </p>
              <Link to="/assessment?retake=true" className="button" style={{ margin: '0', display: 'inline-flex' }}>
                Retake Assessment for a New Roadmap
              </Link>
            </section>
          )}

          <section className="lesson-section">
            <h2>Completed lessons</h2>

            {completedLessons.length === 0 ? (
              <p className="status-text">No lessons completed yet.</p>
            ) : (
              <div className="completed-list">
                {completedLessons.map((lesson) => (
                  <article className="completed-item" key={lesson.lesson_id}>
                    <div>
                      <span>Day {lesson.day_number}</span>
                      <h3>{lesson.topic}</h3>
                    </div>
                    <Link to={`/lesson/${lesson.lesson_id}`}>Review</Link>
                  </article>
                ))}
              </div>
            )}
          </section>
        </>
      )}
    </main>
  )
}

export default Progress
