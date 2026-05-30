import os
from django.core.management.base import BaseCommand
from django.conf import settings

class Command(BaseCommand):
    help = 'Create a new Policy'

    def add_arguments(self, parser):
        parser.add_argument('name', type=str)

    def handle(self, *args, **options):
        name = options['name']
        file_path = os.path.join(settings.BASE_DIR, 'src', 'app', 'Domain', 'Policies', f"{name}.py")
        
        if os.path.exists(file_path):
            self.stderr.write(self.style.ERROR(f"Policy {name} already exists!"))
            return

        content = f"""from src.framework.authorization.gate import Policy

class {name}(Policy):
    def view(self, user, model):
        return True

    def update(self, user, model):
        return user.is_staff or model.author == user
"""
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, 'w') as f:
            f.write(content)

        self.stdout.write(self.style.SUCCESS(f"Policy {name} created successfully."))
