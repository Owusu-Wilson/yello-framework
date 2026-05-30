from src.framework.http.controller import Controller
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from src.app.Http.Requests.UpdateUserRequest import UpdateUserRequest
from src.app.Http.Resources.UserResource import UserResource

class UserController(Controller):
    def update(self, request, user_request: UpdateUserRequest, id):
        user = get_object_or_404(User, id=id)
        self.authorize('update', user)
        
        data = user_request.validated()

        # Update logic
        if 'email' in data and data['email']:
            user.email = data['email']
        if 'first_name' in data and data['first_name']:
            user.first_name = data['first_name']
        if 'last_name' in data and data['last_name']:
            user.last_name = data['last_name']
        
        user.save()
        
        return {
            'message': 'User updated successfully',
            'user': UserResource(user).resolve()
        }

    def destroy(self, request, id):
        user = get_object_or_404(User, id=id)
        self.authorize('delete', user)
        user.delete()
        
        return {'message': 'User deleted successfully'}
