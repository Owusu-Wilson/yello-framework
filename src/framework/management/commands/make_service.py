import os
from django.core.management.base import BaseCommand
from django.conf import settings

class Command(BaseCommand):
    help = 'Create a new Service'

    def add_arguments(self, parser):
        parser.add_argument('name', type=str)

    def handle(self, *args, **options):
        name = options['name']
        file_path = os.path.join(settings.BASE_DIR, 'src', 'app', 'Domain', 'Services', f"{name}.py")
        
        if os.path.exists(file_path):
            self.stderr.write(self.style.ERROR(f"Service {name} already exists!"))
            return

        content = f"""class {name}:
    def execute(self, *args, **kwargs):
        # Business logic goes here
        return {{"status": "success"}}
"""
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, 'w') as f:
            f.write(content)

        self.stdout.write(self.style.SUCCESS(f"Service {name} created successfully."))
