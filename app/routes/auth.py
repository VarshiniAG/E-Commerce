from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token

from ..models.user import User
from ..extensions import db, bcrypt

auth_bp = Blueprint("auth", __name__)


# REGISTER
@auth_bp.route("/register", methods=["POST"])
def register():

    data = request.get_json()

    existing = User.query.filter_by(
        email=data["email"]
    ).first()

    if existing:
        return jsonify({
            "message": "Email already exists"
        }), 400

    hashed_pw = bcrypt.generate_password_hash(
        data["password"]
    ).decode("utf-8")

    user = User(
        username=data["username"],
        email=data["email"],
        password=hashed_pw,
        role="user"
    )

    db.session.add(user)
    db.session.commit()

    return jsonify({
        "message": "Registration Successful"
    }), 201


# LOGIN
# LOGIN
@auth_bp.route("/login", methods=["POST"])
def login():

    data = request.get_json()

    email = data["email"]
    password = data["password"]

    # ADMIN LOGIN
    if email == "admin@gmail.com" and password == "admin123":

        token = create_access_token(
            identity="admin",
            additional_claims={
                "role": "admin"
            }
        )

        return jsonify({
            "message": "Admin Login Successful",
            "token": token,
            "role": "admin"
        }), 200

    # NORMAL USER LOGIN
    user = User.query.filter_by(
        email=email
    ).first()

    if not user:
        return jsonify({
            "message": "User not found"
        }), 404

    if not bcrypt.check_password_hash(
        user.password,
        password
    ):
        return jsonify({
            "message": "Invalid Password"
        }), 401

    token = create_access_token(
        identity=str(user.id),
        additional_claims={
            "role": user.role
        }
    )

    return jsonify({
        "message": "Login Successful",
        "token": token,
        "role": user.role
    }), 200