from app import create_app
from app.extensions import db

# Import all models
from app.models.user import User
from app.models.product import Product
from app.models.cart import Cart

app = create_app()

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)