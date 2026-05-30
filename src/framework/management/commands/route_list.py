from django.core.management.base import BaseCommand
from src.framework.routing.route import Route
import importlib

class Command(BaseCommand):
    help = 'List all registered routes'

    def handle(self, *args, **options):
        # Import routes to register them if not already done
        import importlib
        from src.framework.routing.route import Route
        
        Route.clear()
        
        try:
            # We use reload to ensure we get a fresh list
            web_module = importlib.import_module('src.routes.web')
            importlib.reload(web_module)
            api_module = importlib.import_module('src.routes.api')
            importlib.reload(api_module)
        except ImportError as e:
            self.stdout.write(self.style.WARNING(f"Could not import routes: {e}"))

        routes = Route._routes
        if not routes:
            self.stdout.write("No routes found.")
            return

        self.stdout.write(f"{'Method':<10} | {'URL':<30} | {'Action':<40} | {'Name':<20}")
        self.stdout.write("-" * 110)
        for route in routes:
            method = route['method']
            url = route['url']
            action = route['action']
            name = route['name'] or ''
            
            if hasattr(action, '__name__'):
                action_str = action.__name__
                if hasattr(action, '__self__'):
                    action_str = f"{action.__self__.__class__.__name__}.{action_str}"
            else:
                action_str = str(action)

            self.stdout.write(f"{method:<10} | {url:<30} | {action_str:<40} | {name:<20}")
