from flask import Blueprint, render_template, url_for, redirect
from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
from app.Models.models import Blog
from app.utils.decoraters import jwt_refresh_or_redirect

main = Blueprint("main", __name__)

@main.route("/dashboard")
@jwt_refresh_or_redirect
def dashboard():
    user_id = get_jwt_identity()
    blogs = Blog.query.filter_by(user_id=user_id).all()
    return render_template("blogs/blogs.html", css_file="blogs/blogs.css", js_file="blogs/blogs.js", blogs=blogs)

@main.route("/login")
def login():
    return render_template("auth/login-register.html", css_file="auth/login-register.css", js_file="auth/login-register.js")

@main.route("/")
def home():
    try:
        verify_jwt_in_request(optional=True)
        user_id = get_jwt_identity()
        if user_id:
            return redirect(url_for("main.dashboard"))
        else:
            return redirect(url_for("main.login"))
        
    except Exception as e:
            print("Error verifying JWT:", str(e))
            print("No valid token found, redirecting to login")
            return redirect(url_for("main.login"))
        
    
    