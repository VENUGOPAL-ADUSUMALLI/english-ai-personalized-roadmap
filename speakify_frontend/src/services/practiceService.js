import api from './api'

export async function fetchPracticeQuestions(lessonId) {
  const response = await api.get(`/practice/${lessonId}`)
  return response.data
}

export async function submitPractice(lessonId, answers) {
  const response = await api.post('/submit-practice', {
    lesson_id: Number(lessonId),
    answers,
  })
  return response.data
}
