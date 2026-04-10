import { createRouter, createWebHistory, RouteRecordRaw } from 'vue-router'

const routes: Array<RouteRecordRaw> = [
  {
    path: '/',
    name: 'Home',
    redirect: '/dashboard',
  },
  {
    path: '/dashboard',
    name: 'Dashboard',
    component: () => import('@/views/Dashboard.vue'),
    meta: {
      title: '实时全景画像',
      icon: 'DataAnalysis',
    },
  },
  {
    path: '/map',
    name: 'AttackMap',
    component: () => import('@/views/AttackMap.vue'),
    meta: {
      title: '安全态势感知',
      icon: 'MapLocation',
    },
  },
  {
    path: '/investigator',
    name: 'TrafficInvestigator',
    component: () => import('@/views/TrafficInvestigator.vue'),
    meta: {
      title: '流量取证分析',
      icon: 'Search',
    },
  },
  {
    path: '/settings',
    name: 'Settings',
    component: () => import('@/views/Settings.vue'),
    meta: {
      title: '系统设置',
      icon: 'Setting',
    },
  },
  {
    path: '/:pathMatch(.*)*',
    name: 'NotFound',
    component: () => import('@/views/NotFound.vue'),
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

// 路由守卫
router.beforeEach((to, from, next) => {
  // 设置页面标题
  if (to.meta.title) {
    document.title = `${to.meta.title} - 网络流量监控系统`
  }
  next()
})

export default router