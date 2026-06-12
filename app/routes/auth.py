from app.Models.models import User
from flask import Blueprint, request, jsonify, render_template, make_response
from flask_jwt_extended import create_access_token, create_refresh_token, jwt_required, get_jwt_identity, set_refresh_cookies,unset_jwt_cookies,set_access_cookies
from app.utils.functions import is_valid_email, is_valid_username, is_strong_password, match_passwords
from app.extensions import db

# Blueprint for authentication routes

auth = Blueprint("auth", __name__)

# User registration route

@auth.route("/register", methods=["POST"])
def register():
    if request.method == "POST":
        data = request.get_json()
        username = data.get("username")
        email = data.get("email")
        password = data.get("password")
        confirm_password = data.get("confirm_password")
        
        # Check if all fields are provided
        if(not username or not email or not password):
            return jsonify({"error": "All fields are required"}), 400
        valid_username = is_valid_username(username)
        valid_email = is_valid_email(email)
        strong_password = is_strong_password(password)
        passwords_match = match_passwords(password, confirm_password)
        
        # Validate input fields
        
        if (not valid_username or not valid_email or not strong_password or not passwords_match):
            errors = {}
            if not valid_username:
                errors["username"] = "Invalid username. Must be 3-30 characters long and can contain letters, numbers, and underscores."
            if not valid_email:
                errors["email"] = "Invalid email format."
            if not strong_password:
                errors["password"] = "Weak password. Must be at least 8 characters long."
            if not passwords_match:
                errors["confirm_password"] = "Passwords do not match."
            return jsonify({"errors": errors}), 400
        
        # Check if user already exists
        
        existing_user = User.query.filter((User.email == email)).first()
        if existing_user:
            return jsonify({"error": "User with this email already exists"}), 400
        
        new_user = User(username=username, email=email)
        new_user.set_password(password)
        db.session.add(new_user)
        db.session.commit()
        return jsonify({"message": "User registered successfully"}), 201
    
    return jsonify({"error": "Invalid request method"}), 405


# User login route
@auth.route("/login", methods=["POST"])
def login():
    if request.method == "POST":
        data = request.get_json()
        email = data.get("email")
        password = data.get("password")
        # Check if all fields are provided
        if(not email or not password):
            return jsonify({"error": "Email and password are required"}), 400

        user = User.query.filter_by(email=email).first()
        # check if password is correct and generate access and refresh token
        if user and user.check_password(password):
            access_token = create_access_token(identity=str(user.id))
            refresh_token = create_refresh_token(identity=str(user.id))
            response = jsonify({
                "message":"Login successfull",
            })
            set_access_cookies(response, access_token)
            set_refresh_cookies(response, refresh_token)
            return response, 200
            
        return jsonify({"error": "Invalid email or password"}), 401
    return jsonify({"error": "Invalid request method"}), 405


# Refresh access token route
@auth.route("/refresh", methods=["POST"])
@jwt_required(refresh=True)
def refresh():
    if request.method == "POST":
        current_user_id = get_jwt_identity()
        new_access_token = create_access_token(current_user_id)
        response = jsonify({"message":"Token refreshed"})
        set_access_cookies(response, new_access_token)
        return response, 200

# User logout route
@auth.route("/logout")
def logout():
    response = make_response(render_template(
        "auth/login-register.html",
        css_file="auth/login-register.css",
        js_file="auth/login-register.js"
    ))
    unset_jwt_cookies(response)
    return response, 200