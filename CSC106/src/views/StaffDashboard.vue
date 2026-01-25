<template>
  <div class="min-h-screen bg-gray-50 font-sans">
    <nav class="bg-white border-b p-6 shadow-sm flex justify-between items-center sticky top-0 z-50">
      <h1 class="text-2xl font-serif text-[#188440]">
        Staff Panel: Practitioner Oversight
      </h1>
      <button
        @click="logout"
        class="text-gray-600 hover:text-red-600 font-bold"
      >
        Logout
      </button>
    </nav>

    <main class="p-8 max-w-7xl mx-auto">
      <div class="bg-white rounded-2xl shadow border overflow-hidden">
        <table class="w-full text-left">
          <thead class="bg-gray-50 border-b">
            <tr>
              <th class="p-4 text-xs font-bold text-gray-500 uppercase tracking-widest">
                Practitioner
              </th>
              <th class="p-4 text-xs font-bold text-gray-500 uppercase tracking-widest">
                Assessment Sign
              </th>
              <th class="p-4 text-xs font-bold text-gray-500 uppercase tracking-widest">
                Precision Score
              </th>
              <th class="p-4 text-xs font-bold text-gray-500 uppercase tracking-widest">
                Timestamp
              </th>
            </tr>
          </thead>

          <tbody v-if="logs.length">
            <tr
              v-for="log in logs"
              :key="log.date"
              class="border-b hover:bg-green-50 transition-colors"
            >
              <td class="p-4 font-bold text-gray-800">
                {{ log.patient }}
              </td>
              <td class="p-4 text-gray-600 capitalize">
                {{ log.sign }}
              </td>
              <td class="p-4">
                <span
                  :class="
                    log.accuracy > 90
                      ? 'bg-green-100 text-green-700'
                      : 'bg-orange-100 text-orange-700'
                  "
                  class="px-3 py-1 rounded-full font-bold text-sm"
                >
                  {{ log.accuracy }}%
                </span>
              </td>
              <td class="p-4 text-gray-400 text-xs">
                {{ new Date(log.date).toLocaleString() }}
              </td>
            </tr>
          </tbody>

          <tbody v-else>
            <tr>
              <td colspan="4" class="p-6 text-center text-gray-500">
                No session logs available.
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { apiService } from '../services/api'



const logs = ref<any[]>([])

onMounted(async () => {
  try {
    const res = await apiService.getSessions(1)
    logs.value = res.sessions.map((s: any) => ({
      patient: 'User #1',
      sign: s.sign_practiced,
      accuracy: s.accuracy,
      date: s.date
    }))
  } catch (e) {
    console.error('Failed to load logs', e)
  }
})

const logout = () => {
  localStorage.removeItem('user')
  window.location.href = '/'
}
</script>
