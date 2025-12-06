class UserActivityMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        
        # Track user activity for authenticated users
        if request.user.is_authenticated:
            # Update last activity time (you can store this in the database)
            # For now, we'll just update the session
            request.session['last_activity'] = str(request.user.last_login)
            
        return response