import api from './api'

const TOKEN_STORAGE_KEY = 'voicebridge_tokens'
const USER_STORAGE_KEY = 'voicebridge_user'

export async function signupUser(userData) {
  clearAuthData()
  const response = await api.post('/api/users/signup/', userData)
  saveAuthData(response.data)
  return response.data
}

export async function loginUser(credentials) {
  clearAuthData()
  const response = await api.post('/api/users/login/', credentials)
  saveAuthData(response.data)
  return response.data
}

export function saveAuthData(data) {
  localStorage.setItem(TOKEN_STORAGE_KEY, JSON.stringify(data.tokens))
  localStorage.setItem(USER_STORAGE_KEY, JSON.stringify(data.user))
}

export function getUser() {
  return JSON.parse(localStorage.getItem(USER_STORAGE_KEY) || 'null')
}

export async function logoutUser() {
  clearAuthData()
}

export function getAccessToken() {
  const tokens = JSON.parse(localStorage.getItem(TOKEN_STORAGE_KEY) || '{}')
  return tokens.access || null
}

export function clearAuthData() {
  localStorage.removeItem(TOKEN_STORAGE_KEY)
  localStorage.removeItem(USER_STORAGE_KEY)
}
