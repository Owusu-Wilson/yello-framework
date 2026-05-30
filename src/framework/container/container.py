from typing import Any, Dict, Type, Callable, Optional

class Container:
    _instance = None
    _bindings = {}
    _instances = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Container, cls).__new__(cls)
        return cls._instance

    def bind(self, abstract: str, concrete: Callable):
        self._bindings[abstract] = concrete

    def singleton(self, abstract: str, concrete: Any):
        if callable(concrete):
            self._bindings[abstract] = concrete
            self._instances[abstract] = None # Mark as singleton to be resolved later
        else:
            self._instances[abstract] = concrete

    def resolve(self, abstract: str) -> Any:
        if abstract in self._instances and self._instances[abstract] is not None:
            return self._instances[abstract]

        if abstract in self._bindings:
            concrete = self._bindings[abstract]
            instance = concrete()
            
            # If it was marked as singleton (None in _instances but exists in _bindings prefix)
            if abstract in self._instances:
                self._instances[abstract] = instance
                
            return instance

        raise Exception(f"Unbound abstract: {abstract}")

# Global container instance
container = Container()
