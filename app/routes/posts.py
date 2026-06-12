from flask import Blueprint, request, jsonify, make_response, render_template
from flask_jwt_extended import get_jwt_identity
from app.extensions import db
from app.Models.models import Blog
from sqlalchemy import or_
from app.utils.decoraters import jwt_refresh_or_redirect

posts = Blueprint("posts", __name__)


# Create a new blog post
@posts.route("/create_post", methods=["POST"])
@jwt_refresh_or_redirect
def create_post():
    if request.method == "POST":
        data = request.get_json()
        
        # Extract fields from request data
        title = data.get("title")
        content = data.get("content")
        category = data.get("category")
        tags = data.get("tags", [])

        # Validate required fields
        errors = {}
        if not title:
            errors["title"] = "Title is required"
        if not content:
            errors["content"] = "Content is required"
        if not category:
            errors["category"] = "Category is required"
         # If there are validation errors, return them
        if errors:
            return jsonify({"errors": errors}), 400
        
        # Ensure tags is a list
        if not isinstance(tags, list):
            return jsonify({"error": "Tags must be a list"}), 400
        
        # Get current user ID from JWT
        user_id = get_jwt_identity()
        
        # Create the new post
        new_post = Blog(
            title=title,
            content=content,
            category=category,
            tags=tags,
            user_id=user_id
        )
        db.session.add(new_post)
        db.session.commit()
        
        # Return post info matching task spec
        return jsonify({
            "id": new_post.id,
            "title": new_post.title,
            "content": new_post.content,
            "category": new_post.category,
            "tags": new_post.tags,
            "createdAt": new_post.created_at.isoformat() + "Z",
            "updatedAt": new_post.updated_at.isoformat() + "Z"
        }), 201
    return jsonify({"error": "Invalid request method"}), 405


# Update an existing blog post
@posts.route("/update_post/<int:post_id>", methods=["PUT"])
@jwt_refresh_or_redirect
def update_post(post_id):
    if request.method == 'PUT':
        data = request.get_json()
        post = db.session.get(Blog, post_id)
        if not post:
            return jsonify({"error": "Post not found"}), 404
        user_id = get_jwt_identity()
        if post.user_id != int(user_id):
            return jsonify({"error": "Unauthorized"}), 403
        # Extract fields from request data
        title = data.get("title")
        content = data.get("content")
        category = data.get("category")
        tags = data.get("tags")
        if tags is not None and not isinstance(tags, list):
            return jsonify({"error": "Tags must be a list"}), 400
        # Validate required fields
        if title and content and category:
            post.title = title
            post.content = content
            post.category = category
            post.tags = tags
            db.session.commit()
            return jsonify({
                "id": post.id,
                "title": post.title,
                "content": post.content,
                "category": post.category,
                "tags": post.tags,
                "createdAt": post.created_at.isoformat() + "Z",
                "updatedAt": post.updated_at.isoformat() + "Z"
            }), 200
        else:
            return jsonify({"error":"Title, content and category are required"}), 400
    return jsonify({"error": "Invalid request method"}), 405



# Delete a blog post
@posts.route("/delete_post/<int:post_id>", methods=["DELETE"])
@jwt_refresh_or_redirect
def delete_post(post_id):
    if request.method == "DELETE":
        post = db.session.get(Blog, post_id)
        if not post:
            return jsonify({"error": "Post not found"}), 404
        user_id = get_jwt_identity()
        if post.user_id != int(user_id):
            return jsonify({"error": "Unauthorized"}), 403
        db.session.delete(post)
        db.session.commit()
        return make_response("", 204)
    else:
        return jsonify({"error": "Invalid request method"}), 405
    
    
# Get a single blog post by ID
@posts.route("/view_post/<int:post_id>", methods=["GET"])
@jwt_refresh_or_redirect
def get_post(post_id):
    try:
        post = db.session.get(Blog, post_id)

        if not post:
            return jsonify({"error": "Post not found"}), 404

        # Render the post using a template
        return render_template(
            "blogs/post.html",
            css_file="blogs/post.css",
            js_file="blogs/post.js",
            post=post,
        ), 200

    except Exception as e:
        return jsonify({"error": "An unexpected error occurred"+ e}), 500


# List all blog posts with optional search
@posts.route("/search", methods=['GET'])
def list_posts():
    # Get the optional search term from query params
    term = request.args.get("term", "").strip()

    if term:
        # Filter posts by title, content, or category containing the search term (case-insensitive)
        posts = Blog.query.filter(
            or_(
                Blog.title.ilike(f"%{term}%"),
                Blog.content.ilike(f"%{term}%"),
                Blog.category.ilike(f"%{term}%")
            )
        ).all()
        return render_template("Blogs/blogs.html", css_file="blogs/blogs.css", js_file="blogs/blogs.js", blogs=posts), 200
    else:
        posts = Blog.query.all()
        return render_template("Blogs/blogs.html", css_file="blogs/blogs.css", js_file="blogs/blogs.js", blogs=posts), 200

