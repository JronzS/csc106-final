<template>
  <div class="min-h-screen bg-gray-50 font-sans">
    <!-- HEADER -->
    <header class="bg-[#188440] border-b-[3px] border-[#facc15] shadow-sm sticky top-0 z-50">
      <div class="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div class="flex h-20 items-center justify-between">
          <h1 class="text-3xl md:text-4xl text-white font-serif tracking-wide italic">
            SignCare
          </h1>
          <div class="flex items-center space-x-4">
            <span class="text-white hidden sm:block font-medium">
              Practitioner: {{ user.name || 'User' }}
            </span>
            <button
              @click="logout"
              class="bg-white/10 hover:bg-white/20 text-white px-4 py-2 rounded-lg transition text-sm font-bold"
            >
              Logout
            </button>
          </div>
        </div>
      </div>
    </header>

    <div class="flex">
      <!-- SIDEBAR -->
      <aside class="hidden md:block w-64 bg-white shadow-xl min-h-[calc(100vh-5rem)] border-r">
        <nav class="p-6">
          <ul class="space-y-2">
            <li v-for="item in practitionerNav" :key="item.name">
              <router-link
                :to="item.path"
                class="flex items-center space-x-3 p-3 rounded-xl transition-all duration-200"
                :class="[
                  $route.name === item.name
                    ? 'bg-[#188440] text-white shadow-lg scale-105'
                    : 'text-gray-600 hover:bg-green-50'
                ]"
              >
                <span class="text-xl">{{ item.emoji }}</span>
                <span class="font-bold">{{ item.label }}</span>
              </router-link>
            </li>
          </ul>
        </nav>
      </aside>

      <!-- MAIN -->
      <main class="flex-1 p-6 md:p-10">
        <div class="max-w-6xl mx-auto">
          <!-- TITLE -->
          <div class="mb-10">
            <h1 class="text-4xl font-black text-gray-900 mb-2">Dashboard</h1>
            <p class="text-gray-500 font-medium">
              Technical precision metrics and skeletal assessment history.
            </p>
          </div>

          <!-- STATS -->
          <div class="grid grid-cols-1 md:grid-cols-3 gap-8 mb-12">
            <div class="bg-white p-8 rounded-3xl shadow-sm border flex items-center">
              <div class="p-5 rounded-2xl bg-blue-50 text-blue-600 mr-5">
                🎯
              </div>
              <div>
                <p class="text-xs font-black text-gray-400 uppercase tracking-widest">
                  Signs Mastered
                </p>
                <p class="text-4xl font-black text-gray-900">
                  {{ stats.completed_lessons }}
                  <span class="text-lg text-gray-300">
                    / {{ stats.total_lessons }}
                  </span>
                </p>
              </div>
            </div>

            <div class="bg-white p-8 rounded-3xl shadow-sm border flex items-center">
              <div class="p-5 rounded-2xl bg-green-50 text-[#188440] mr-5">
                📷
              </div>
              <div>
                <p class="text-xs font-black text-gray-400 uppercase tracking-widest">
                  Accuracy Drills
                </p>
                <p class="text-4xl font-black text-gray-900">
                  {{ stats.total_sessions }}
                </p>
              </div>
            </div>

            <div class="bg-white p-8 rounded-3xl shadow-sm border flex items-center">
              <div class="p-5 rounded-2xl bg-purple-50 text-purple-600 mr-5">
                📈
              </div>
              <div>
                <p class="text-xs font-black text-gray-400 uppercase tracking-widest">
                  Average Precision
                </p>
                <p class="text-4xl font-black text-gray-900">
                  {{ stats.progress_percentage }}%
                </p>
              </div>
            </div>
          </div>

          <!-- RECENT SESSIONS -->
          <div class="bg-white rounded-3xl shadow-xl border overflow-hidden">
            <div class="px-8 py-6 border-b flex justify-between items-center bg-gray-50">
              <h2 class="text-xl font-black text-gray-800">
                Recent Technical Assessments
              </h2>
              <router-link
                to="/sessionlog"
                class="text-sm font-bold text-[#188440] hover:underline"
              >
                View Full History →
              </router-link>
            </div>

            <div v-if="sessions.length === 0" class="p-16 text-center">
              <p class="text-gray-400 font-bold italic">
                No technical assessments recorded.
              </p>
              <router-link
                to="/camera"
                class="mt-4 inline-block bg-[#188440] text-white px-8 py-3 rounded-xl font-bold"
              >
                Open Accuracy Lab
              </router-link>
            </div>

            <div v-else class="divide-y">
              <div
                v-for="session in sessions.slice(0, 5)"
                :key="session.date"
                class="p-6 flex items-center hover:bg-green-50/40"
              >
                <div class="w-12 h-12 rounded-xl bg-white border flex items-center justify-center mr-6">
                  ✅
                </div>
                <div class="flex-1">
                  <h3 class="font-black text-gray-900 uppercase text-sm">
                    "{{ session.sign_practiced }}"
                  </h3>
                  <p class="text-xs text-gray-400 font-bold mt-1">
                    {{ formatDate(session.date) }}
                  </p>
                </div>
                <div class="font-black text-green-700">
                  {{ Math.round(session.accuracy) }}%
                </div>
              </div>
            </div>
          </div>
        </div>
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { apiService } from '../services/api'

const router = useRouter()

const user = ref({ id: null, name: '', role: '' })
const stats = ref({
  total_lessons: 0,
  completed_lessons: 0,
  total_sessions: 0,
  progress_percentage: 0
})
const sessions = ref([])

const practitionerNav = [
  { label: 'Dashboard', name: 'Dashboard', path: '/', emoji: '📈' },
  { label: 'Camera Start', name: 'Camera', path: '/camera', emoji: '📷' },
  { label: 'Session Logs', name: 'SessionLog', path: '/sessionlog', emoji: '📋' }
]

async function loadDashboard() {
  try {
    const stored = localStorage.getItem('user')
    if (!stored) return router.push('/login')

    user.value = JSON.parse(stored)
    if (!user.value.id) return

    const [statsData, sessionsData] = await Promise.all([
      apiService.getStats(user.value.id),
      apiService.getSessions(user.value.id)
    ])

    stats.value = statsData
    sessions.value = sessionsData.sessions || []
  } catch (e) {
    console.error('Dashboard load failed:', e)
  }
}

const formatDate = (d) =>
  d ? new Date(d).toLocaleDateString() : ''

const logout = () => {
  localStorage.removeItem('user')
  router.push('/login')
}

onMounted(loadDashboard)
</script>
