from django.db import migrations

class Migration(migrations.Migration):

    dependencies = [
        ('main', '0003_alter_exhibit_category'),
    ]

    operations = [
        migrations.DeleteModel(
            name='Category',
        ),
    ] 