import { defineStore } from 'pinia'

export const useAppStore = defineStore('app', {
  state: () => ({
    sidebarCollapsed: false,
    theme: 'light',
    loading: false,
    websocketConnected: false,
  }),
  actions: {
    toggleSidebar() {
      this.sidebarCollapsed = !this.sidebarCollapsed
    },
    setTheme(theme: 'light' | 'dark') {
      this.theme = theme
      if (theme === 'dark') {
        document.documentElement.classList.add('dark')
      } else {
        document.documentElement.classList.remove('dark')
      }
    },
    setLoading(loading: boolean) {
      this.loading = loading
    },
    setWebSocketConnected(connected: boolean) {
      this.websocketConnected = connected
    },
  },
  persist: {
    key: 'app-store',
    paths: ['sidebarCollapsed', 'theme'],
  },
})