from typing import Callable, Any, Dict, Type

class Gate:
    _abilities = {}

    @classmethod
    def define(cls, ability: str, callback: Callable):
        cls._abilities[ability] = callback

    @classmethod
    def allows(cls, user, ability: str, *args, **kwargs) -> bool:
        if ability in cls._abilities:
            return cls._abilities[ability](user, *args, **kwargs)
        return False

    @classmethod
    def denies(cls, user, ability: str, *args, **kwargs) -> bool:
        return not cls.allows(user, ability, *args, **kwargs)

class Policy:
    """
    Base Policy class. 
    Policies are mapped to models.
    """
    pass

class Authorize:
    _policies = {}

    @classmethod
    def register(cls, model_class: Type, policy_class: Type):
        cls._policies[model_class] = policy_class

    @classmethod
    def get_policy(cls, model_instance: Any):
        return cls._policies.get(type(model_instance))

    @classmethod
    def can(cls, user, ability: str, model_instance: Any) -> bool:
        policy_class = cls.get_policy(model_instance)
        if policy_class:
            policy = policy_class()
            method = getattr(policy, ability, None)
            if method:
                return method(user, model_instance)
        return False
