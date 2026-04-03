"""
Custom middleware for handling Render.com deployment domain validation
"""
import os


class AllowOnrenderHostsMiddleware:
    """Allows any *.onrender.com domain for Render deployments"""
    
    def __init__(self, get_response):
        self.get_response = get_response
        self.is_render = os.environ.get("RENDER") is not None
    
    def __call__(self, request):
        if self.is_render:
            host = request.get_host().split(":")[0]  # Remove port
            # Allow any onrender.com subdomain
            if host.endswith(".onrender.com"):
                # Temporarily add to ALLOWED_HOSTS for this request
                from django.conf import settings
                if host not in settings.ALLOWED_HOSTS:
                    settings.ALLOWED_HOSTS.append(host)
        
        response = self.get_response(request)
        return response
