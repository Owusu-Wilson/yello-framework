from src.framework.authorization.gate import Policy

class UserPolicy(Policy):
    def update(self, user, target_user):
        return user.is_staff or user.id == target_user.id

    def delete(self, user, target_user):
        return user.is_staff or user.id == target_user.id
