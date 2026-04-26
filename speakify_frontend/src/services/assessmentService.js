import api from './api'

export async function fetchQuestions() {
  const response = await api.get('/questions')
  return response.data
}

export async function submitAssessment(answers) {
  const response = await api.post('/submit-assessment', { answers })
  return response.data
}

export async function fetchLatestAssessment() {
  const response = await api.get('/submit-assessment')
  return response.data
}
