from src.framework.authorization.gate import Policy

class PostPolicy(Policy):
    def update(self, user, post):
        return user.is_staff or post.author_id == user.id

    def delete(self, user, post):
        return user.is_staff or post.author_id == user.id
