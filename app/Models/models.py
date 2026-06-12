from app.extensions import db, bcrypt
from datetime import datetime
from app.Models.types import JSONEncodedDict


class User(db.Model):
    """ User model representing a user in the system. """
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(250), nullable=False)

    # Relationship to blog table
    blogs = db.relationship('Blog', backref='author', lazy=True)
    
    def set_password(self, password):
        """ Hash and set the user's password."""
        self.password_hash = bcrypt.generate_password_hash(password).decode('utf-8')
    
    def check_password(self, password):
        """ check the user's password."""
        return bcrypt.check_password_hash(self.password_hash, password)


class Blog(db.Model):
    """ Blog model representing a blog in the system. """
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(50), nullable=False)
    
    # Tags: PostgreSQL ARRAY type
    tags = db.Column(JSONEncodedDict, nullable=True)

    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Foreign key to User
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
