import axios from 'axios'

const API_BASE = 'http://localhost:5000/api'

export const apiService = {
  // Authentication
  login: (credentials) => axios.post(`${API_BASE}/login`, credentials).then(r => r.data),
  
  // Refinement Drills & Stats
  getStats: (userId = 1) => axios.get(`${API_BASE}/stats?user_id=${userId}`).then(r => r.data),
  getSessions: (userId = 1) => axios.get(`${API_BASE}/sessions?user_id=${userId}`).then(r => r.data),
  getLessons: () => axios.get(`${API_BASE}/lessons`).then(r => r.data),
  
  // Real-time Accuracy Assessment
  detectAccuracy: (image) => axios.post(`${API_BASE}/detect-accuracy`, { image }).then(r => r.data),
  saveSession: (data) => axios.post(`${API_BASE}/save-session`, data).then(r => r.data),
  
  // Admin & Staff oversight
  getAllLogs: () => axios.get(`${API_BASE}/admin/all-logs`).then(r => r.data)
}