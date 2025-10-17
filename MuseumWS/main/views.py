from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib import messages
from django.db.models import Q, Sum
from django.utils import timezone
from .models import *
from .forms import *


def is_keeper(user):
    return user.groups.filter(name='Хранители').exists()


def is_restorer(user):
    return user.groups.filter(name='Реставраторы').exists()


def is_guide(user):
    return user.groups.filter(name='Экскурсоводы').exists()


def is_admin(user):
    return user.groups.filter(name='Администраторы').exists()


def index(request):
    """Главная страница"""
    exhibitions = Exhibition.objects.filter(end_date__gte=timezone.now()).order_by('start_date')[:5]
    context = {
        'exhibitions': exhibitions,
    }

    if request.user.is_authenticated:
        if is_admin(request.user) or is_keeper(request.user):
            context.update({
                'exhibits_count': Exhibit.objects.count(),
                'funds_count': Fund.objects.count(),
                'exhibitions_count': Exhibition.objects.count(),
                'employees_count': Employee.objects.count(),
            })
        elif is_guide(request.user):
            context.update({
                'exhibitions_count': Exhibition.objects.count(),
            })

    return render(request, 'main/index.html', context)


@login_required
def exhibit_list(request):
    """Список экспонатов"""
    exhibits = Exhibit.objects.all()
    
    selected_category = request.GET.get('category')
    if selected_category:
        exhibits = exhibits.filter(category=selected_category)
        
    context = {
        'exhibits': exhibits,
        'categories': [{'id': choice[0], 'name': choice[1]} for choice in Exhibit.CATEGORY_CHOICES],
        'selected_category': selected_category,
    }
    return render(request, 'main/exhibit_list.html', context)


@login_required
def exhibit_create(request):
    """Создание нового экспоната"""
    if request.method == 'POST':
        form = ExhibitForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Экспонат успешно создан')
            return redirect('exhibit_list')
    else:
        form = ExhibitForm()
    return render(request, 'main/exhibit_form.html', {'form': form})


@login_required
def exhibit_detail(request, pk):
    """Детальная информация об экспонате"""
    exhibit = Exhibit.objects.get(pk=pk)
    return render(request, 'main/exhibit_detail.html', {'exhibit': exhibit})


@login_required
def exhibit_update(request, pk):
    """Обновление информации об экспонате"""
    exhibit = Exhibit.objects.get(pk=pk)
    if request.method == 'POST':
        form = ExhibitForm(request.POST, instance=exhibit)
        if form.is_valid():
            form.save()
            messages.success(request, 'Информация об экспонате обновлена')
            return redirect('exhibit_detail', pk=pk)
    else:
        form = ExhibitForm(instance=exhibit)
    return render(request, 'main/exhibit_form.html', {'form': form})


@login_required
def exhibit_delete(request, pk):
    """Удаление экспоната"""
    exhibit = get_object_or_404(Exhibit, pk=pk)
    if request.method == 'POST':
        exhibit.delete()
        messages.success(request, 'Экспонат успешно удален')
        return redirect('exhibit_list')
    return render(request, 'main/delete_confirm.html', {
        'object': exhibit,
        'object_name': 'экспонат',
        'back_url': 'exhibit_detail',
    })


@login_required
def fund_list(request):
    """Список фондов"""
    funds = Fund.objects.all()
    return render(request, 'main/fund_list.html', {'funds': funds})


@login_required
def fund_create(request):
    """Создание нового фонда"""
    if request.method == 'POST':
        form = FundForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Фонд успешно создан')
            return redirect('fund_list')
    else:
        form = FundForm()
    return render(request, 'main/fund_form.html', {'form': form})


@login_required
def fund_delete(request, pk):
    """Удаление фонда"""
    fund = get_object_or_404(Fund, pk=pk)
    if request.method == 'POST':
        fund.delete()
        messages.success(request, 'Фонд успешно удален')
        return redirect('fund_list')
    return render(request, 'main/delete_confirm.html', {
        'object': fund,
        'object_name': 'фонд',
        'back_url': 'fund_detail',
    })


@login_required
def fund_detail(request, pk):
    """Детальная информация о фонде"""
    fund = Fund.objects.get(pk=pk)
    exhibits = fund.exhibit_set.all()
    return render(request, 'main/fund_detail.html', {'fund': fund, 'exhibits': exhibits})


@login_required
def fund_update(request, pk):
    """Обновление информации о фонде"""
    fund = Fund.objects.get(pk=pk)
    if request.method == 'POST':
        form = FundForm(request.POST, instance=fund)
        if form.is_valid():
            form.save()
            messages.success(request, 'Информация о фонде обновлена')
            return redirect('fund_detail', pk=pk)
    else:
        form = FundForm(instance=fund)
    return render(request, 'main/fund_form.html', {'form': form})


@login_required
def exhibition_list(request):
    """Список выставок"""
    now = timezone.now().date()
    active = Exhibition.objects.filter(end_date__gte=now).order_by('start_date')
    past = Exhibition.objects.filter(end_date__lt=now).order_by('-end_date')
    return render(request, 'main/exhibition_list.html', {
        'active': active,
        'past': past
    })


@login_required
def exhibition_create(request):
    """Создание новой выставки"""
    if request.method == 'POST':
        form = ExhibitionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Выставка успешно создана')
            return redirect('exhibition_list')
    else:
        form = ExhibitionForm()
    return render(request, 'main/exhibition_form.html', {'form': form})


@login_required
def exhibition_delete(request, pk):
    """Удаление выставки"""
    exhibition = get_object_or_404(Exhibition, pk=pk)
    if request.method == 'POST':
        exhibition.delete()
        messages.success(request, 'Выставка успешно удалена')
        return redirect('exhibition_list')
    return render(request, 'main/delete_confirm.html', {
        'object': exhibition,
        'object_name': 'выставку',
        'back_url': 'exhibition_list',
    })


@login_required
def exhibition_update(request, pk):
    """Обновление информации о выставке"""
    exhibition = get_object_or_404(Exhibition, pk=pk)
    if request.method == 'POST':
        form = ExhibitionForm(request.POST, instance=exhibition)
        if form.is_valid():
            form.save()
            messages.success(request, 'Информация о выставке обновлена')
            return redirect('exhibition_list')
    else:
        form = ExhibitionForm(instance=exhibition)
    return render(request, 'main/exhibition_form.html', {'form': form})


@login_required
@permission_required('main.add_restoration', raise_exception=True)
def restoration_create(request):
    """Создание новой реставрации"""
    if request.method == 'POST':
        form = RestorationForm(request.POST)
        if form.is_valid():
            restoration = form.save()
            # Обновляем статус экспоната
            exhibit = restoration.exhibit
            exhibit.status = 'restoration'
            exhibit.save()
            messages.success(request, 'Реставрация успешно создана')
            return redirect('exhibit_detail', pk=exhibit.pk)
    else:
        form = RestorationForm()
    return render(request, 'main/restoration_form.html', {'form': form})


@login_required
@permission_required('main.add_movement', raise_exception=True)
def movement_create(request):
    """Создание нового перемещения"""
    if request.method == 'POST':
        form = MovementForm(request.POST)
        if form.is_valid():
            movement = form.save()
            # Обновляем текущее местоположение экспоната
            exhibit = movement.exhibit
            exhibit.current_location = movement.to_location
            exhibit.save()
            messages.success(request, 'Перемещение успешно создано')
            return redirect('exhibit_detail', pk=exhibit.pk)
    else:
        form = MovementForm()
    return render(request, 'main/movement_form.html', {'form': form})


@login_required
def employee_list(request):
    """Список сотрудников"""
    employees = Employee.objects.all()
    return render(request, 'main/employee_list.html', {'employees': employees})


@login_required
def employee_create(request):
    """Создание нового сотрудника"""
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Сотрудник успешно создан')
            return redirect('employee_list')
    else:
        form = EmployeeForm()
    return render(request, 'main/employee_form.html', {'form': form})


@login_required
def employee_delete(request, pk):
    """Удаление сотрудника"""
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        user = employee.user
        employee.delete()
        user.delete()
        messages.success(request, 'Сотрудник успешно удален')
        return redirect('employee_list')
    return render(request, 'main/delete_confirm.html', {
        'object': employee,
        'object_name': 'сотрудника',
        'back_url': 'employee_list',
    })


@login_required
def employee_update(request, pk):
    """Обновление информации о сотруднике"""
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        form = EmployeeProfileForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            messages.success(request, 'Информация о сотруднике обновлена')
            return redirect('employee_list')
    else:
        form = EmployeeProfileForm(instance=employee)
    return render(request, 'main/employee_form.html', {'form': form})


@login_required
def profile_update(request):
    """Обновление профиля текущего пользователя"""
    employee = request.user.employee
    if request.method == 'POST':
        form = EmployeeProfileForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            messages.success(request, 'Ваш профиль обновлен')
            return redirect('home')
    else:
        form = EmployeeProfileForm(instance=employee)
    return render(request, 'main/employee_form.html', {'form': form})