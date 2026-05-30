from django.http import JsonResponse, HttpResponse
from django.views import View
from typing import Any

class Controller:
    """
    Base Controller class. 
    Laravel-style controllers are just classes with methods.
    """
    def authorize(self, ability: str, model_instance: Any):
        from src.framework.authorization.gate import Authorize
        from django.core.exceptions import PermissionDenied
        
        if not Authorize.can(self.request.user, ability, model_instance):
            raise PermissionDenied(f"You do not have permission to {ability} this {model_instance.__class__.__name__}.")

def action(controller_class, method_name):
    """
    Wraps a controller method to be used as a Django view.
    """
    def view(request, *args, **kwargs):
        controller = controller_class()
        # Set request on controller for convenience
        controller.request = request
        
        method = getattr(controller, method_name)
        
        # Here we could inject FormRequest or other dependencies
        # For now, just call the method
        response = method(request, *args, **kwargs)
        
        if isinstance(response, (dict, list)):
            return JsonResponse(response, safe=False)
        
        return response
    
    return view
