from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flask_migrate import Migrate
from sqlalchemy.exc import IntegrityError
import json
from datetime import datetime
import hmac
import hashlib
import urllib.parse

# Telegram Bot Token (будет загружен из переменных окружения)
TELEGRAM_BOT_TOKEN = '8495629733:AAG_p0pi7B4aalvOB5I2siwN-uKxf2ZXI_A'

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://konstantinsolkin:password@localhost/promedline'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)  # Initialize Migrate with the app and db

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    telegram_user_id = db.Column(db.BigInteger, unique=True)
    phone = db.Column(db.String(16), nullable=False)
    full_name = db.Column(db.String(100), nullable=False)
    address = db.Column(db.Text)
    birth_date = db.Column(db.Date)
    balance = db.Column(db.Integer)
    referral_id = db.Column(db.Integer, db.ForeignKey('users.id'))

class Order(db.Model):
    __tablename__ = 'orders'
    id = db.Column(db.Integer, primary_key=True)
    created_at = db.Column(db.TIMESTAMP, default=datetime.utcnow)
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    services = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(50), default='Новый')

class UserOrder(db.Model):
    __tablename__ = 'user_orders'
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('orders.id'), primary_key=True)


def verify_telegram_init_data(init_data, bot_token):
    """
    Verify Telegram initData signature
    """
    try:
        # Parse the init data
        data_dict = {}
        for pair in init_data.split('&'):
            key, value = pair.split('=', 1)
            data_dict[key] = value
        
        # Get the hash
        hash_value = data_dict.pop('hash', None)
        if not hash_value:
            return False, None
        
        # Create the data check string
        data_check_list = []
        for key in sorted(data_dict.keys()):
            data_check_list.append(f"{key}={data_dict[key]}")
        data_check_string = '\n'.join(data_check_list)
        
        # Verify the hash
        secret_key = hashlib.sha256(bot_token.encode()).digest()
        calculated_hash = hmac.new(
            secret_key, 
            data_check_string.encode(), 
            hashlib.sha256
        ).hexdigest()
        
        if calculated_hash == hash_value:
            # Parse user data from init data
            if 'user' in data_dict:
                user_data = json.loads(urllib.parse.unquote(data_dict['user']))
                return True, user_data
            return True, None
        return False, None
    except Exception as e:
        print(f"Verification error: {e}")
        return False, None


@app.route('/api/telegram/login', methods=['POST'])
def telegram_login():
    """
    Handle Telegram Mini App login
    """
    data = request.get_json()
    init_data = data.get('initData')
    
    if not init_data:
        return jsonify({"error": "Missing initData"}), 400
    
    # Verify the init data
    is_valid, user_data = verify_telegram_init_data(init_data, TELEGRAM_BOT_TOKEN)
    
    if not is_valid or not user_data:
        return jsonify({"error": "Invalid Telegram data"}), 401
    
    telegram_id = user_data.get('id')
    first_name = user_data.get('first_name', '')
    last_name = user_data.get('last_name', '')
    username = user_data.get('username', '')
    
    # Try to find or create user
    user = User.query.filter_by(telegram_user_id=telegram_id).first()
    
    if not user:
        # Create new user
        full_name = f"{first_name} {last_name}".strip()
        user = User(
            telegram_user_id=telegram_id,
            full_name=full_name if full_name else username,
            phone='',  # Will be filled later
            balance=0
        )
        db.session.add(user)
        db.session.commit()
    
    # Return user data
    return jsonify({
        "user": {
            "id": user.id,
            "telegram_user_id": user.telegram_user_id,
            "first_name": first_name,
            "last_name": last_name,
            "username": username,
            "full_name": user.full_name,
            "phone": user.phone,
            "address": user.address,
            "birth_date": user.birth_date.isoformat() if user.birth_date else None,
            "balance": user.balance
        }
    }), 200


@app.route('/api/telegram/user/<int:telegram_id>', methods=['GET'])
def get_telegram_user(telegram_id):
    """
    Get user data by Telegram ID
    """
    user = User.query.filter_by(telegram_user_id=telegram_id).first()
    
    if not user:
        return jsonify({"error": "User not found"}), 404
    
    return jsonify({
        "id": user.id,
        "telegram_user_id": user.telegram_user_id,
        "full_name": user.full_name,
        "phone": user.phone,
        "address": user.address,
        "birth_date": user.birth_date.isoformat() if user.birth_date else None,
        "balance": user.balance
    }), 200


@app.route('/api/telegram/user/<int:telegram_id>', methods=['POST'])
def update_telegram_user(telegram_id):
    """
    Update user data
    """
    data = request.get_json()
    
    user = User.query.filter_by(telegram_user_id=telegram_id).first()
    if not user:
        return jsonify({"error": "User not found"}), 404
    
    # Update user fields
    if 'phone' in data:
        user.phone = data.get('phone')
    if 'full_name' in data:
        user.full_name = data.get('full_name')
    if 'address' in data:
        user.address = data.get('address')
    if 'birth_date' in data:
        try:
            user.birth_date = datetime.strptime(data.get('birth_date'), '%Y-%m-%d')
        except ValueError:
            return jsonify({"error": "Invalid date format"}), 400
    
    try:
        db.session.commit()
        return jsonify({
            "message": "User updated successfully",
            "user": {
                "id": user.id,
                "telegram_user_id": user.telegram_user_id,
                "full_name": user.full_name,
                "phone": user.phone,
                "address": user.address,
                "birth_date": user.birth_date.isoformat() if user.birth_date else None,
                "balance": user.balance
            }
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500



def submit_lead():
    data = request.get_json()
    print("REQUEST RECEIVED: ", data)

    form_data = data.get('formData')
    cart_items = data.get('cartItems')
    print("FORM DATA: ", form_data)
    print("CART: ", cart_items)

    if not form_data or not cart_items:
        return jsonify({"error": "Invalid data"}), 400

    name = form_data.get('name')
    phone = form_data.get('phone')
    address = form_data.get('address')
    date_of_birth = form_data.get('dateOfBirth')

    try:
        birth_date = datetime.strptime(date_of_birth, '%Y-%m-%d') if date_of_birth else None
    except ValueError:
        return jsonify({"error": "Invalid date format for dateOfBirth"}), 400

    print("AFTER TRY THERE IS LIFE")
    user = User.query.filter_by(phone=phone).first()
    if not user:
        user = User(full_name=name, phone=phone, address=address, birth_date=birth_date)
        db.session.add(user)
        db.session.commit()

    total_amount = sum(item['price'] * item['quantity'] for item in cart_items)
    services = json.dumps(cart_items)  # Store cart items as JSON

    order = Order(amount=total_amount, services=services)
    db.session.add(order)
    db.session.commit()

    user_order = UserOrder(user_id=user.id, order_id=order.id)
    db.session.add(user_order)

    try:
        db.session.commit()
        return jsonify({"message": "Lead successfully submitted", "order_id": order.id}), 200
    except IntegrityError:
        db.session.rollback()
        return jsonify({"error": "Database error, please try again"}), 500

@app.route('/orders', methods=['GET'])
def get_orders():
    telegram_user_id = request.args.get('telegram_user_id', type=int)
    if telegram_user_id is None:
        return jsonify({'error': 'Telegram user ID is required'}), 400

    user = User.query.filter_by(telegram_user_id=telegram_user_id).first()
    if user is None:
        return jsonify({'error': 'User not found'}), 404

    orders = (
        db.session.query(Order)
        .join(UserOrder, UserOrder.order_id == Order.id)
        .filter(UserOrder.user_id == user.id)
        .all()
    )

    orders_data = [
        {
            'id': order.id,
            'number': order.id,
            'status': order.status,
            'date': order.created_at.strftime('%Y-%m-%d'),
            'total': float(order.amount),
        }
        for order in orders
    ]
    return jsonify(orders_data)

@app.route('/orders/<int:order_id>', methods=['GET'])
def get_order_details(order_id):
    telegram_user_id = request.args.get('telegram_user_id', type=int)
    if telegram_user_id is None:
        return jsonify({'error': 'Telegram user ID is required'}), 400

    user = User.query.filter_by(telegram_user_id=telegram_user_id).first()
    if user is None:
        return jsonify({'error': 'User not found'}), 404

    order = (
        db.session.query(Order)
        .join(UserOrder, UserOrder.order_id == Order.id)
        .filter(Order.id == order_id, UserOrder.user_id == user.id)
        .first()
    )

    if order is None:
        return jsonify({'error': 'Order not found or unauthorized'}), 404

    try:
        services = json.loads(order.services)
    except json.JSONDecodeError:
        return jsonify({'error': 'Invalid order data'}), 500

    order_data = {
        'id': order.id,
        'number': order.id,
        'date': order.created_at.strftime('%d.%m.%Y'),
        'status': order.status,
        'services': services,
        'total': float(order.amount)
    }

    return jsonify(order_data)

@app.route('/api/user/auth', methods=['POST'])
def auth_user():
    data = request.get_json()
    telegram_data = data.get('telegramData')

    if not telegram_data or not telegram_data.get('id'):
        return jsonify({"error": "Invalid Telegram data"}), 400

    telegram_id = telegram_data.get('id')

    # Try to find existing user
    user = User.query.filter_by(telegram_user_id=telegram_id).first()

    if user:
        # Return existing user data
        return jsonify({
            "id": user.id,
            "telegram_user_id": user.telegram_user_id,
            "full_name": user.full_name,
            "phone": user.phone,
            "address": user.address,
            "birth_date": user.birth_date.isoformat() if user.birth_date else None,
            "balance": user.balance
        }), 200
    else:
        # Return not found status
        return jsonify({"message": "User not found"}), 404


@app.route('/api/user/update', methods=['POST'])
def update_user():
    data = request.get_json()
    telegram_data = data.get('telegramData')
    user_data = data.get('userData')

    if not telegram_data or not telegram_data.get('id') or not user_data:
        return jsonify({"error": "Invalid data"}), 400

    telegram_id = telegram_data.get('id')

    try:
        birth_date = datetime.strptime(user_data.get('birthdate'), '%Y-%m-%d') if user_data.get('birthdate') else None
    except ValueError:
        return jsonify({"error": "Invalid date format"}), 400

    user = User.query.filter_by(telegram_user_id=telegram_id).first()

    if user:
        # Update existing user
        user.full_name = user_data.get('name')
        user.phone = user_data.get('phone')
        user.address = user_data.get('address')
        user.birth_date = birth_date
    else:
        # Create new user
        user = User(
            telegram_user_id=telegram_id,
            full_name=user_data.get('name'),
            phone=user_data.get('phone'),
            address=user_data.get('address'),
            birth_date=birth_date,
            balance=0
        )
        db.session.add(user)

    try:
        db.session.commit()
        return jsonify({
            "message": "User data saved successfully",
            "userData": {
                "id": user.id,
                "telegram_user_id": user.telegram_user_id,
                "full_name": user.full_name,
                "phone": user.phone,
                "address": user.address,
                "birth_date": user.birth_date.isoformat() if user.birth_date else None,
                "balance": user.balance
            }
        }), 200
    except IntegrityError:
        db.session.rollback()
        return jsonify({"error": "Database error"}), 500

if __name__ == '__main__':
    CORS(app, resources={
        r"/*": {
            "origins": ["https://dedovagency.ru", "http://localhost:8080", "http://localhost:3000", "http://localhost:5000"],
            "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
            "allow_headers": ["Content-Type", "Authorization"]
        }
    })

    app.run(host='127.0.0.1', port=5000, debug=True)
