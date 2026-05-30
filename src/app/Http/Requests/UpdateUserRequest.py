from src.framework.validation.request import FormRequest
from django import forms
from typing import Dict, Any

class UpdateUserRequest(FormRequest):
    def rules(self) -> Dict[str, Any]:
        return {
            'email': forms.EmailField(required=False),
            'first_name': forms.CharField(max_length=150, required=False),
            'last_name': forms.CharField(max_length=150, required=False),
        }
