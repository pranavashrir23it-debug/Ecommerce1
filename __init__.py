from flask import Flask
from app.routes import auth, shop

def create_app():
    app = Flask(__name__)
    app.secret_key = 'your_secret_key'

    app.register_blueprint(auth.auth_bp)
    app.register_blueprint(shop.shop_bp)

    return app
