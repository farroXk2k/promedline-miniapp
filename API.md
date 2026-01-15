# 📚 ProMedLine API Documentation

Полная документация API для Telegram Mini App.

## 🔐 Телеграм API

### 1. Login - Вход пользователя

Аутентификация через Telegram. Верифицирует initData и создает/обновляет пользователя в БД.

**Endpoint**: `POST /api/telegram/login`

**Headers**:
```
Content-Type: application/json
```

**Body**:
```json
{
  "initData": "query_id=AAGy_QVMQB...",
  "startParam": "referral_code_123"
}
```

**Response (200 OK)**:
```json
{
  "user": {
    "id": 1,
    "telegram_user_id": 123456789,
    "first_name": "John",
    "last_name": "Doe",
    "username": "johndoe",
    "full_name": "John Doe",
    "phone": "+1234567890",
    "address": "123 Main St",
    "birth_date": "1990-01-01",
    "balance": 0
  }
}
```

**Response (401 Unauthorized)**:
```json
{
  "error": "Invalid Telegram data"
}
```

**Examples**:
```javascript
// JavaScript
const response = await fetch('http://localhost:5000/api/telegram/login', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    initData: window.Telegram.WebApp.initData,
    startParam: window.Telegram.WebApp.startParam
  })
});

const data = await response.json();
console.log(data.user);
```

```python
# Python
import requests

response = requests.post(
    'http://localhost:5000/api/telegram/login',
    json={
        'initData': telegram_init_data,
        'startParam': start_param
    }
)

user = response.json()['user']
print(user)
```

---

## 👤 User Endpoints

### 2. Get User - Получить данные пользователя

Получить информацию конкретного пользователя по telegram_id.

**Endpoint**: `GET /api/telegram/user/<telegram_id>`

**Parameters**:
- `telegram_id` (path, required) - Telegram ID пользователя

**Response (200 OK)**:
```json
{
  "id": 1,
  "telegram_user_id": 123456789,
  "full_name": "John Doe",
  "phone": "+1234567890",
  "address": "123 Main St",
  "birth_date": "1990-01-01",
  "balance": 0
}
```

**Response (404 Not Found)**:
```json
{
  "error": "User not found"
}
```

**Examples**:
```javascript
const telegramId = 123456789;
const response = await fetch(
  `http://localhost:5000/api/telegram/user/${telegramId}`
);
const user = await response.json();
```

---

### 3. Update User - Обновить данные пользователя

Обновить информацию пользователя.

**Endpoint**: `POST /api/telegram/user/<telegram_id>`

**Parameters**:
- `telegram_id` (path, required) - Telegram ID пользователя

**Body**:
```json
{
  "phone": "+1234567890",
  "full_name": "John Doe Updated",
  "address": "456 Oak St",
  "birth_date": "1990-01-01"
}
```

**Response (200 OK)**:
```json
{
  "message": "User updated successfully",
  "user": {
    "id": 1,
    "telegram_user_id": 123456789,
    "full_name": "John Doe Updated",
    "phone": "+1234567890",
    "address": "456 Oak St",
    "birth_date": "1990-01-01",
    "balance": 0
  }
}
```

**Response (404 Not Found)**:
```json
{
  "error": "User not found"
}
```

**Response (400 Bad Request)**:
```json
{
  "error": "Invalid date format"
}
```

**Examples**:
```javascript
const telegramId = 123456789;
const response = await fetch(
  `http://localhost:5000/api/telegram/user/${telegramId}`,
  {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      phone: '+9876543210',
      full_name: 'Jane Doe',
      address: '789 Pine St',
      birth_date: '1995-06-15'
    })
  }
);

const result = await response.json();
console.log(result.user);
```

---

## 📋 Orders Endpoints

### 4. Submit Order - Создать новый заказ

Создать новый заказ с данными пользователя и услугами.

**Endpoint**: `POST /submit-lead`

**Headers**:
```
Content-Type: application/json
```

**Body**:
```json
{
  "formData": {
    "name": "John Doe",
    "phone": "+1234567890",
    "address": "123 Main St",
    "dateOfBirth": "1990-01-01"
  },
  "cartItems": [
    {
      "id": 1,
      "name": "Консультация врача",
      "price": 50,
      "quantity": 1
    },
    {
      "id": 2,
      "name": "Анализ крови",
      "price": 30,
      "quantity": 2
    }
  ]
}
```

**Response (200 OK)**:
```json
{
  "message": "Lead successfully submitted",
  "order_id": 123
}
```

**Response (400 Bad Request)**:
```json
{
  "error": "Invalid data"
}
```

**Examples**:
```javascript
const response = await fetch(
  'http://localhost:5000/submit-lead',
  {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      formData: {
        name: 'John Doe',
        phone: '+1234567890',
        address: '123 Main St',
        dateOfBirth: '1990-01-01'
      },
      cartItems: [
        { id: 1, name: 'Service 1', price: 50, quantity: 1 }
      ]
    })
  }
);

const data = await response.json();
console.log('Order ID:', data.order_id);
```

---

### 5. Get Orders - Получить список заказов

Получить все заказы пользователя.

**Endpoint**: `GET /orders`

**Query Parameters**:
- `telegram_user_id` (required) - Telegram ID пользователя

**Response (200 OK)**:
```json
[
  {
    "id": 1,
    "number": 1,
    "status": "Новый",
    "date": "2024-01-15",
    "total": 110.00
  },
  {
    "id": 2,
    "number": 2,
    "status": "Обработан",
    "date": "2024-01-14",
    "total": 75.50
  }
]
```

**Response (404 Not Found)**:
```json
{
  "error": "User not found"
}
```

**Examples**:
```javascript
const telegramId = 123456789;
const response = await fetch(
  `http://localhost:5000/orders?telegram_user_id=${telegramId}`
);
const orders = await response.json();
console.log(orders);
```

---

### 6. Get Order Details - Получить детали заказа

Получить подробную информацию о конкретном заказе.

**Endpoint**: `GET /orders/<order_id>`

**Query Parameters**:
- `telegram_user_id` (required) - Telegram ID пользователя

**Response (200 OK)**:
```json
{
  "id": 1,
  "number": 1,
  "date": "15.01.2024",
  "status": "Новый",
  "services": [
    {
      "id": 1,
      "name": "Консультация врача",
      "price": 50,
      "quantity": 1
    },
    {
      "id": 2,
      "name": "Анализ крови",
      "price": 30,
      "quantity": 2
    }
  ],
  "total": 110.00
}
```

**Response (404 Not Found)**:
```json
{
  "error": "Order not found or unauthorized"
}
```

**Examples**:
```javascript
const telegramId = 123456789;
const orderId = 1;
const response = await fetch(
  `http://localhost:5000/orders/${orderId}?telegram_user_id=${telegramId}`
);
const orderDetails = await response.json();
console.log(orderDetails);
```

---

## 🔄 Data Flow Diagrams

### Login Flow
```
Telegram Web App
    ↓
initData (signed)
    ↓
POST /api/telegram/login
    ↓
verify_telegram_init_data()
    ↓
HMAC-SHA256 verification
    ↓
Create/Update User in DB
    ↓
Return User Object
    ↓
Save to localStorage
    ↓
Set to Vuex Store
```

### Order Creation Flow
```
User submits form
    ↓
POST /submit-lead
    ↓
Validate data
    ↓
Create User (if not exists)
    ↓
Create Order
    ↓
Create UserOrder relationship
    ↓
Return Order ID
    ↓
Show confirmation
```

---

## 🔒 Security Notes

1. **Telegram Data Verification**
   - Все данные от Telegram подтверждаются HMAC-SHA256
   - Используется Bot Token как secret key
   - Невозможно подделать данные без Bot Token

2. **CORS**
   - Настроен для localhost и production домена
   - Не разрешены cross-origin requests с других доменов

3. **SQL Injection**
   - Используется SQLAlchemy ORM
   - Параметризованные запросы
   - Защита встроена

---

## ⚡ Rate Limiting (Future)

Рекомендуется добавить:
- 100 requests/minute для неавторизованных
- 1000 requests/minute для авторизованных
- 10 requests/minute для POST endpoints

---

## 📊 Database Schema

```sql
-- Users Table
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    telegram_user_id BIGINT UNIQUE,
    phone VARCHAR(16) NOT NULL,
    full_name VARCHAR(100) NOT NULL,
    address TEXT,
    birth_date DATE,
    balance INTEGER,
    referral_id INTEGER REFERENCES users(id)
);

-- Orders Table
CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    created_at TIMESTAMP DEFAULT NOW(),
    amount NUMERIC(10, 2) NOT NULL,
    services TEXT NOT NULL,
    status VARCHAR(50) DEFAULT 'Новый'
);

-- UserOrders Table (Many-to-Many)
CREATE TABLE user_orders (
    user_id INTEGER PRIMARY KEY REFERENCES users(id),
    order_id INTEGER PRIMARY KEY REFERENCES orders(id)
);
```

---

## 🚀 Version History

- **v1.0.0** (2026-01-15) - Initial release with Telegram Mini App integration

---

Документация обновлена: 15 января 2026 г.
