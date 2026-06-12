from functools import wraps 
from flask import make_response, redirect, url_for, request
from flask_jwt_extended import (
    verify_jwt_in_request,
    get_jwt_identity,
    create_access_token,
    set_access_cookies
)

def jwt_refresh_or_redirect(fn):
    """ 
    Custom decorator that:
      - Tries access token
      - If expired -> tries refresh
      - If refresh valid -> issues new access token
      - If both invalid -> redirects to login (for UI) or returns JSON (for API)
    
    """
    @wraps(fn)
    def wrapper(*args, **kwargs):
        try:
            # Verify access token
            res = verify_jwt_in_request()
            print(res)
            print("access token is valid")
            return fn(*args, **kwargs)
        except Exception as e:
            # Access token is invalid or expired, try refreshing
            try:
                verify_jwt_in_request(refresh=True)
                user_id = get_jwt_identity()
                # Generate new access token
                new_access_token = create_access_token(user_id)
                response = make_response(fn(*args, **kwargs))
                # Set the new access token in cookies
                set_access_cookies(response, new_access_token)
                return response
            except Exception as ex:                
                # Both tokens are invalid or expired, redirect to login
                return redirect(url_for('main.login'))
    return wrapper