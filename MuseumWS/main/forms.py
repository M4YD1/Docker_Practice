from django import forms
from django.contrib.auth.models import User
from .models import *


class ExhibitForm(forms.ModelForm):
    class Meta:
        model = Exhibit
        fields = ['title', 'description', 'creation_date', 'author', 'material',
                  'size', 'status', 'current_location', 'fund', 'category']
        widgets = {
            'creation_date': forms.TextInput(attrs={'placeholder': 'Например: XIX век, 1820-е годы'}),
            'status': forms.Select(attrs={'class': 'select2'}),
            'fund': forms.Select(attrs={'class': 'select2'}),
            'category': forms.Select(attrs={'class': 'select2'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Ограничиваем выбор статуса только 'display' и 'storage'
        self.fields['status'].choices = [
            ('display', 'На экспозиции'),
            ('storage', 'В хранилище'),
        ]


class FundForm(forms.ModelForm):
    class Meta:
        model = Fund
        fields = ['name', 'description', 'type', 'keeper']
        widgets = {
            'keeper': forms.Select(attrs={'class': 'select2'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Ограничиваем выбор хранителей только сотрудниками с должностью 'keeper'
        self.fields['keeper'].queryset = Employee.objects.filter(position='keeper')


class ExhibitionForm(forms.ModelForm):
    class Meta:
        model = Exhibition
        fields = ['title', 'description', 'start_date', 'end_date', 'location', 'capacity', 'exhibits']
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
            'exhibits': forms.SelectMultiple(attrs={
                'class': 'form-select select2-multiple',
                'data-placeholder': 'Выберите экспонаты',
                'style': 'width: 100%'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Ограничиваем выбор экспонатов только теми, которые не на реставрации
        self.fields['exhibits'].queryset = Exhibit.objects.exclude(status='restoration').order_by('title')
        self.fields['exhibits'].required = False  # Делаем поле необязательным
        # Добавляем информацию о статусе и местоположении к отображению экспоната
        self.fields['exhibits'].label_from_instance = lambda obj: f"{obj.title} ({obj.get_status_display()} - {obj.current_location})"


class RestorationForm(forms.ModelForm):
    class Meta:
        model = Restoration
        fields = ['exhibit', 'start_date', 'end_date', 'description', 'restorer']
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
            'exhibit': forms.Select(attrs={'class': 'select2'}),
            'restorer': forms.Select(attrs={'class': 'select2'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Ограничиваем выбор только реставраторами
        self.fields['restorer'].queryset = Employee.objects.filter(position='restorer')


class MovementForm(forms.ModelForm):
    class Meta:
        model = Movement
        fields = ['exhibit', 'from_location', 'to_location', 'date', 'reason']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'exhibit': forms.Select(attrs={'class': 'select2'}),
        }


class EmployeeForm(forms.ModelForm):
    username = forms.CharField(label='Имя пользователя', max_length=150)
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput)
    confirm_password = forms.CharField(label='Подтвердите пароль', widget=forms.PasswordInput)

    class Meta:
        model = Employee
        fields = ['name', 'position', 'department', 'phone', 'email']

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')
        username = cleaned_data.get('username')

        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError('Пароли не совпадают')

        if username and User.objects.filter(username=username).exists():
            raise forms.ValidationError('Пользователь с таким именем уже существует')

        return cleaned_data

    def save(self, commit=True):
        employee = super().save(commit=False)

        # Создаем пользователя Django
        user = User.objects.create_user(
            username=self.cleaned_data['username'],
            email=self.cleaned_data['email'],
            password=self.cleaned_data['password']
        )

        employee.user = user
        if commit:
            employee.save()
        return employee


class EmployeeProfileForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['name', 'phone', 'email']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }