from src.framework.http.resources import JsonResource
from src.app.Http.Resources.UserResource import UserResource
from src.app.Http.Resources.CategoryResource import CategoryResource

class PostResource(JsonResource):
    def to_array(self) -> dict:
        return {
            'id': self.resource.id,
            'title': self.resource.title,
            'content': self.resource.content,
            'author': UserResource(self.resource.author).resolve() if self.resource.author else None,
            'category': CategoryResource(self.resource.category).resolve() if self.resource.category else None,
            'created_at': self.resource.created_at.isoformat() if self.resource.created_at else None,
            'updated_at': self.resource.updated_at.isoformat() if self.resource.updated_at else None,
        }
