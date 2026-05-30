from src.framework.http.resources import JsonResource

class CategoryResource(JsonResource):
    def to_array(self) -> dict:
        return {
            'id': self.resource.id,
            'name': self.resource.name,
            'slug': self.resource.slug,
            'description': self.resource.description,
        }
