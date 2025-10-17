from django.db import migrations, models

def forwards_func(apps, schema_editor):
    # Получаем модели
    Exhibit = apps.get_model("main", "Exhibit")
    Category = apps.get_model("main", "Category")
    
    # Создаем словарь для маппинга
    category_mapping = {
        'Живопись': 'painting',
        'Скульптура': 'sculpture',
        'Декоративно-прикладное искусство': 'decorative'
    }
    
    # Обновляем каждый экспонат
    for exhibit in Exhibit.objects.all():
        old_category_name = exhibit.category.name
        exhibit.category_new = category_mapping.get(old_category_name, 'painting')  # default to 'painting' if not found
        exhibit.save()

class Migration(migrations.Migration):

    dependencies = [
        ('main', '0002_alter_employee_position'),
    ]

    operations = [
        # Добавляем новое поле category_new
        migrations.AddField(
            model_name='exhibit',
            name='category_new',
            field=models.CharField(
                verbose_name='Категория',
                max_length=20,
                choices=[
                    ('painting', 'Живопись'),
                    ('sculpture', 'Скульптура'),
                    ('decorative', 'Декоративно-прикладное искусство')
                ],
                null=True
            ),
        ),
        
        # Переносим данные
        migrations.RunPython(
            forwards_func,
            migrations.RunPython.noop
        ),
        
        # Удаляем старое поле category
        migrations.RemoveField(
            model_name='exhibit',
            name='category',
        ),
        
        # Переименовываем новое поле
        migrations.RenameField(
            model_name='exhibit',
            old_name='category_new',
            new_name='category',
        ),
        
        # Делаем поле обязательным
        migrations.AlterField(
            model_name='exhibit',
            name='category',
            field=models.CharField(
                verbose_name='Категория',
                max_length=20,
                choices=[
                    ('painting', 'Живопись'),
                    ('sculpture', 'Скульптура'),
                    ('decorative', 'Декоративно-прикладное искусство')
                ],
            ),
        ),
    ] 