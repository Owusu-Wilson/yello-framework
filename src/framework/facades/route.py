from src.framework.facades.base import Facade
from src.framework.container.container import container
from src.framework.routing.route import Route

class RouteFacade(Facade):
    _accessor = 'router'

# Register in container if not already done
# Usually this would be done in a ServiceProvider, but for now we can do it here or in apps.py
container.singleton('router', Route)
