import os
import sys
from pathlib import Path
import django


def main() -> None:
    project_root = Path(__file__).resolve().parents[1]
    if str(project_root) not in sys.path:
        sys.path.insert(0, str(project_root))
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'nani_ecommerce.settings')
    django.setup()
    from django.contrib.auth import get_user_model

    User = get_user_model()
    username = 'nani'
    email = 'nani@gamil.com'
    password = 'nani@143'

    user, created = User.objects.get_or_create(username=username, defaults={'email': email})
    user.email = email
    user.is_staff = True
    user.is_superuser = True
    user.set_password(password)
    user.save()
    print('created' if created else 'updated')


if __name__ == '__main__':
    main()


