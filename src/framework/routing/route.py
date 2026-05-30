from django.urls import path as django_path, include
from typing import Callable, List, Type, Union

class Route:
    _routes = []

    @classmethod
    def get(cls, url: str, action: Union[Callable, str], name: str = None):
        cls._routes.append({'method': 'GET', 'url': url, 'action': action, 'name': name})

    @classmethod
    def post(cls, url: str, action: Union[Callable, str], name: str = None):
        cls._routes.append({'method': 'POST', 'url': url, 'action': action, 'name': name})

    @classmethod
    def put(cls, url: str, action: Union[Callable, str], name: str = None):
        cls._routes.append({'method': 'PUT', 'url': url, 'action': action, 'name': name})

    @classmethod
    def patch(cls, url: str, action: Union[Callable, str], name: str = None):
        cls._routes.append({'method': 'PATCH', 'url': url, 'action': action, 'name': name})

    @classmethod
    def delete(cls, url: str, action: Union[Callable, str], name: str = None):
        cls._routes.append({'method': 'DELETE', 'url': url, 'action': action, 'name': name})

    @classmethod
    def group(cls, prefix: str, routes_fn: Callable):
        # This is a bit tricky to implement without a proper stack, 
        # but for a first pass we can just collect routes defined in routes_fn
        # and prepend the prefix.
        current_routes = list(cls._routes)
        cls._routes = []
        routes_fn()
        new_routes = cls._routes
        cls._routes = current_routes
        for route in new_routes:
            url = f"{prefix}/{route['url']}".replace('//', '/')
            if url.startswith('/'):
                url = url[1:]
            route['url'] = url
            cls._routes.append(route)

    @classmethod
    def compile(cls) -> List:
        from src.framework.http.controller import action as wrap_action
        from django.http import JsonResponse, HttpResponseNotAllowed
        import importlib

        # Group by URL
        grouped_routes = {}
        for route in cls._routes:
            url = route['url']
            if url.startswith('/'):
                url = url[1:]
            if url not in grouped_routes:
                grouped_routes[url] = []
            grouped_routes[url].append(route)

        urlpatterns = []
        for url, routes in grouped_routes.items():
            # Create a closure for the combined view
            def create_view(url_routes):
                def combined_view(request, *args, **kwargs):
                    from django.core.exceptions import ValidationError, PermissionDenied
                    import json
                    from inspect import isclass

                    for r in url_routes:
                        if request.method == r['method']:
                            view_action = r['action']
                            try:
                                if isinstance(view_action, str):
                                    controller_name, method_name = view_action.split('@')
                                    module_path = f"src.app.Http.Controllers.{controller_name}"
                                    try:
                                        module = importlib.import_module(module_path)
                                        controller_class = getattr(module, controller_name)
                                    except (ImportError, AttributeError) as e:
                                        from django.http import HttpResponseServerError
                                        return HttpResponseServerError(f"Controller {controller_name} or method {method_name} not found: {str(e)}")
                                    
                                    controller = controller_class()
                                    controller.request = request
                                    method = getattr(controller, method_name)
                                    
                                    # Dependency Injection for FormRequests
                                    import inspect
                                    from src.framework.validation.request import FormRequest
                                    
                                    sig = inspect.signature(method)
                                    injected_args = {'request': request}
                                    for param_name, param in sig.parameters.items():
                                        if param_name == 'request':
                                            continue
                                        if param_name in kwargs:
                                            injected_args[param_name] = kwargs[param_name]
                                            continue
                                            
                                        # Check type hint
                                        if param.annotation and isclass(param.annotation) and issubclass(param.annotation, FormRequest):
                                            form_request = param.annotation(request)
                                            form_request.validate()
                                            injected_args[param_name] = form_request
                                    
                                    # Call method with injected args
                                    # Filter kwargs to only those present in the method signature if not using **kwargs
                                    final_args = {}
                                    for p in sig.parameters:
                                        if p in injected_args:
                                            final_args[p] = injected_args[p]
                                        elif p in kwargs:
                                            final_args[p] = kwargs[p]

                                    response = method(**final_args)
                                    
                                    if isinstance(response, (dict, list)):
                                        return JsonResponse(response, safe=False)
                                    return response
                                else:
                                    # Callable
                                    response = view_action(request, *args, **kwargs)
                                    if isinstance(response, (dict, list)):
                                        return JsonResponse(response, safe=False)
                                    return response
                            except ValidationError as e:
                                try:
                                    errors = json.loads(e.message)
                                except:
                                    errors = e.message
                                return JsonResponse({'errors': errors}, status=422)
                            except PermissionDenied as e:
                                return JsonResponse({'error': str(e)}, status=403)
                    
                    return HttpResponseNotAllowed([r['method'] for r in url_routes])
                return combined_view

            urlpatterns.append(django_path(url, create_view(routes), name=routes[0]['name']))
        
        return urlpatterns

    @classmethod
    def clear(cls):
        cls._routes = []
