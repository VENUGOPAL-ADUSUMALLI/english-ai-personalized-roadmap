import axios from 'axios'

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000',
  headers: {
    'Content-Type': 'application/json',
  },
})

api.interceptors.request.use((config) => {
  const publicPaths = ['/api/users/login/', '/api/users/signup/', '/api/users/token/refresh/']
  const requestUrl = config.url || ''

  if (publicPaths.some((path) => requestUrl.includes(path))) {
    delete config.headers.Authorization
    return config
  }

  let tokens = {}

  try {
    tokens = JSON.parse(localStorage.getItem('voicebridge_tokens') || '{}')
  } catch {
    localStorage.removeItem('voicebridge_tokens')
  }

  if (tokens.access) {
    config.headers.Authorization = `Bearer ${tokens.access}`
  }

  return config
})

let isRefreshing = false
let failedQueue = []

const processQueue = (error, token = null) => {
  failedQueue.forEach((prom) => {
    if (error) {
      prom.reject(error)
    } else {
      prom.resolve(token)
    }
  })
  failedQueue = []
}

api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config

    if (
      error.response?.status === 401 &&
      originalRequest &&
      !originalRequest._retry &&
      !originalRequest.url.includes('/api/users/login/') &&
      !originalRequest.url.includes('/api/users/token/refresh/')
    ) {
      if (isRefreshing) {
        return new Promise(function (resolve, reject) {
          failedQueue.push({ resolve, reject })
        })
          .then((token) => {
            originalRequest.headers.Authorization = `Bearer ${token}`
            return api(originalRequest)
          })
          .catch((err) => {
            return Promise.reject(err)
          })
      }

      originalRequest._retry = true
      isRefreshing = true

      try {
        const tokens = JSON.parse(localStorage.getItem('voicebridge_tokens') || '{}')
        const refreshToken = tokens.refresh

        if (!refreshToken) {
          throw new Error('No refresh token available')
        }

        const response = await axios.post(`${api.defaults.baseURL}/api/users/token/refresh/`, {
          refresh: refreshToken,
        })

        const newAccessToken = response.data.access
        tokens.access = newAccessToken
        localStorage.setItem('voicebridge_tokens', JSON.stringify(tokens))

        api.defaults.headers.common.Authorization = `Bearer ${newAccessToken}`
        originalRequest.headers.Authorization = `Bearer ${newAccessToken}`

        processQueue(null, newAccessToken)
        return api(originalRequest)
      } catch (refreshError) {
        processQueue(refreshError, null)
        localStorage.removeItem('voicebridge_tokens')
        localStorage.removeItem('voicebridge_user')
        window.location.href = '/login'
        return Promise.reject(refreshError)
      } finally {
        isRefreshing = false
      }
    }

    return Promise.reject(error)
  }
)

export default api
