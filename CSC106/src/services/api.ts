import axios from 'axios'

// --- Axios Client ---
const api = axios.create({
  baseURL: 'http://127.0.0.1:5000/api',
  headers: {
    'Content-Type': 'application/json'
  }
})

export default api

// --- Type Definitions ---

export interface User {
  id?: number
  name: string
  email: string
  role?: 'student' | 'staff' | 'admin'
}

export interface Credentials {
  email: string
  password: string
}

export interface RegisterData {
  name: string
  email: string
  password: string
}

export interface LoginResponse {
  user: User
}

export interface SessionData {
  user_id?: number
  sign_practiced: string
  accuracy: number
}

export interface Message {
  from: string
  text: string
  time?: string
}

export interface AccuracyResponse {
  accuracy: number
  feedback: string
  error?: string
}

export interface PerformanceLog {
  patient: string
  sign: string
  accuracy: number
  date: string
}

// --- API SERVICE ---

export const apiService = {
  // Authentication
  async login(credentials: Credentials): Promise<LoginResponse> {
    const res = await api.post<LoginResponse>('/login', credentials)
    localStorage.setItem('user', JSON.stringify(res.data.user))
    return res.data
  },

  async register(data: RegisterData) {
    return (await api.post('/register', data)).data
  },

  logout() {
    localStorage.removeItem('user')
  },

  // Gesture Accuracy
async detectAccuracy(payload: { image: string; user_id: number }): Promise<AccuracyResponse> {
  try {
    return (await api.post('/detect-accuracy', payload)).data
  } catch {
    return { accuracy: 0, feedback: 'Unable to analyze gesture.' }
  }
},

  

  // Sessions
  async getSessions(userId: number) {
    return (await api.get(`/sessions?user_id=${userId}`)).data
  },
  

  async getStats(userId: number) {
    return (await api.get(`/stats?user_id=${userId}`)).data
  },

  // Lessons
  async getLessons() {
    return (await api.get('/lessons')).data
  },

  // Messages
  async getMessages(userId: number) {
    return (await api.get(`/messages?user_id=${userId}`)).data
  },

  async sendMessage(text: string, user_id: number) {
    return (await api.post('/messages', { text, user_id })).data
  },

  // Staff
  async getUsers() {
    return (await api.get('/users')).data
  }
}
