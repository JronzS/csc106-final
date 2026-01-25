<template>
  <div class="min-h-screen flex flex-col bg-white font-sans">
    <header class="bg-[#188440] border-b-[3px] border-[#facc15] h-24 flex items-center px-12">
      <h1 class="text-4xl text-white font-serif tracking-widest uppercase">SignCare Refine</h1>
    </header>

    <main class="flex-1 flex items-center justify-center p-8">
      <div class="w-full max-w-lg">
        <div class="text-center mb-10">
          <h2 class="text-4xl font-black text-gray-900">Create Practitioner Profile</h2>
          <p class="text-gray-500 mt-2 font-medium">Join the precision refinement ecosystem.</p>
        </div>

        <form @submit.prevent="submit" class="space-y-6">
          <input v-model="form.name" type="text" placeholder="Full Name" class="w-full p-4 bg-gray-50 border-gray-200 rounded-2xl focus:ring-[#188440]" required>
          <input v-model="form.email" type="email" placeholder="Professional Email" class="w-full p-4 bg-gray-50 border-gray-200 rounded-2xl focus:ring-[#188440]" required>
          <input v-model="form.password" type="password" placeholder="Secure Password" class="w-full p-4 bg-gray-50 border-gray-200 rounded-2xl focus:ring-[#188440]" required>
          
          <button type="submit" class="w-full py-5 bg-[#188440] text-white font-black rounded-2xl shadow-xl hover:bg-green-700 transition transform hover:scale-105">
            Register for Assessment
          </button>

          <p class="text-center text-sm text-gray-500 font-bold">
            Already registered? <router-link to="/login" class="text-[#188440] hover:underline">Sign In</router-link>
          </p>
        </form>
      </div>
    </main>
  </div>
</template>

<script setup>
import { reactive } from 'vue'
import { apiService } from '../services/api'
const form = reactive({ name: '', email: '', password: '' })
const submit = async () => { try { await apiService.register(form); window.location.href = '/login'; } catch (e) { alert(e.message) } }
</script>