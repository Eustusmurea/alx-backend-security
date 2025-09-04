from django.utils import timezone
from ip_tracking.models import RequestLog
from django_ipware import get_client_ip

class IPLoggingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Get client IP address
        client_ip, _ = get_client_ip(request)
        
        # Log request details
        if client_ip:
            RequestLog.objects.create(
                ip_address=client_ip,
                timestamp=timezone.now(),
                path=request.path
            )

        # Process the request
        response = self.get_response(request)
        return response