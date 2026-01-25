<template>
  <div class="min-h-screen bg-gray-50 font-sans flex flex-col">
    <header class="bg-[#188440] border-b-[3px] border-[#facc15] h-20 flex items-center px-8 justify-between sticky top-0 z-50">
      <h1 class="text-3xl text-white font-serif">SignCare Refine</h1>
      <button @click="logout" class="bg-white/10 text-white px-4 py-1 rounded">Logout</button>
    </header>

    <div class="flex flex-1">
      <aside class="w-64 bg-white border-r shadow-lg p-6 space-y-2 hidden md:block">
        <router-link v-for="item in nav" :to="item.path" :key="item.name" class="flex items-center p-3 rounded-xl text-gray-700 hover:bg-green-50" :class="{ 'bg-[#188440] text-white': $route.name === item.name }">
          <span class="mr-3">{{ item.emoji }}</span> {{ item.label }}
        </router-link>
      </aside>

      <main class="flex-1 p-10 overflow-y-auto">
        <h1 class="text-3xl font-bold text-gray-900 mb-8">Refinement History</h1>
        <div class="bg-white rounded-3xl shadow-xl border border-gray-100 overflow-hidden">
          <table class="w-full text-left">
            <thead class="bg-gray-50 border-b">
              <tr>
                <th class="p-6 text-xs font-bold text-gray-500 uppercase">Assessment Date</th>
                <th class="p-6 text-xs font-bold text-gray-500 uppercase">Drill Target</th>
                <th class="p-6 text-xs font-bold text-gray-500 uppercase">Precision Level</th>
                <th class="p-6 text-xs font-bold text-gray-500 uppercase">Mastery</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-gray-100">
              <tr v-for="s in sessions" :key="s.id" class="hover:bg-gray-50 transition">
                <td class="p-6 text-gray-600 font-medium">{{ new Date(s.date).toLocaleDateString() }}</td>
                <td class="p-6 font-bold text-gray-900 capitalize">{{ s.sign_practiced }}</td>
                <td class="p-6">
                  <div class="flex items-center gap-3">
                    <div class="w-24 bg-gray-200 h-2 rounded-full overflow-hidden">
                      <div :style="{ width: s.accuracy + '%' }" class="bg-[#188440] h-full"></div>
                    </div>
                    <span class="font-black text-sm">{{ s.accuracy }}%</span>
                  </div>
                </td>
                <td class="p-6">
                  <span v-if="s.accuracy >= 90" class="bg-green-100 text-green-700 px-3 py-1 rounded-full text-xs font-bold">Mastered</span>
                  <span v-else class="bg-orange-100 text-orange-700 px-3 py-1 rounded-full text-xs font-bold">Refinement Needed</span>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { apiService } from '../services/api'

const sessions = ref([])
const nav = [
   { label: 'Dashboard', name: 'Dashboard', path: '/', emoji: '📈' },
  { label: 'Camera Start', name: 'Camera', path: '/camera', emoji: '📷' },
  { label: 'Session Logs', name: 'SessionLog', path: '/sessionlog', emoji: '📋' },
]

onMounted(async () => {
  const stored = localStorage.getItem('user')
  if (!stored) return

  const user = JSON.parse(stored)
  if (!user.id) return

  try {
    const res = await apiService.getSessions(user.id)
    sessions.value = res.sessions
  } catch (e) {
    console.error('Failed to load sessions', e)
  }
})

const logout = () => {
  localStorage.removeItem('user')
  window.location.href = '/login'
}
</script>