from flask import Blueprint, render_template, request, redirect, url_for, session
from app.models.user__model import get_user_by_username, create_user

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = get_user_by_username(username)
        if user and user.password == password:
            session['user'] = username
            return redirect(url_for('shop.shop_page'))
        else:
            return render_template('login.html', error="Invalid credentials")
    return render_template('login.html')

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if get_user_by_username(username):
            return render_template('register.html', error="User already exists")
        create_user(username, password)
        return redirect(url_for('auth.login'))
    return render_template('register.html')
