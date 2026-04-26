import api from './api'

export async function fetchLesson(lessonId) {
  const response = await api.get(`/lesson/${lessonId}`)
  return response.data
}

export async function completeLesson(lessonId) {
  const response = await api.post('/complete-lesson', {
    lesson_id: Number(lessonId),
  })
  return response.data
}
