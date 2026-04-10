<template>
  <div id="app" :class="theme">
    <el-container class="app-container">
      <!-- 侧边栏 -->
      <el-aside 
        :width="sidebarCollapsed ? '64px' : '240px'" 
        class="app-sidebar"
      >
        <div class="logo">
          <span v-if="!sidebarCollapsed" class="logo-text">网络流量监控系统</span>
          <span v-else class="logo-text-collapsed">NetMon</span>
        </div>
        
        <el-menu
          :default-active="activeMenu"
          :collapse="sidebarCollapsed"
          router
          class="sidebar-menu"
        >
          <template v-for="route in menuRoutes" :key="route.name">
            <el-menu-item :index="route.path">
              <el-icon>
                <component :is="route.meta?.icon" />
              </el-icon>
              <template #title>{{ route.meta?.title }}</template>
            </el-menu-item>
          </template>
        </el-menu>
      </el-aside>

      <!-- 主内容区 -->
      <el-container>
        <!-- 顶部导航 -->
        <el-header class="app-header">
          <div class="header-left">
            <el-button
              :icon="sidebarCollapsed ? 'Expand' : 'Fold'"
              circle
              @click="toggleSidebar"
            />
            <el-breadcrumb separator="/" class="breadcrumb">
              <el-breadcrumb-item>网络流量监控系统</el-breadcrumb-item>
              <el-breadcrumb-item>{{ currentRoute?.meta?.title }}</el-breadcrumb-item>
            </el-breadcrumb>
          </div>
          
          <div class="header-right">
            <el-tag 
              :type="websocketConnected ? 'success' : 'danger'" 
              size="small"
            >
              {{ websocketConnected ? '实时连接正常' : '连接断开' }}
            </el-tag>
            
            <el-dropdown>
              <span class="user-info">
                <el-avatar :size="32" :src="userAvatar" />
                <span class="username">管理员</span>
              </span>
              <template #dropdown>
                <el-dropdown-menu>
                  <el-dropdown-item>个人中心</el-dropdown-item>
                  <el-dropdown-item>系统设置</el-dropdown-item>
                  <el-dropdown-item divided>退出登录</el-dropdown-item>
                </el-dropdown-menu>
              </template>
            </el-dropdown>
          </div>
        </el-header>

        <!-- 页面内容 -->
        <el-main class="app-main">
          <el-scrollbar>
            <router-view v-slot="{ Component }">
              <transition name="fade" mode="out-in">
                <component :is="Component" />
              </transition>
            </router-view>
          </el-scrollbar>
        </el-main>
      </el-container>
    </el-container>
  </div>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAppStore } from '@/stores'
import defaultAvatar from '@/assets/default-avatar.png'

const route = useRoute()
const router = useRouter()
const appStore = useAppStore()

const userAvatar = ref(defaultAvatar)

// 计算属性
const sidebarCollapsed = computed(() => appStore.sidebarCollapsed)
const theme = computed(() => appStore.theme)
const websocketConnected = computed(() => appStore.websocketConnected)
const currentRoute = computed(() => route)
const activeMenu = computed(() => route.path)

// 菜单路由
const menuRoutes = computed(() => {
  return router.getRoutes().filter(route => 
    route.meta?.title && route.path !== '/'
  )
})

// 方法
const toggleSidebar = () => {
  appStore.toggleSidebar()
}
</script>

<style lang="scss" scoped>
.app-container {
  height: 100vh;
  overflow: hidden;
}

.app-sidebar {
  background-color: #001529;
  border-right: 1px solid #f0f0f0;
  transition: width 0.3s ease;
  overflow: hidden;
  
  .logo {
    height: 60px;
    display: flex;
    align-items: center;
    justify-content: center;
    background-color: #002140;
    color: white;
    font-size: 18px;
    font-weight: bold;
    white-space: nowrap;
    overflow: hidden;
    
    .logo-text {
      padding: 0 10px;
    }
    
    .logo-text-collapsed {
      font-size: 16px;
    }
  }
  
  .sidebar-menu {
    border-right: none;
    height: calc(100vh - 60px);
    background-color: #001529;
    
    :deep(.el-menu-item) {
      color: rgba(255, 255, 255, 0.65);
      
      &.is-active {
        color: #fff;
        background-color: #1890ff;
      }
      
      &:hover {
        background-color: #001d3d;
      }
    }
    
    :deep(.el-sub-menu__title) {
      color: rgba(255, 255, 255, 0.65);
      
      &:hover {
        background-color: #001d3d;
      }
    }
  }
}

.app-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 20px;
  background-color: #fff;
  border-bottom: 1px solid #f0f0f0;
  height: 60px;
  
  .header-left {
    display: flex;
    align-items: center;
    gap: 20px;
    
    .breadcrumb {
      font-size: 16px;
    }
  }
  
  .header-right {
    display: flex;
    align-items: center;
    gap: 20px;
    
    .user-info {
      display: flex;
      align-items: center;
      gap: 8px;
      cursor: pointer;
      
      .username {
        font-size: 14px;
      }
    }
  }
}

.app-main {
  padding: 20px;
  background-color: #f0f2f5;
  height: calc(100vh - 60px);
  
  :deep(.el-scrollbar) {
    height: 100%;
  }
}

// 过渡动画
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.3s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>