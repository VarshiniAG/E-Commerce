from flask import Blueprint, jsonify
from app.models.product import Product
from app.extensions import db

product_bp = Blueprint("products", __name__, url_prefix="/products")


@product_bp.route("/", methods=["GET"])
def get_products():

    products = Product.query.all()

    return jsonify([
        {
            "id": product.id,
            "name": product.name,
            "category": product.category,
            "description": product.description,
            "price": product.price,
            "stock": product.stock
        }
        for product in products
    ])


@product_bp.route("/seed", methods=["GET"])
def seed_products():

    if Product.query.count() > 0:
        return jsonify({
            "message": "Products already exist"
        })

    products = [
        Product(
            name="Rose Plant",
            category="Flower",
            description="Beautiful red rose plant",
            price=150,
            stock=20
        ),
        Product(
            name="Tulsi Plant",
            category="Medicinal",
            description="Holy basil plant",
            price=80,
            stock=30
        ),
        Product(
            name="Money Plant",
            category="Indoor",
            description="Lucky indoor plant",
            price=120,
            stock=25
        )
    ]

    db.session.add_all(products)
    db.session.commit()

    return jsonify({
        "message": "Plant products added successfully"
    })