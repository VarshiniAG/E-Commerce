from flask import Blueprint, request, jsonify
from flask_jwt_extended import (
    jwt_required,
    get_jwt_identity
)

from ..models.cart import Cart
from ..models.product import Product
from ..extensions import db

cart_bp = Blueprint("cart", __name__)


@cart_bp.route("/add", methods=["POST"])
@jwt_required()
def add_cart():

    user_id = get_jwt_identity()

    data = request.json

    item = Cart(
        user_id=user_id,
        product_id=data["product_id"],
        quantity=1
    )

    db.session.add(item)
    db.session.commit()

    return {"message": "Added To Cart"}


@cart_bp.route("/view")
@jwt_required()
def view_cart():

    user_id = get_jwt_identity()

    cart_items = Cart.query.filter_by(
        user_id=user_id
    ).all()

    total = 0
    items = []

    for item in cart_items:

        product = Product.query.get(
            item.product_id
        )

        subtotal = product.price * item.quantity

        total += subtotal

        items.append({
            "cart_id": item.id,
            "product": product.name,
            "price": product.price,
            "quantity": item.quantity,
            "subtotal": subtotal
        })

    return jsonify({
        "items": items,
        "total": total
    })


@cart_bp.route("/remove/<int:id>", methods=["DELETE"])
@jwt_required()
def remove_cart(id):

    item = Cart.query.get(id)

    if not item:
        return {
            "message": "Item not found"
        }, 404

    db.session.delete(item)
    db.session.commit()

    return {
        "message": "Removed From Cart"
    }