from src.framework.http.resources import JsonResource

class UserResource(JsonResource):
    def to_array(self) -> dict:
        return {
            'id': self.resource.id,
            'email': self.resource.email,
            'first_name': self.resource.first_name,
            'last_name': self.resource.last_name,
        }
