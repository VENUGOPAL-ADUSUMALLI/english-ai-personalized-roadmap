import { useEffect, useMemo, useState } from 'react'
import { Link, useSearchParams } from 'react-router-dom'
import {
  fetchQuestions,
  submitAssessment,
  fetchLatestAssessment,
} from '../services/assessmentService'

function Assessment() {
  const [questions, setQuestions] = useState([])
  const [answers, setAnswers] = useState({})
  const [result, setResult] = useState(null)
  const [error, setError] = useState('')
  const [isLoading, setIsLoading] = useState(true)
  const [isSubmitting, setIsSubmitting] = useState(false)
  const [searchParams, setSearchParams] = useSearchParams()
  const isRetake = searchParams.get('retake') === 'true'

  const answeredCount = useMemo(
    () => Object.keys(answers).filter((id) => answers[id]).length,
    [answers],
  )

  useEffect(() => {
    async function loadAssessmentData() {
      try {
        if (!isRetake) {
          try {
            const latestResult = await fetchLatestAssessment()
            if (latestResult && latestResult.result) {
              setResult(latestResult)
              setIsLoading(false)
              return
            }
          } catch (e) {
            // If 404 or other error, assume no assessment taken yet
          }
        }

        const data = await fetchQuestions()
        setQuestions(data)
      } catch (apiError) {
        if (apiError.response?.status === 401) {
          setError('Please log in before taking the assessment.')
        } else {
          setError('Unable to load questions right now.')
        }
      } finally {
        setIsLoading(false)
      }
    }

    loadAssessmentData()
  }, [isRetake])

  function handleAnswerChange(questionId, answer) {
    setAnswers((current) => ({ ...current, [questionId]: answer }))
  }

  async function handleSubmit(event) {
    event.preventDefault()
    setError('')
    setResult(null)
    setIsSubmitting(true)

    const payload = questions.map((question) => ({
      question_id: question.id,
      answer: answers[question.id],
    }))

    try {
      const data = await submitAssessment(payload)
      setResult(data)
    } catch (apiError) {
      if (apiError.response?.status === 401) {
        setError('Your session has expired. Please log in again.')
      } else {
        setError('Unable to submit the assessment.')
      }
    } finally {
      setIsSubmitting(false)
    }
  }

  if (isLoading) {
    return (
      <main className="page">
        <p className="status-text">Loading questions...</p>
      </main>
    )
  }

  return (
    <main className="page assessment-page">
      <section className="assessment-header">
        <div>
          <p className="eyebrow">Assessment</p>
          <h1>Find your speaking level.</h1>
          <p className="header-copy">
            Your score assigns your level automatically. VoiceBridge then asks AI
            to build a roadmap around your weak areas and vocabulary needs.
          </p>
        </div>
        <p className="progress-pill">
          {answeredCount}/{questions.length} answered
        </p>
      </section>

      {error && (
        <div className="form-error">
          <p>{error}</p>
          {error.toLowerCase().includes('log in') && (
            <Link to="/login">Go to login</Link>
          )}
        </div>
      )}

      {!error && !result && questions.length === 0 && (
        <p className="status-text">No questions are available yet.</p>
      )}

      {!result && questions.length > 0 && (
        <form className="question-list" onSubmit={handleSubmit}>
          {questions.map((question, index) => (
            <fieldset className="question-card" key={question.id}>
              <legend>
                <span>Question {index + 1}</span>
                {question.text}
              </legend>

              <div className="option-list">
                {question.options.map((option) => (
                  <label className="option-row" key={option}>
                    <input
                      checked={answers[question.id] === option}
                      name={`question-${question.id}`}
                      onChange={() => handleAnswerChange(question.id, option)}
                      required
                      type="radio"
                      value={option}
                    />
                    <span>{option}</span>
                  </label>
                ))}
              </div>
            </fieldset>
          ))}

          <button
            className="button"
            disabled={isSubmitting || answeredCount !== questions.length}
            type="submit"
          >
            {isSubmitting ? 'Scoring and building roadmap...' : 'Submit test'}
          </button>
        </form>
      )}

      {result && (
        <section className="result-panel">
          <p className="eyebrow">Result</p>
          <h2>{result.result.score}%</h2>
          <p>
            Level: <strong>{result.result.level}</strong>
          </p>
          {result.correct_answers != null && result.total_questions != null && (
            <p>
              Correct answers: {result.correct_answers}/{result.total_questions}
            </p>
          )}
          <div style={{ display: 'flex', gap: '1rem', marginTop: '1.5rem', flexWrap: 'wrap' }}>
            {result.roadmap_generated ? (
              <Link className="button" style={{ margin: 0 }} to="/roadmap">
                View AI roadmap
              </Link>
            ) : (
              <p>
                Roadmap generation needs your OpenAI API key. You can generate it
                again after setting the key.
              </p>
            )}
            <button 
              className="button button-secondary"
              style={{ margin: 0 }}
              onClick={() => {
                setResult(null)
                setSearchParams({ retake: 'true' })
              }}
            >
              Retake Assessment
            </button>
          </div>
        </section>
      )}
    </main>
  )
}

export default Assessment
