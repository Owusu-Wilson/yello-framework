from django.apps import AppConfig

class AppConfig(AppConfig):
    name = 'src.app'
    label = 'app'

    def ready(self):
        from src.framework.authorization.gate import Authorize
        from django.contrib.auth.models import User
        from src.app.Domain.Posts.Models.Post import Post
        from src.app.Domain.Posts.Policies.PostPolicy import PostPolicy
        from src.app.Domain.Users.Policies.UserPolicy import UserPolicy

        Authorize.register(Post, PostPolicy)
        Authorize.register(User, UserPolicy)
