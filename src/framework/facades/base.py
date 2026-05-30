from src.framework.container.container import container

class Facade:
    _accessor = None

    @classmethod
    def get_facade_accessor(cls) -> str:
        if cls._accessor is None:
            raise NotImplementedError("Facade must define _accessor or get_facade_accessor()")
        return cls._accessor

    def __getattr__(self, name):
        instance = container.resolve(self.get_facade_accessor())
        return getattr(instance, name)

    @classmethod
    def __getattr__(cls, name):
        instance = container.resolve(cls.get_facade_accessor())
        return getattr(instance, name)
