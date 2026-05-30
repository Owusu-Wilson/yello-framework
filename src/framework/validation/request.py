from django import forms
from django.core.exceptions import PermissionDenied, ValidationError
from typing import Dict, Any

class FormRequest:
    def __init__(self, request):
        self.request = request
        self._validated_data = {}

    def authorize(self) -> bool:
        return True

    def rules(self) -> Dict[str, Any]:
        return {}

    def validate(self):
        if not self.authorize():
            raise PermissionDenied("Unauthorized request.")

        # Convert rules to a Django form dynamically
        rules = self.rules()
        form_class = type('DynamicForm', (forms.Form,), rules)
        
        # Get data based on request method
        data = self.request.POST if self.request.method == 'POST' else self.request.GET
        if self.request.content_type == 'application/json' and self.request.body:
            import json
            try:
                data = json.loads(self.request.body)
            except json.JSONDecodeError:
                pass

        form = form_class(data)
        if form.is_valid():
            self._validated_data = form.cleaned_data
            return True
        else:
            # Raise a validation error that we can catch or return as JSON
            raise ValidationError(form.errors.as_json())

    def validated(self) -> Dict[str, Any]:
        return self._validated_data
