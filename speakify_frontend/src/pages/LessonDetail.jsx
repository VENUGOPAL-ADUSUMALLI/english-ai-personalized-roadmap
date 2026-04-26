import { useEffect, useMemo, useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import { completeLesson, fetchLesson } from '../services/lessonService'

const videoExtensions = ['.mp4', '.webm', '.ogg', '.mov']
const audioExtensions = ['.mp3', '.wav', '.m4a', '.aac']

function LessonDetail() {
  const { lessonId } = useParams()
  const [lesson, setLesson] = useState(null)
  const [error, setError] = useState('')
  const [successMessage, setSuccessMessage] = useState('')
  const [isLoading, setIsLoading] = useState(true)
  const [isCompleting, setIsCompleting] = useState(false)

  const resolvedContentUrl = useMemo(() => {
    const url = lesson?.content_url || ''
    if (url.startsWith('/')) {
      return `${import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'}${url}`
    }
    return url
  }, [lesson?.content_url])

  const mediaType = useMemo(() => {
    const url = resolvedContentUrl.toLowerCase()

    if (videoExtensions.some((extension) => url.includes(extension))) {
      return 'video'
    }
    if (audioExtensions.some((extension) => url.includes(extension))) {
      return 'audio'
    }

    return 'link'
  }, [resolvedContentUrl])

  useEffect(() => {
    async function loadLesson() {
      try {
        const data = await fetchLesson(lessonId)
        setLesson(data)
      } catch (apiError) {
        if (apiError.response?.status === 401) {
          setError('Please log in to view this lesson.')
        } else if (apiError.response?.status === 404) {
          setError('Lesson not found.')
        } else {
          setError('Unable to load this lesson right now.')
        }
      } finally {
        setIsLoading(false)
      }
    }

    loadLesson()
  }, [lessonId])

  async function handleCompleteLesson() {
    if (!lesson) {
      return
    }

    setError('')
    setSuccessMessage('')
    setIsCompleting(true)

    try {
      await completeLesson(lesson.id)
      setSuccessMessage('Lesson marked complete. Check Progress for your next step!')
    } catch (apiError) {
      setError('Unable to mark this lesson complete. Please try again.')
    } finally {
      setIsCompleting(false)
    }
  }

  if (isLoading) {
    return (
      <main className="page">
        <p className="status-text">Loading lesson...</p>
      </main>
    )
  }

  return (
    <main className="page lesson-detail-page">
      {error && (
        <div className="form-error">
          <p>{error}</p>
          {error.toLowerCase().includes('log in') && (
            <Link to="/login">Go to login</Link>
          )}
        </div>
      )}

      {lesson && (
        <>
          <section className="assessment-header">
            <div>
              <p className="eyebrow">
                {lesson.level} - Day {lesson.day_number}
              </p>
              <h1>{lesson.topic}</h1>
              {lesson.scenario && (
                <p className="header-copy">Scenario: {lesson.scenario}</p>
              )}
            </div>
            <Link className="secondary-link" to="/roadmap">
              Back to roadmap
            </Link>
          </section>

          <section className="media-panel">
            {mediaType === 'video' && (
              <video controls src={resolvedContentUrl}>
                <track kind="captions" />
              </video>
            )}

            {mediaType === 'audio' && (
              <div className="audio-wrapper">
                <audio controls src={resolvedContentUrl} />
              </div>
            )}

            {mediaType === 'link' && resolvedContentUrl && (
              <div className="media-fallback">
                <p>This lesson media opens in a separate tab.</p>
                <a
                  className="button"
                  href={resolvedContentUrl}
                  rel="noreferrer"
                  target="_blank"
                >
                  Open media
                </a>
              </div>
            )}
            {mediaType === 'link' && !resolvedContentUrl && (
              <div className="media-fallback">
                <p>
                  AI generated a video-style transcript for this real-world
                  scenario. Read it aloud or record yourself practicing it.
                </p>
              </div>
            )}
          </section>

          <section className="lesson-section">
            <h2>Video transcript</h2>
            {lesson.target_skill && (
              <p className="lesson-meta">Focus: {lesson.target_skill}</p>
            )}
            <p>{lesson.script}</p>
          </section>

          <section className="lesson-section">
            <h2>Vocabulary</h2>

            {lesson.vocabulary.length === 0 ? (
              <p className="status-text">No vocabulary added yet.</p>
            ) : (
              <div className="vocabulary-list">
                {lesson.vocabulary.map((item) => (
                  <article className="vocabulary-card" key={item.id}>
                    <h3>{item.word}</h3>
                    <p>{item.meaning}</p>
                    <blockquote>{item.example_sentence}</blockquote>
                  </article>
                ))}
              </div>
            )}
          </section>

          {successMessage && <p className="success-text">{successMessage}</p>}
          {error && <p className="form-error">{error}</p>}

          <div className="lesson-actions">
            <button
              className="button"
              disabled={isCompleting}
              onClick={handleCompleteLesson}
              type="button"
            >
              {isCompleting ? 'Completing lesson…' : 'Mark lesson complete'}
            </button>
            <Link className="button button-secondary" to={`/practice/${lesson.id}`}>
              Practice questions
            </Link>
          </div>
        </>
      )}
    </main>
  )
}

export default LessonDetail
