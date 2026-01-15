# ✅ Telegram Mini App - Deployment Checklist

Полный чек-лист для успешного развертывания ProMedLine как Telegram Mini App.

## 📋 Pre-Development

- [ ] Создан Telegram Bot через @BotFather
- [ ] Bot Token получен: `8495629733:AAG_p0pi7B4aalvOB5I2siwN-uKxf2ZXI_A`
- [ ] Bot Username установлен: `@promedlinetest_bot`
- [ ] PostgreSQL база данных настроена и запущена
- [ ] Python 3.8+ установлен
- [ ] Node.js 14+ и npm установлены

## 🛠️ Development Setup

### Backend
- [ ] Клонирован репозиторий
- [ ] Перейдено в папку `backend`
- [ ] Создан virtual environment: `python -m venv venv`
- [ ] Активирован virtual environment
- [ ] Установлены зависимости: `pip install -r requirements.txt`
- [ ] Обновлен `app.py` с правильным Bot Token
- [ ] PostgreSQL подключение настроено в `app.py`
- [ ] Backend запускается без ошибок: `python app.py`
- [ ] Backend доступен на `http://localhost:5000`

### Frontend
- [ ] Перейдено в папку `pro-med-line`
- [ ] Установлены зависимости: `npm install`
- [ ] Создан/обновлен `.env.local` с API URL
- [ ] Frontend запускается без ошибок: `npm run serve`
- [ ] Frontend доступен на `http://localhost:8080`

## 🔐 Security & Configuration

- [ ] Bot Token безопасно хранится (не в git)
- [ ] Database пароль изменен с default
- [ ] CORS настроен для разработки
- [ ] Telegram init data верификация включена
- [ ] HTTPS будет использоваться для production

## 🧪 Testing

### Аутентификация
- [ ] Можно открыть бота в Telegram
- [ ] Mini App открывается при нажатии кнопки
- [ ] Telegram data правильно передается на frontend
- [ ] Backend верифицирует данные корректно
- [ ] Пользователь создается в БД при первом логине
- [ ] Повторный логин находит существующего пользователя

### Функциональность
- [ ] Можно просмотреть каталог услуг
- [ ] Можно добавить услуги в корзину
- [ ] Можно создать заказ
- [ ] Заказ сохраняется в БД
- [ ] Можно просмотреть историю заказов
- [ ] Можно обновить профиль пользователя

### API Endpoints
- [ ] `POST /api/telegram/login` работает
- [ ] `GET /api/telegram/user/<id>` работает
- [ ] `POST /api/telegram/user/<id>` работает
- [ ] `POST /submit-lead` работает
- [ ] `GET /orders` работает
- [ ] `GET /orders/<id>` работает

### Frontend Components
- [ ] TelegramAuth.vue компонент загружается
- [ ] App.vue инициализирует Telegram Web App
- [ ] Auth store работает корректно
- [ ] Компоненты получают данные пользователя из store

## 🔗 Telegram BotFather Configuration

- [ ] Menu Button установлен
  - [ ] Текст: "📱 Открыть приложение"
  - [ ] URL: (dev: `http://localhost:8080`, prod: `https://yourdomain.com`)
- [ ] Start Parameter обработана (если нужна)
- [ ] Commands установлены
- [ ] Bot Description обновлено
- [ ] Bot Short Description добавлено
- [ ] Bot Avatar установлен (опционально)

## 📊 Staging/Pre-Production

- [ ] Frontend скомпилирован для production: `npm run build`
- [ ] Build размер приемлем (< 1MB recommended)
- [ ] Backend запускается с production settings
- [ ] PostgreSQL правильно настроена на staging сервере
- [ ] Environment variables установлены корректно
- [ ] Логирование настроено
- [ ] Backup стратегия определена

## 🚀 Production Deployment

### Server Setup
- [ ] Production сервер настроен (VPS/Cloud)
- [ ] Domain зарегистрирован
- [ ] SSL сертификат установлен (Let's Encrypt)
- [ ] Nginx/Apache настроен как reverse proxy
- [ ] Firewall правила настроены

### Backend Production
- [ ] Flask заменен на gunicorn/uwsgi
- [ ] Количество workers правильно установлено
- [ ] PostgreSQL на production сервере
- [ ] Database backup настроен (daily)
- [ ] Error tracking настроен (e.g., Sentry)
- [ ] Логирование перенаправлено в файлы

### Frontend Production
- [ ] Build оптимизирован (minified, tree-shaken)
- [ ] Static файлы сжаты (gzip)
- [ ] CDN настроен (опционально)
- [ ] Cache headers установлены правильно

### Telegram Configuration
- [ ] Menu Button URL обновлен на production
- [ ] Bot Token обновлен если требуется
- [ ] Webhook настроена (если используется)
- [ ] Test бота проведен

### Monitoring & Maintenance
- [ ] Health check endpoints настроены
- [ ] Error alerts настроены
- [ ] Performance monitoring включено
- [ ] Database monitoring включено
- [ ] Regular backups проверены (restore test)

## 📝 Documentation

- [ ] README.md обновлен
- [ ] API документация полная
- [ ] Deployment инструкции написаны
- [ ] Troubleshooting guide создан
- [ ] Team обучена использовать систему

## 🎯 Post-Deployment

- [ ] Production приложение протестировано
- [ ] Users могут успешно логиниться
- [ ] Performance приемлема
- [ ] Error rate низкий
- [ ] Feedback от пользователей собран
- [ ] Hotfixes готовы если нужны

## 📞 Support & Maintenance

- [ ] Support процесс определен
- [ ] Issue tracking настроено
- [ ] Regular updates запланированы
- [ ] Security patches будут применяться своевременно
- [ ] Database maintenance schedule определен

---

## 🚨 Critical Items (Must Have)

1. ✅ Bot Token безопасно хранится
2. ✅ HTTPS для production
3. ✅ Database backup настроен
4. ✅ Telegram data верификация включена
5. ✅ Error handling и logging реализованы
6. ✅ CORS правильно настроен для production domain

---

## 📞 Useful Commands

```bash
# Backend
python app.py                           # Запустить dev сервер
gunicorn -w 4 -b 0.0.0.0:5000 app:app # Production сервер

# Frontend
npm run serve                           # Dev сервер
npm run build                           # Build для production
npm run lint                            # Проверить код

# Database
psql -U konstantinsolkin -d promedline  # Подключиться к БД
pg_dump -U user dbname > backup.sql    # Backup БД
psql -U user dbname < backup.sql       # Restore БД
```

---

Документация обновлена: 15 января 2026 г.
Версия: 1.0.0
