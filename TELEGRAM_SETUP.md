# ProMedLine Telegram Mini App

Интеграция проекта ProMedLine в Telegram Mini App с полной поддержкой аутентификации.

## 🚀 Что изменилось

### Frontend (Vue 3)
- ✅ Включен `VueTelegramPlugin` в `main.js`
- ✅ Обновлен `App.vue` для инициализации Telegram Web App
- ✅ Добавлен компонент `TelegramAuth.vue` для управления аутентификацией
- ✅ Обновлен `store/auth.js` с новым `telegramLogin` action
- ✅ Обновлен `public/index.html` для поддержки Telegram

### Backend (Flask)
- ✅ Добавлена верификация подписей Telegram (`verify_telegram_init_data`)
- ✅ Новый маршрут `/api/telegram/login` для входа через Telegram
- ✅ Новые маршруты для получения и обновления данных пользователя
- ✅ Обновлены зависимости в `requirements.txt`

## 📋 Данные бота

```
Bot Token: 8495629733:AAG_p0pi7B4aalvOB5I2siwN-uKxf2ZXI_A
Bot Username: @promedlinetest_bot
```

## 🔧 Установка и запуск

### Backend

1. Установите зависимости:
```bash
cd backend
pip install -r requirements.txt
```

2. Запустите сервер (порт 5000):
```bash
python app.py
```

Сервер будет доступен на `http://localhost:5000`

### Frontend

1. Установите зависимости:
```bash
cd pro-med-line
npm install
```

2. Запустите dev сервер (порт 8080):
```bash
npm run serve
```

3. Для production сборки:
```bash
npm run build
```

## 🔗 Настройка в Telegram

### Шаг 1: Убедитесь что бот запущен и frontend скомпилирован

### Шаг 2: В BotFather (@BotFather) для бота @promedlinetest_bot:

1. Выберите команду `/setmenubutton`
2. Установите меню кнопку для открытия Mini App
3. Выберите вариант с inline кнопкой

### Шаг 3: Используя BotFather, выполните:
```
/setinline @promedlinetest_bot
/setinlinegeo @promedlinetest_bot
```

### Шаг 4: Откройте бота и нажмите на кнопку Mini App

## 📡 API Endpoints

### Аутентификация Telegram
```
POST /api/telegram/login
Content-Type: application/json

{
  "initData": "<telegram_init_data>",
  "startParam": "<optional_start_param>"
}

Response:
{
  "user": {
    "id": 1,
    "telegram_user_id": 123456789,
    "first_name": "John",
    "full_name": "John Doe",
    "phone": "+1234567890",
    "address": "...",
    "balance": 0
  }
}
```

### Получить пользователя
```
GET /api/telegram/user/<telegram_id>
```

### Обновить пользователя
```
POST /api/telegram/user/<telegram_id>
Content-Type: application/json

{
  "phone": "+1234567890",
  "full_name": "John Doe",
  "address": "...",
  "birth_date": "1990-01-01"
}
```

## 🔐 Безопасность

Все данные от Telegram проверяются через HMAC-SHA256 верификацию используя Bot Token.

## 🐛 Troubleshooting

### Ошибка: "Invalid Telegram data"
- Убедитесь что `TELEGRAM_BOT_TOKEN` верный в `backend/app.py`
- Проверьте что frontend отправляет корректный `initData`

### Ошибка: "User not found"
- Проверьте что база данных подключена
- Убедитесь что пользователь существует в БД

### Frontend не загружается
- Проверьте что backend запущен на `http://localhost:5000`
- Проверьте CORS настройки в `backend/app.py`

## 📝 Структура проекта

```
proMedLine-main/
├── backend/
│   ├── app.py              # Flask приложение с Telegram интеграцией
│   ├── requirements.txt    # Python зависимости
│   └── __pycache__/
├── pro-med-line/
│   ├── src/
│   │   ├── App.vue         # Главный компонент с Telegram инициализацией
│   │   ├── main.js         # Точка входа с VueTelegramPlugin
│   │   ├── components/
│   │   │   ├── TelegramAuth.vue   # Новый компонент аутентификации
│   │   │   └── ...
│   │   ├── router/
│   │   ├── store/
│   │   │   └── auth.js     # Обновлен с telegramLogin action
│   │   └── assets/
│   ├── public/
│   │   └── index.html      # Обновлен для Telegram
│   ├── package.json
│   ├── vue.config.js
│   └── babel.config.js
└── README.md
```

## 🎯 Следующие шаги

1. Протестируйте логин через Telegram
2. Обновите компоненты для использования данных пользователя из auth store
3. Добавьте обработку ошибок аутентификации
4. Развертните приложение на production сервер
5. Обновите ссылку на Mini App в BotFather

## 📞 Контакты

- Bot Username: @promedlinetest_bot
- Support: Свяжитесь с администратором
