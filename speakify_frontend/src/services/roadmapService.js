import api from './api'

export async function fetchRoadmap() {
  const response = await api.get('/roadmap')
  return response.data
}
