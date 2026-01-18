from django.contrib import admin
from .models import Student, AboutUs, ContactUs

# Register your models here.

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'age', 'course', 'enrollment_date', 'gpa')
    list_filter = ('course', 'enrollment_date')
    search_fields = ('name', 'email', 'course')
    ordering = ('name',)


@admin.register(AboutUs)
class AboutUsAdmin(admin.ModelAdmin):
    list_display = ('title',)
    search_fields = ('title', 'description')


@admin.register(ContactUs)
class ContactUsAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'email', 'subject')
    ordering = ('-created_at',)
    readonly_fields = ('created_at',)
