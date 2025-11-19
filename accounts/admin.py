from django.contrib import admin
from .models import User
from django.contrib.auth.admin import UserAdmin as UserBaseAdmin


@admin.register(User)
class UserAdmin(UserBaseAdmin):
    list_display = ['username', 'phone', 'email', 'is_staff']
    search_fields = ['username', 'phone']

    fieldsets = (
    ('Personal Info', {'fields': ('fullname', 'email', 'phone')})
    )
