<template>
  <div class="min-h-screen bg-gray-50 flex flex-col">
    <header class="bg-[#188440] border-b-[3px] border-[#facc15] h-20 flex items-center px-8 justify-between shadow-sm">
      <h1 class="text-3xl text-white font-serif">SignCare Refine</h1>
      <button @click="logout" class="text-white text-sm">Logout</button>
    </header>

    <div class="flex flex-1 overflow-hidden">
      <aside class="w-64 bg-white border-r p-6 space-y-2 hidden md:block">
        <router-link v-for="item in nav" :to="item.path" :key="item.name" class="flex items-center p-3 rounded-xl text-gray-700" :class="{ 'bg-[#188440] text-white': $route.name === item.name }">
          <span class="mr-3">{{ item.emoji }}</span> {{ item.label }}
        </router-link>
      </aside>

      <main class="flex-1 p-8 flex flex-col h-[calc(100vh-5rem)]">
        <div class="max-w-4xl mx-auto w-full flex-1 flex flex-col bg-white rounded-3xl shadow-2xl overflow-hidden border border-gray-100">
          <div class="p-6 bg-green-50 border-b flex items-center gap-4">
            <div class="w-12 h-12 bg-[#188440] text-white rounded-full flex items-center justify-center font-black">M</div>
            <div>
              <h2 class="font-black text-gray-900">Coach Maria</h2>
              <p class="text-xs text-green-600 font-bold">Refinement Specialist • Online</p>
            </div>
          </div>

          <div class="flex-1 overflow-y-auto p-8 space-y-6 bg-gray-50/50" ref="box">
            <div v-for="m in messages" :key="m.time" class="flex" :class="m.from === 'user' ? 'justify-end' : 'justify-start'">
              <div class="max-w-[70%] p-4 rounded-3xl shadow-sm text-sm" :class="m.from === 'user' ? 'bg-[#188440] text-white rounded-tr-none' : 'bg-white text-gray-800 border rounded-tl-none font-medium'">
                {{ m.text }}
              </div>
            </div>
          </div>

          <form @submit.prevent="send" class="p-6 bg-white border-t flex gap-4">
            <input v-model="input" type="text" placeholder="Discuss your technical form..." class="flex-1 px-6 py-4 bg-gray-100 border-none rounded-2xl focus:ring-2 focus:ring-[#188440]">
            <button class="bg-[#188440] text-white px-8 py-4 rounded-2xl font-bold hover:bg-green-700 transition">Send</button>
          </form>
        </div>
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { apiService } from '../services/api'
const input = ref('')
const messages = ref([])
const nav = [{ label: 'Mastery Dashboard', name: 'Dashboard', path: '/', emoji: '📈' }, { label: 'Accuracy Lab', name: 'Camera', path: '/camera', emoji: '📷' }, { label: 'Refinement Logs', name: 'SessionLog', path: '/sessionlog', emoji: '📋' }, { label: 'Coach Chat', name: 'Chat', path: '/chat', emoji: '💬' }]
const send = async () => { if(!input.value.trim()) return; await apiService.sendMessage({text: input.value}); input.value = ''; load(); }
const load = async () => { const res = await apiService.getMessages(); messages.value = res.messages; }
onMounted(load)
const logout = () => { localStorage.removeItem('user'); window.location.href = '/login'; }
</script>