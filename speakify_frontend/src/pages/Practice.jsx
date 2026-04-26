import { useEffect, useMemo, useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import {
  fetchPracticeQuestions,
  submitPractice,
} from '../services/practiceService'

function Practice() {
  const { lessonId } = useParams()
  const [practice, setPractice] = useState(null)
  const [answers, setAnswers] = useState({})
  const [result, setResult] = useState(null)
  const [error, setError] = useState('')
  const [isLoading, setIsLoading] = useState(true)
  const [isSubmitting, setIsSubmitting] = useState(false)

  const questions = practice?.questions || []
  const answeredCount = useMemo(
    () => Object.keys(answers).filter((id) => answers[id]).length,
    [answers],
  )

  useEffect(() => {
    async function loadPractice() {
      try {
        const data = await fetchPracticeQuestions(lessonId)
        setPractice(data)
      } catch (apiError) {
        if (apiError.response?.status === 401) {
          setError('Please log in to practice this lesson.')
        } else if (apiError.response?.status === 404) {
          setError('Lesson practice not found.')
        } else {
          setError('Unable to load practice questions right now.')
        }
      } finally {
        setIsLoading(false)
      }
    }

    loadPractice()
  }, [lessonId])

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
      const data = await submitPractice(lessonId, payload)
      setResult(data)
    } catch (apiError) {
      if (apiError.response?.status === 401) {
        setError('Your session has expired. Please log in again.')
      } else {
        setError('Unable to submit practice answers.')
      }
    } finally {
      setIsSubmitting(false)
    }
  }

  if (isLoading) {
    return (
      <main className="page">
        <p className="status-text">Loading practice...</p>
      </main>
    )
  }

  return (
    <main className="page assessment-page">
      <section className="assessment-header">
        <div>
          <p className="eyebrow">Practice</p>
          <h1>{practice?.topic || 'Lesson practice'}</h1>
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

      {!error && questions.length === 0 && (
        <p className="status-text">No practice questions are available yet.</p>
      )}

      {questions.length > 0 && (
        <form className="question-list" onSubmit={handleSubmit}>
          {questions.map((question, index) => (
            <fieldset className="question-card" key={question.id}>
              <legend>
                <span>Question {index + 1}</span>
                {question.question}
              </legend>

              <div className="option-list">
                {question.options.map((option) => (
                  <label className="option-row" key={option}>
                    <input
                      checked={answers[question.id] === option}
                      name={`practice-question-${question.id}`}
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
            {isSubmitting ? 'Submitting...' : 'Submit answers'}
          </button>
        </form>
      )}

      {result && (
        <section className="result-panel">
          <p className="eyebrow">Score</p>
          <h2>{result.score}%</h2>
          <p>
            Correct answers: {result.correct_answers}/{result.total_questions}
          </p>
        </section>
      )}
    </main>
  )
}

export default Practice
