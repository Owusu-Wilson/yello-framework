import os
from django.core.management.base import BaseCommand
from django.conf import settings

class Command(BaseCommand):
    help = 'Create a new FormRequest'

    def add_arguments(self, parser):
        parser.add_argument('name', type=str)

    def handle(self, *args, **options):
        name = options['name']
        file_path = os.path.join(settings.BASE_DIR, 'src', 'app', 'Http', 'Requests', f"{name}.py")
        
        if os.path.exists(file_path):
            self.stderr.write(self.style.ERROR(f"Request {name} already exists!"))
            return

        content = f"""from src.framework.validation.request import FormRequest
from django import forms

class {name}(FormRequest):
    def authorize(self) -> bool:
        return True

    def rules(self) -> dict:
        return {{
            'title': forms.CharField(max_length=100),
            'content': forms.CharField(widget=forms.Textarea),
        }}
"""
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, 'w') as f:
            f.write(content)

        self.stdout.write(self.style.SUCCESS(f"Request {name} created successfully."))
