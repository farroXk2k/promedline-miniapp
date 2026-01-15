<template>
  <div class="telegram-auth">
    <div v-if="loading" class="loading">
      <p>Загрузка...</p>
    </div>
    <div v-else-if="user" class="user-info">
      <h2>Добро пожаловать!</h2>
      <p v-if="user.first_name">Привет, {{ user.first_name }}!</p>
      <button @click="logout">Выход</button>
    </div>
    <div v-else class="auth-required">
      <p>Приложение доступно только в Telegram</p>
    </div>
  </div>
</template>

<script>
import { mapState, mapActions } from 'vuex';

export default {
  name: 'TelegramAuth',
  computed: {
    ...mapState('auth', ['user', 'loading', 'error'])
  },
  methods: {
    ...mapActions('auth', ['logout'])
  },
  mounted() {
    if (!this.user && typeof window !== 'undefined' && window.Telegram) {
      const tg = window.Telegram.WebApp;
      this.$store.dispatch('auth/telegramLogin', {
        initData: tg.initData,
        startParam: tg.startParam
      });
    }
  }
}
</script>

<style scoped>
.telegram-auth {
  padding: 20px;
  text-align: center;
}

.loading, .auth-required {
  padding: 40px 20px;
}

.user-info {
  padding: 20px;
  background: #f0f0f0;
  border-radius: 8px;
  margin: 20px 0;
}

button {
  padding: 10px 20px;
  background: #0088cc;
  color: white;
  border: none;
  border-radius: 5px;
  cursor: pointer;
  font-size: 16px;
}

button:hover {
  background: #0066aa;
}
</style>
