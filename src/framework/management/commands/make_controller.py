import os
from django.core.management.base import BaseCommand
from django.conf import settings

class Command(BaseCommand):
    help = 'Create a new controller'

    def add_arguments(self, parser):
        parser.add_argument('name', type=str)

    def handle(self, *args, **options):
        name = options['name']
        if not name.endswith('Controller'):
            name = f"{name}Controller"

        file_path = os.path.join(settings.BASE_DIR, 'src', 'app', 'Http', 'Controllers', f"{name}.py")
        
        if os.path.exists(file_path):
            self.stderr.write(self.style.ERROR(f"Controller {name} already exists!"))
            return

        content = f"""from src.framework.http.controller import Controller

class {name}(Controller):
    def index(self, request):
        return {{"message": "Hello from {name}"}}
"""
        with open(file_path, 'w') as f:
            f.write(content)

        self.stdout.write(self.style.SUCCESS(f"Controller {name} created successfully at {file_path}"))
