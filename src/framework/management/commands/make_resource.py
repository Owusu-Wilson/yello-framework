import os
from django.core.management.base import BaseCommand
from django.conf import settings

class Command(BaseCommand):
    help = 'Create a new API Resource'

    def add_arguments(self, parser):
        parser.add_argument('name', type=str)

    def handle(self, *args, **options):
        name = options['name']
        file_path = os.path.join(settings.BASE_DIR, 'src', 'app', 'Http', 'Resources', f"{name}.py")
        
        if os.path.exists(file_path):
            self.stderr.write(self.style.ERROR(f"Resource {name} already exists!"))
            return

        content = f"""from src.framework.http.resources import JsonResource

class {name}(JsonResource):
    def to_array(self) -> dict:
        return {{
            'id': self.resource.id,
            # Add more fields here
        }}
"""
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, 'w') as f:
            f.write(content)

        self.stdout.write(self.style.SUCCESS(f"Resource {name} created successfully."))
