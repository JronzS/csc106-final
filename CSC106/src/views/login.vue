<template>
  <div class="min-h-screen flex items-center justify-center bg-gray-100 font-sans p-6">
    <div class="max-w-md w-full bg-white p-10 rounded-3xl shadow-2xl border-t-[6px] border-[#188440]">
      <div class="text-center mb-10">
        <h1 class="text-4xl font-serif text-[#188440] italic tracking-tighter">SignCare Refine</h1>
        <p class="text-gray-400 font-bold uppercase text-[10px] tracking-widest mt-2">Technical Mastery System</p>
      </div>

      <form @submit.prevent="handleLogin" class="space-y-6">
        <div>
          <label class="block text-xs font-black text-gray-500 uppercase mb-2">Practitioner Email</label>
          <input v-model="email" type="email" required 
            class="w-full p-4 bg-gray-50 border border-gray-200 rounded-2xl focus:ring-2 focus:ring-[#188440] transition-all outline-none">
        </div>
        <div>
          <label class="block text-xs font-black text-gray-500 uppercase mb-2">Secure Password</label>
          <input v-model="password" type="password" required 
            class="w-full p-4 bg-gray-50 border border-gray-200 rounded-2xl focus:ring-2 focus:ring-[#188440] transition-all outline-none">
        </div>
        
        <button type="submit" 
          class="w-full bg-[#188440] text-white py-5 rounded-2xl font-black shadow-xl hover:bg-green-700 transition transform hover:scale-[1.02] active:scale-95">
          Access Assessment Lab
        </button>
      </form>

      <div class="mt-8 pt-8 border-t border-gray-100 text-center">
        <p class="text-sm text-gray-500 font-medium">
          New practitioner? 
          <router-link to="/register" class="text-[#188440] font-black hover:underline ml-1">
            Register for Mastery →
          </router-link>
        </p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { apiService } from '../services/api'

const email = ref('')
const password = ref('')
const error = ref('')
const router = useRouter()

async function handleLogin() {
  try {
    const res = await apiService.login({
      email: email.value,
      password: password.value
    })

    localStorage.setItem('user', JSON.stringify(res.user))

    if (res.user.role === 'staff') {
      router.push('/staff')
    } else {
      router.push('/')
    }
  } catch (e) {
    error.value = 'Invalid credentials'
  }
}
</script>

