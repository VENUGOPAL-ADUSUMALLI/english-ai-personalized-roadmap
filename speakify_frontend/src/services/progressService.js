import api from './api'

export async function fetchProgress() {
  const response = await api.get('/progress')
  return response.data
}
