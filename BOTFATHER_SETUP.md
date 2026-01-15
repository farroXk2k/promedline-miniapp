# 🤖 Настройка Telegram Mini App в BotFather

Полная инструкция по настройке бота @promedlinetest_bot для запуска как Telegram Mini App.

## 📋 Информация о боте

- **Bot Username**: @promedlinetest_bot
- **Bot Token**: 8495629733:AAG_p0pi7B4aalvOB5I2siwN-uKxf2ZXI_A
- **BotFather Username**: @BotFather

## 🔧 Шаг за шагом

### 1. Откройте BotFather

В Telegram найдите и откройте чат с @BotFather

### 2. Выберите ваш бот

Напишите `/mybots` и выберите @promedlinetest_bot из списка

### 3. Установите Menu Button

1. Нажмите на кнопку "Menu Button"
2. Выберите опцию для установки меню кнопки
3. Нажмите "Edit Menu Button"
4. Выберите "Web App"
5. Введите текст кнопки: `📱 Открыть приложение`
6. Введите URL приложения: `http://localhost:8080` (для локальной разработки)

### 4. Установите Default Admin Rights

1. Вернитесь в меню бота
2. Выберите "Default Admin Rights"
3. Согласитесь с предложенными правами

### 5. Установите Keyboard Button

1. Вернитесь в меню бота
2. Выберите "Edit Keyboard"
3. Выберите "Web App"
4. Введите текст: `Приложение`
5. Введите URL: `http://localhost:8080`

### 6. Установите Start Parameter (опционально)

Если хотите обрабатывать различные начальные параметры:

1. В BotFather выберите "Bot Settings"
2. Выберите "Set Commands"
3. Добавьте команду `/start` с описанием

## 🌐 Для Production

Когда готовы к развертыванию:

1. Замените `http://localhost:8080` на ваш production URL (например, `https://app.promedline.com`)
2. Убедитесь что домен имеет валидный SSL сертификат
3. Обновите CORS settings в backend для production домена
4. Обновите API URL в `.env.local` frontend

## 📱 Команды для BotFather

Вот все команды которые может понадобиться использовать:

```
/start                    - Начать диалог
/mybots                   - Выбрать бота для редактирования
/setname                  - Установить имя бота
/setdescription          - Установить описание
/setshortdescription     - Установить краткое описание
/setcommands             - Установить список команд
/deletecommands          - Удалить команды
/setuserpic              - Установить аватар бота
/deleteuserpic           - Удалить аватар
/setdefault_admin_rights - Установить права администратора по умолчанию
/setdefault_member_rights- Установить права участника
/setalerts               - Установить уведомления
/setmenubutton           - Установить кнопку меню
/deletemenubutton        - Удалить кнопку меню
/setcommandscope         - Установить область команд
/deletecommandscope      - Удалить область команд
```

## 🔗 Ссылка для открытия приложения

После настройки, можно поделиться ссылкой:

```
https://t.me/promedlinetest_bot/app
```

Или с параметром:

```
https://t.me/promedlinetest_bot/app?startapp=referral_code
```

## 🧪 Тестирование

1. Откройте @promedlinetest_bot в Telegram
2. Нажмите кнопку "Открыть приложение"
3. Приложение должно открыться в режиме Mini App
4. Проверьте что аутентификация работает

## 🚀 Advanced Settings

### Установить Default Administrator Rights

Если бот нужен в группах с правами администратора:

1. В BotFather выберите "Default Admin Rights"
2. Выберите нужные права
3. Нажмите "Save Settings"

### Установить Inline Режим

Если нужна поддержка inline запросов:

1. Напишите `/setinline @promedlinetest_bot`
2. Выберите режим (на/выключить)
3. (Опционально) установите inline feedback: `/setinlinegeo`

## 📞 Полезные ссылки

- [Telegram Bot API Documentation](https://core.telegram.org/bots/api)
- [Telegram Web App Documentation](https://core.telegram.org/bots/webapps)
- [BotFather Commands](https://core.telegram.org/bots#botfather)

## ⚠️ Важные замечания

1. **HTTPS обязателен для production** - Telegram Mini Apps требуют HTTPS для production
2. **Локальное тестирование** - Для локальной разработки используйте `http://localhost:8080`
3. **URL должен быть доступен** - Убедитесь что URL доступен с интернета
4. **Bot Token в безопасности** - Никогда не делитесь bot token в публичных местах

## 🐛 Troubleshooting

### "Invalid Server Address"

Убедитесь что:
- URL доступен с интернета
- Используется HTTPS для production
- Нет ошибок в URL

### Приложение не открывается

1. Проверьте что Menu Button правильно установлен
2. Убедитесь что URL верный
3. Перезагрузите приложение Telegram
4. Очистите кэш Telegram

### Аутентификация не работает

1. Проверьте что backend запущен
2. Убедитесь что Bot Token верный
3. Проверьте CORS settings
4. Посмотрите console.log в DevTools

## 📝 Примечания

- Все изменения в BotFather применяются сразу
- Может потребоваться перезагрузка приложения Telegram
- Mini App работает только в Telegram для iOS 6.7+, Android 6.7+, Web версии

---

Документация обновлена: 15 января 2026 г.
