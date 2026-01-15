<!-- pro-med-line/src/App.vue -->
<template>
  <div id="app">
    <AppHeader />
    <router-view />
    <AppMenu />
  </div>
</template>

<script>
import AppHeader from './components/AppHeader.vue'
import AppMenu from './components/AppMenu.vue'

export default {
  created() {
    this.initTelegram();
    this.$store.dispatch('auth/initializeAuth');
  },
  methods: {
    initTelegram() {
      // Initialize Telegram Web App
      if (typeof window !== 'undefined' && window.Telegram && window.Telegram.WebApp) {
        const tg = window.Telegram.WebApp;
        
        // Expand the app to full height
        tg.expand();
        
        // Set main button if needed
        tg.MainButton.setText('Отправить');
        
        // Request user data
        const initData = tg.initData;
        const startParam = tg.startParam;
        
        if (initData) {
          // Send to backend for verification and user creation/update
          this.$store.dispatch('auth/telegramLogin', { 
            initData, 
            startParam 
          });
        }
      }
    }
  },
  name: 'App',
  components: {
    AppHeader,
    AppMenu
  }
}
</script>

<style>
@import '../public/static/css/style.css';
@import '../public/static/css/reset.css';

/* Add your global styles here */
</style>
