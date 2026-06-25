from flask import Flask

from .extensions import db, jwt, bcrypt
from config import Config
from flasgger import Swagger

def create_app():
    
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    jwt.init_app(app)
    bcrypt.init_app(app)

    Swagger(app)

    from .routes.web import web_bp
    from .routes.auth import auth_bp
    from .routes.user import user_bp
    from .routes.admin import admin_bp
    from .routes.products import product_bp
    from .routes.cart import cart_bp

    app.register_blueprint(web_bp)

    app.register_blueprint(
        auth_bp,
        url_prefix="/auth"
    )

    app.register_blueprint(
        user_bp,
        url_prefix="/user"
    )

    app.register_blueprint(
        admin_bp,
        url_prefix="/admin"
    )

    app.register_blueprint(
        product_bp,
        url_prefix="/products"
    )

    app.register_blueprint(
        cart_bp,
        url_prefix="/cart"
    )

    return app