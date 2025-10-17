from django.contrib import admin
from .models import Employee, Fund, Exhibit, Exhibition, Restoration, Movement

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('name', 'position', 'department', 'phone', 'email')
    list_filter = ('position', 'department')
    search_fields = ('name', 'email')

@admin.register(Fund)
class FundAdmin(admin.ModelAdmin):
    list_display = ('name', 'type', 'keeper')
    list_filter = ('type',)
    search_fields = ('name',)

@admin.register(Exhibit)
class ExhibitAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'status', 'current_location', 'fund', 'category')
    list_filter = ('status', 'category', 'fund')
    search_fields = ('title', 'author')

@admin.register(Exhibition)
class ExhibitionAdmin(admin.ModelAdmin):
    list_display = ('title', 'start_date', 'end_date', 'location')
    list_filter = ('start_date', 'end_date')
    search_fields = ('title', 'location')

@admin.register(Restoration)
class RestorationAdmin(admin.ModelAdmin):
    list_display = ('exhibit', 'start_date', 'end_date', 'restorer')
    list_filter = ('start_date', 'end_date', 'restorer')
    search_fields = ('exhibit__title', 'description')

@admin.register(Movement)
class MovementAdmin(admin.ModelAdmin):
    list_display = ('exhibit', 'from_location', 'to_location', 'date')
    list_filter = ('date',)
    search_fields = ('exhibit__title', 'from_location', 'to_location') 