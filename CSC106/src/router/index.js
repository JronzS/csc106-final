import { createRouter, createWebHistory } from 'vue-router'
import { authGuard } from '../guards/auth'

const routes = [
  // ─── PUBLIC ───────────────────────────────────────────────
  {
    path: '/login',
    name: 'Login',
    component: () => import('../views/login.vue'),
    meta: { requiresAuth: false }
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('../views/register.vue'),
    meta: { requiresAuth: false }
  },

  // ─── STUDENT ──────────────────────────────────────────────
  {
    path: '/',
    name: 'Dashboard',
    component: () => import('../views/Dashboard.vue'),
    meta: { requiresAuth: true, role: 'student' }
  },
  {
    path: '/learning',
    name: 'Learning',
    component: () => import('../views/learning.vue'),
    meta: { requiresAuth: true, role: 'student' }
  },
  {
    path: '/camera',
    name: 'Camera',
    component: () => import('../views/camera.vue'),
    meta: { requiresAuth: true, role: 'student' }
  },
  {
    path: '/chat',
    name: 'Chat',
    component: () => import('../views/chat.vue'),
    meta: { requiresAuth: true }
  },
  {
    path: '/sessionlog',
    name: 'SessionLog',
    component: () => import('../views/sessionlog.vue'),
    meta: { requiresAuth: true, role: 'student' }
  },

  // ─── STAFF ────────────────────────────────────────────────
  {
    path: '/staff',
    name: 'StaffDashboard',
    component: () => import('../views/StaffDashboard.vue'),
    meta: { requiresAuth: true, role: 'staff' }
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach((to, from, next) => {
  const user = JSON.parse(localStorage.getItem('user') || 'null')

  // Public routes
  if (!to.meta.requiresAuth) return next()

  // Not logged in
  if (!user) return next('/login')

  // Role-based protection
  if (to.meta.role && user.role !== to.meta.role) {
    // Staff trying to access student routes
    if (user.role === 'staff') return next('/staff')
    // Student trying to access staff routes
    return next('/')
  }

  next()
})

export default router
