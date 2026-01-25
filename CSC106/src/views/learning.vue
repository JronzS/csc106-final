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
        <h1 class="text-3xl font-bold text-gray-900 mb-2">Technical Mastery Tracks</h1>
        <p class="text-gray-500 mb-10">Select a module to assess and refine your skeletal positioning.</p>

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
          <div v-for="l in lessons" :key="l.id" class="bg-white p-8 rounded-3xl shadow-sm border border-gray-100 hover:shadow-xl transition-all group">
            <span class="text-[10px] font-black uppercase tracking-tighter text-[#188440] bg-green-50 px-3 py-1 rounded-full">{{ l.category }}</span>
            <h3 class="text-2xl font-bold text-gray-900 mt-4">{{ l.title }}</h3>
            <p class="text-gray-500 text-sm mt-2 mb-8">{{ l.description }}</p>
            <button @click="$router.push('/camera')" class="w-full py-4 bg-[#188440] text-white rounded-2xl font-bold hover:bg-green-700 transition transform group-hover:scale-105">
              Enter Accuracy Lab →
            </button>
          </div>
        </div>
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { apiService } from '../services/api'
const lessons = ref([])
const nav = [
  { label: 'Mastery Dashboard', name: 'Dashboard', path: '/', emoji: '📈' },
  { label: 'Accuracy Lab', name: 'Camera', path: '/camera', emoji: '📷' },
  { label: 'Refinement Logs', name: 'SessionLog', path: '/sessionlog', emoji: '📋' },
  { label: 'Coach Chat', name: 'Chat', path: '/chat', emoji: '💬' },
]
onMounted(async () => { const res = await apiService.getLessons(); lessons.value = res.lessons; })
const logout = () => { localStorage.removeItem('user'); window.location.href = '/login'; }
</script>