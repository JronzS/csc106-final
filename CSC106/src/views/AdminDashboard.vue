<template>
  <div class="min-h-screen bg-gray-900 text-white font-sans flex flex-col">
    <header class="bg-black border-b border-gray-800 p-6 flex justify-between items-center">
      <h1 class="text-2xl font-serif text-[#188440]">Refine Admin Console</h1>
      <button @click="logout" class="text-gray-400 hover:text-white">Exit System</button>
    </header>

    <div class="flex flex-1">
      <aside class="w-64 bg-black border-r border-gray-800 p-6 space-y-4">
        <div class="p-3 bg-[#188440]/10 text-[#188440] rounded-lg font-bold border border-[#188440]/20">System Stats</div>
        <div class="p-3 hover:bg-gray-800 rounded-lg cursor-pointer transition">User Management</div>
        <div class="p-3 hover:bg-gray-800 rounded-lg cursor-pointer transition">Drill Configuration</div>
      </aside>

      <main class="flex-1 p-10 bg-[#0a0a0a]">
        <div class="grid grid-cols-1 md:grid-cols-3 gap-8 mb-12">
          <div class="bg-gray-900 p-8 rounded-3xl border border-gray-800 shadow-2xl">
            <p class="text-gray-500 text-xs font-bold uppercase tracking-widest mb-2">Total Practitioners</p>
            <p class="text-5xl font-black">1,204</p>
          </div>
          <div class="bg-gray-900 p-8 rounded-3xl border border-gray-800 shadow-2xl">
            <p class="text-gray-500 text-xs font-bold uppercase tracking-widest mb-2">Avg. System Precision</p>
            <p class="text-5xl font-black text-[#188440]">88.4%</p>
          </div>
          <div class="bg-gray-900 p-8 rounded-3xl border border-gray-800 shadow-2xl">
            <p class="text-gray-500 text-xs font-bold uppercase tracking-widest mb-2">Active Staff</p>
            <p class="text-5xl font-black text-[#facc15]">14</p>
          </div>
        </div>

        <h2 class="text-2xl font-bold mb-6">Manage Mastery Drills</h2>
        <div class="bg-gray-900 rounded-3xl border border-gray-800 overflow-hidden">
          <table class="w-full text-left">
            <thead class="bg-black border-b border-gray-800">
              <tr>
                <th class="p-6 text-gray-500 text-xs uppercase font-black">Drill Title</th>
                <th class="p-6 text-gray-500 text-xs uppercase font-black">Target Precision</th>
                <th class="p-6 text-gray-500 text-xs uppercase font-black">Status</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-gray-800">
              <tr class="hover:bg-gray-800/30 transition">
                <td class="p-6 font-bold">Finger Spacing Technique</td>
                <td class="p-6">95%</td>
                <td class="p-6"><span class="text-green-500 bg-green-500/10 px-3 py-1 rounded-full text-xs">Live</span></td>
              </tr>
            </tbody>
          </table>
        </div>
      </main>
    </div>
  </div>
</template>

<script setup>
const logout = () => { localStorage.removeItem('user'); window.location.href = '/login'; }
</script>