from src.framework.validation.request import FormRequest
from django import forms
from typing import Dict, Any

class StorePostRequest(FormRequest):
    def rules(self) -> Dict[str, Any]:
        return {
            'title': forms.CharField(max_length=200, required=True),
            'content': forms.CharField(widget=forms.Textarea, required=True),
        }
