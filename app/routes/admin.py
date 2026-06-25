from flask import Blueprint
from flask_jwt_extended import jwt_required
from ..utils.decorators import role_required
from ..models.user import User
from ..models.product import Product
from ..extensions import db

admin_bp = Blueprint("admin", __name__)

# VIEW ALL USERS
@admin_bp.route("/users")
@jwt_required()
@role_required("admin")
def users():
    all_users = User.query.all()
    return [{"id": u.id, "email": u.email, "role": u.role} for u in all_users]


# DELETE USER
@admin_bp.route("/delete-user/<int:id>")
@jwt_required()
@role_required("admin")
def delete_user(id):
    user = User.query.get(id)
    db.session.delete(user)
    db.session.commit()
    return {"message": "User deleted"}