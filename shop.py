from flask import Blueprint, render_template, session, redirect, url_for, request
from app.models.product__model import get_all_products

shop_bp = Blueprint('shop', __name__)

@shop_bp.route('/shop')
def shop_page():
    if 'user' not in session:
        return redirect(url_for('auth.login'))
    products = get_all_products()
    return render_template('shop.html', products=products)

@shop_bp.route('/add_to_cart/<int:product_id>', methods=['POST'])
def add_to_cart(product_id):
    if 'cart' not in session:
        session['cart'] = {}
    cart = session['cart']
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    session['cart'] = cart
    return redirect(url_for('shop.shop_page'))

@shop_bp.route('/cart')
def cart_page():
    from app.db import get_db_connection
    conn = get_db_connection()
    cursor = conn.cursor()
    cart = session.get('cart', {})
    items = []
    total = 0

    for product_id, quantity in cart.items():
        cursor.execute("SELECT * FROM Products WHERE id = ?", (product_id,))
        product = cursor.fetchone()
        if product:
            subtotal = product.price * quantity
            total += subtotal
            items.append({
                'name': product.name,
                'image': product.image,
                'price': product.price,
                'quantity': quantity,
                'subtotal': subtotal
            })

    conn.close()
    return render_template('cart.html', items=items, total=total)
