from django.db import migrations


def ensure_avatar_column(apps, schema_editor):
    connection = schema_editor.connection
    with connection.cursor() as cursor:
        cursor.execute("PRAGMA table_info(accounts_customuser);")
        cols = [row[1] for row in cursor.fetchall()]
        if 'avatar' not in cols:
            cursor.execute("ALTER TABLE accounts_customuser ADD COLUMN avatar varchar(100);")


class Migration(migrations.Migration):

    dependencies = [
        ('accounts', '0002_customuser_avatar'),
    ]

    operations = [
        migrations.RunPython(ensure_avatar_column, migrations.RunPython.noop),
    ]




