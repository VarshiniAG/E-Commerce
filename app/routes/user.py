from flask import Blueprint, request, jsonify
from flask_jwt_extended import (
    jwt_required,
    get_jwt_identity
)

from ..models.user import User
from ..extensions import db, bcrypt

# Create Blueprint
user_bp = Blueprint("user", __name__)


# ==========================
# VIEW PROFILE
# ==========================
@user_bp.route("/profile", methods=["GET"])
@jwt_required()
def profile():

    user_id = get_jwt_identity()

    user = User.query.get(user_id)

    if not user:
        return jsonify({
            "message": "User not found"
        }), 404

    return jsonify({
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "role": user.role
    })


# ==========================
# UPDATE EMAIL
# ==========================
@user_bp.route("/update", methods=["PUT"])
@jwt_required()
def update_profile():

    user_id = get_jwt_identity()

    user = User.query.get(user_id)

    if not user:
        return jsonify({
            "message": "User not found"
        }), 404

    data = request.get_json()

    user.email = data.get(
        "email",
        user.email
    )

    db.session.commit()

    return jsonify({
        "message": "Profile Updated Successfully"
    })


# ==========================
# CHANGE PASSWORD
# ==========================
@user_bp.route("/change-password", methods=["PUT"])
@jwt_required()
def change_password():

    user_id = get_jwt_identity()

    user = User.query.get(user_id)

    if not user:
        return jsonify({
            "message": "User not found"
        }), 404

    data = request.get_json()

    if "password" not in data:
        return jsonify({
            "message": "Password is required"
        }), 400

    hashed_password = bcrypt.generate_password_hash(
        data["password"]
    ).decode("utf-8")

    user.password = hashed_password

    db.session.commit()

    return jsonify({
        "message": "Password Updated Successfully"
    })


# ==========================
# DELETE ACCOUNT
# ==========================
@user_bp.route("/delete", methods=["DELETE"])
@jwt_required()
def delete_account():

    user_id = get_jwt_identity()

    user = User.query.get(user_id)

    if not user:
        return jsonify({
            "message": "User not found"
        }), 404

    db.session.delete(user)

    db.session.commit()

    return jsonify({
        "message": "Account Deleted Successfully"
    })