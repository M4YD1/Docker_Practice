from django.db import models
from django.contrib.auth.models import User, Group

class Category(models.Model):
    name = models.CharField('Название', max_length=200)
    description = models.TextField('Описание')

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.name

class Location(models.Model):
    name = models.CharField('Название', max_length=200)
    description = models.TextField('Описание')
    capacity = models.IntegerField('Вместимость')

    class Meta:
        verbose_name = 'Местоположение'
        verbose_name_plural = 'Местоположения'

    def __str__(self):
        return self.name

class Employee(models.Model):
    POSITION_CHOICES = [
        ('admin', 'Администратор'),
        ('keeper', 'Хранитель'),
        ('restorer', 'Реставратор'),
        ('guide', 'Экскурсовод'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField('ФИО', max_length=200)
    position = models.CharField('Должность', max_length=100, choices=POSITION_CHOICES)
    department = models.CharField('Отдел', max_length=100)
    phone = models.CharField('Телефон', max_length=20, blank=True)

    class Meta:
        verbose_name = 'Сотрудник'
        verbose_name_plural = 'Сотрудники'

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)

        if is_new:
            self.user.groups.clear()
            group_mapping = {
                'admin': 'Администраторы',
                'keeper': 'Хранители',
                'restorer': 'Реставраторы',
                'guide': 'Экскурсоводы',
            }

            if self.position in group_mapping:
                group_name = group_mapping[self.position]
                group, _ = Group.objects.get_or_create(name=group_name)
                self.user.groups.add(group)

            # Если пользователь администратор, делаем его суперпользователем
            if self.position == 'admin':
                self.user.is_staff = True
                self.user.is_superuser = True
                self.user.save()

class Fund(models.Model):
    FUND_TYPES = [
        ('main', 'Основной'),
        ('auxiliary', 'Вспомогательный'),
        ('temporary', 'Временный'),
    ]

    name = models.CharField('Название фонда', max_length=200)
    description = models.TextField('Описание')
    type = models.CharField('Тип фонда', max_length=100, choices=FUND_TYPES)
    keeper = models.ForeignKey(Employee, on_delete=models.RESTRICT, verbose_name='Хранитель')

    class Meta:
        verbose_name = 'Фонд'
        verbose_name_plural = 'Фонды'

    def __str__(self):
        return self.name

class Exhibit(models.Model):
    STATUS_CHOICES = [
        ('display', 'На экспозиции'),
        ('storage', 'В хранилище'),
        ('restoration', 'На реставрации'),
    ]

    title = models.CharField('Название', max_length=200)
    description = models.TextField('Описание')
    creation_date = models.CharField('Дата создания', max_length=200)
    author = models.CharField('Автор', max_length=200)
    material = models.CharField('Материал', max_length=100)
    size = models.CharField('Размеры', max_length=100)
    status = models.CharField('Статус', max_length=20, choices=STATUS_CHOICES)
    current_location = models.ForeignKey(Location, on_delete=models.RESTRICT, verbose_name='Текущее местоположение')
    fund = models.ForeignKey(Fund, on_delete=models.RESTRICT, verbose_name='Фонд')
    category = models.ForeignKey(Category, on_delete=models.RESTRICT, verbose_name='Категория')

    class Meta:
        verbose_name = 'Экспонат'
        verbose_name_plural = 'Экспонаты'

    def __str__(self):
        return self.title

class Exhibition(models.Model):
    title = models.CharField('Название', max_length=200)
    description = models.TextField('Описание')
    start_date = models.DateField('Дата начала')
    end_date = models.DateField('Дата окончания')
    location = models.ForeignKey(Location, on_delete=models.RESTRICT, verbose_name='Место проведения')
    capacity = models.IntegerField('Вместимость')
    exhibits = models.ManyToManyField(Exhibit, verbose_name='Экспонаты')

    class Meta:
        verbose_name = 'Выставка'
        verbose_name_plural = 'Выставки'

    def __str__(self):
        return self.title

class Restoration(models.Model):
    exhibit = models.ForeignKey(Exhibit, on_delete=models.CASCADE, verbose_name='Экспонат')
    start_date = models.DateField('Дата начала')
    end_date = models.DateField('Дата окончания', null=True, blank=True)
    description = models.TextField('Описание работ')
    restorer = models.ForeignKey(Employee, on_delete=models.RESTRICT, verbose_name='Реставратор')

    class Meta:
        verbose_name = 'Реставрация'
        verbose_name_plural = 'Реставрации'

    def __str__(self):
        return f'Реставрация {self.exhibit.title}'

class Movement(models.Model):
    exhibit = models.ForeignKey(Exhibit, on_delete=models.CASCADE, verbose_name='Экспонат')
    from_location = models.ForeignKey(Location, on_delete=models.RESTRICT, related_name='movements_from', verbose_name='Откуда')
    to_location = models.ForeignKey(Location, on_delete=models.RESTRICT, related_name='movements_to', verbose_name='Куда')
    date = models.DateField('Дата перемещения')
    reason = models.CharField('Причина', max_length=200)

    class Meta:
        verbose_name = 'Передвижение'
        verbose_name_plural = 'Передвижения'

