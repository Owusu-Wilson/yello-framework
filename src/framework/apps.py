from django.apps import AppConfig

class FrameworkConfig(AppConfig):
    name = 'src.framework'
    label = 'framework'

    def ready(self):
        import importlib
        from src.framework.routing.route import Route
        from src.framework.container.container import container

        # Register router
        container.singleton('router', Route)

        # Load routes
        try:
            importlib.import_module('src.routes.web')
        except ImportError:
            pass
        
        try:
            # For simplicity, we just load it. 
            # In a real framework, we might wrap this in a group with 'api' prefix.
            importlib.import_module('src.routes.api')
        except ImportError:
            pass
