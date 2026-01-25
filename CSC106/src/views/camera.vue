<template>
  <div class="min-h-screen bg-gray-50 font-sans flex flex-col">
    <header class="bg-[#188440] border-b-[3px] border-[#facc15] shadow-sm sticky top-0 z-50">
      <div class="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div class="flex h-20 items-center justify-between">
          <h1 class="text-3xl md:text-4xl text-white font-serif tracking-wide">SignCare Refine</h1>
          <div class="flex items-center space-x-4">
            <span class="text-white hidden sm:block">Practitioner: {{ user.name }}</span>
            <button @click="logout" class="bg-white/10 hover:bg-white/20 text-white px-3 py-1 rounded transition text-sm">Logout</button>
          </div>
        </div>
      </div>
    </header>

    <div class="flex flex-1 overflow-hidden">
      <aside class="hidden md:block w-64 bg-white shadow-lg overflow-y-auto">
        <nav class="p-6">
          <ul class="space-y-2">
            <li v-for="item in navItems" :key="item.name">
              <router-link :to="item.path" class="flex items-center space-x-3 p-3 rounded-lg transition-colors"
                :class="[$route.name === item.name ? 'bg-[#188440] text-white shadow-md' : 'text-gray-700 hover:bg-green-50']">
                <span class="text-xl">{{ item.emoji }}</span>
                <span class="font-medium">{{ item.label }}</span>
              </router-link>
            </li>
          </ul>
        </nav>
      </aside>

      <main class="flex-1 p-6 md:p-10 overflow-y-auto">
        <div class="max-w-6xl mx-auto">
          <h1 class="text-3xl font-bold text-gray-900 mb-2">Accuracy Assessment Lab</h1>
          <p class="text-gray-600 mb-8">Refine your technical form using skeletal landmark tracking.</p>

          <div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
            <div class="bg-white rounded-2xl shadow-xl overflow-hidden border border-gray-200">
              <div class="bg-black aspect-video relative flex items-center justify-center">
                <video ref="video" autoplay playsinline class="w-full h-full object-cover" :class="{ 'opacity-60': !active }"></video>
                <div v-if="accuracy > 0 && active" class="absolute top-6 left-6 bg-[#188440] text-white px-6 py-2 rounded-full font-bold shadow-2xl border-2 border-[#facc15] animate-bounce">
                  Precision: {{ accuracy.toFixed(1) }}%
                </div>
              </div>
              <div class="p-6 bg-gray-50 border-t flex justify-center">
                <button @click="toggleCamera" :class="active ? 'bg-red-500' : 'bg-[#188440]'" class="text-white px-12 py-4 rounded-xl font-bold transition-all shadow-lg">
                  {{ active ? 'Stop Assessment' : 'Start Performance Drill' }}
                </button>
              </div>
            </div>

            <div class="bg-white p-8 rounded-2xl shadow-sm border border-green-100 flex flex-col justify-center text-center">
              <h3 class="text-gray-400 font-bold uppercase tracking-widest text-xs mb-6">Technical Evaluation</h3>
              <div v-if="feedback">
                <p class="text-4xl font-black text-gray-800 leading-tight mb-6">"{{ feedback }}"</p>
                <div class="relative pt-1">
                  <div class="overflow-hidden h-4 mb-4 flex rounded-full bg-gray-200">
                    <div :style="{ width: accuracy + '%' }" class="bg-[#188440] transition-all duration-500"></div>
                  </div>
                </div>
              </div>
              <p v-else class="text-gray-400 italic">Perform a sign to evaluate technical form.</p>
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
const video = ref(null)
const active = ref(false)
const accuracy = ref(0)
const feedback = ref('')
const user = ref({ name: '' })
let interval = null

const navItems = [
  { label: 'Dashboard', name: 'Dashboard', path: '/', emoji: '📈' },
  { label: 'Camera Start', name: 'Camera', path: '/camera', emoji: '📷' },
  { label: 'Session Logs', name: 'SessionLog', path: '/sessionlog', emoji: '📋' }
]

onMounted(() => {
  const savedUser = localStorage.getItem('user')
  if (savedUser) user.value = JSON.parse(savedUser)
})

async function toggleCamera() {
  if (active.value) {
    active.value = false
    clearInterval(interval)
    if (video.value.srcObject) video.value.srcObject.getTracks().forEach(t => t.stop())
  } else {
    const stream = await navigator.mediaDevices.getUserMedia({ video: true })
    video.value.srcObject = stream
    active.value = true
    interval = setInterval(captureAndAnalyze, 1000)
  }
}

async function captureAndAnalyze() {
  if (!user.value.id) return

  const canvas = document.createElement('canvas')
  canvas.width = video.value.videoWidth
  canvas.height = video.value.videoHeight
  canvas.getContext('2d').drawImage(video.value, 0, 0)

  const res = await apiService.detectAccuracy({
    image: canvas.toDataURL('image/jpeg'),
    user_id: user.value.id
  })

  accuracy.value = res.accuracy
  feedback.value = res.feedback
}

const logout = () => { localStorage.removeItem('user'); router.push('/login'); }
</script>