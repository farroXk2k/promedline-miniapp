# ProMedLine - Telegram Mini App

Полнофункциональное приложение для заказа медицинских услуг, интегрированное в Telegram Mini App.

## 🎯 Особенности

- ✅ Telegram Mini App интеграция с аутентификацией
- ✅ Vue 3 + Vuex для управления состоянием
- ✅ Flask backend с PostgreSQL БД
- ✅ HMAC-SHA256 верификация от Telegram
- ✅ Кросс-платформная поддержка
- ✅ Полная CORS поддержка

## 🚀 Быстрый старт

### macOS / Linux
```bash
chmod +x start.sh
./start.sh
```

### Windows
```bash
start.bat
```

Или запустите компоненты отдельно:

### Запуск Backend (Flask)
```bash
cd backend
pip install -r requirements.txt
python app.py
```
Backend будет доступен на `http://localhost:5000`

### Запуск Frontend (Vue)
```bash
cd pro-med-line
npm install
npm run serve
```
Frontend будет доступен на `http://localhost:8080`

## 📱 Telegram Bot

- **Bot Username**: @promedlinetest_bot
- **Bot Token**: 8495629733:AAG_p0pi7B4aalvOB5I2siwN-uKxf2ZXI_A

## 📚 Документация

- [Полная документация по Telegram интеграции](./TELEGRAM_SETUP.md)
- [Backend API документация](./backend/API.md)
- [Frontend компоненты](./pro-med-line/README.md)

## 🏗️ Структура проекта

```
proMedLine-main/
├── backend/                 # Flask API
│   ├── app.py              # Основное приложение
│   ├── requirements.txt     # Python зависимости
│   └── __pycache__/
├── pro-med-line/            # Vue 3 Frontend
│   ├── src/
│   │   ├── App.vue
│   │   ├── main.js
│   │   ├── components/
│   │   ├── router/
│   │   ├── store/
│   │   └── assets/
│   ├── public/
│   ├── package.json
│   └── vue.config.js
├── start.sh                 # Скрипт запуска (Unix)
├── start.bat                # Скрипт запуска (Windows)
├── TELEGRAM_SETUP.md        # Документация Telegram интеграции
└── README.md                # Этот файл
```

## 🔧 Требования

- **Node.js** 14+
- **Python** 3.8+
- **PostgreSQL** 12+
- **npm** или **yarn**

## 📦 Технологии

### Frontend
- Vue 3
- Vue Router 4
- Vuex 4
- Vuelidate
- vue-tg (Telegram Plugin)

### Backend
- Flask
- SQLAlchemy
- PostgreSQL
- Flask-CORS
- Flask-Migrate

## 🔐 Безопасность

Все данные от Telegram подтверждаются через HMAC-SHA256 подпись используя Bot Token. Это гарантирует что данные действительно пришли от Telegram.

## 📞 API Endpoints

### Аутентификация
- `POST /api/telegram/login` - Вход через Telegram

### Пользователи
- `GET /api/telegram/user/<telegram_id>` - Получить данные пользователя
- `POST /api/telegram/user/<telegram_id>` - Обновить данные пользователя

### Заказы
- `GET /orders` - Получить заказы пользователя
- `GET /orders/<order_id>` - Получить детали заказа
- `POST /submit-lead` - Создать новый заказ

## 🐛 Решение проблем

### Port already in use
```bash
# macOS/Linux - узнайте PID и убейте процесс
lsof -i :5000
kill -9 <PID>

# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

### Database connection error
Убедитесь что PostgreSQL запущен и учетные данные верны в `backend/app.py`

### Frontend не загружается
Проверьте что backend запущен и CORS включен

## 🚢 Развертывание

Для development:
```bash
npm run serve          # Frontend
python app.py          # Backend
```

Для production:
```bash
npm run build          # Build frontend
gunicorn app:app       # Запустить backend через gunicorn
```

## 📝 Лицензия

ProMedLine © 2026

## 👨‍💼 Автор

Разработано для медицинской клиники ProMedLine

---

**Примечание**: Приложение требует запуска обоих серверов (frontend и backend) для полной работы.
# promedline-miniapp
# promedline-miniapp
# promedline-miniapp
