import axios from 'axios'
export const api = axios.create({ baseURL: 'http://127.0.0.1:8080/api/v1', timeout: 15000 })
export function setToken(token) {
  if (token) {
    api.defaults.headers.common.Authorization = `Bearer ${token}`
    localStorage.setItem('qa_token', token)
  } else {
    delete api.defaults.headers.common.Authorization
    localStorage.removeItem('qa_token')
  }
}
const token = localStorage.getItem('qa_token')
if (token) api.defaults.headers.common.Authorization = `Bearer ${token}`
