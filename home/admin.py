from django.utils.html import format_html
from django.contrib import admin
from .models import Product, UserForm, School , Student
Student.objects.filter(school__isnull=True)

s = School.objects.first()
for student in Student.objects.filter(school__isnull=True):
    student.school = s
    student.save()

class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "price", "description", "created_at","updated_at", "image")
    search_fields = ("name", "description")
    list_filter = ("created_at","updated_at")
    readonly_fields = ("created_at", "updated_at")

    def image_tag(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="70" height="30" style="object-fit: cover;" />', obj.image.url)
        return "No Image"
    image_tag.short_description = "Uploaded_Image"

admin.site.register(Product, ProductAdmin)

class UserFormAdmin(admin.ModelAdmin):
    list_display = ("id", "Username", "Password", "password_mask")
    search_fields = ("Username", "Password")
    
    def password_mask(self, obj):
        return "********"
    password_mask.short_description = "Password"
    
admin.site.register(UserForm, UserFormAdmin)

class SchoolAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)
admin.site.register(School, SchoolAdmin)

class studentAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "age", "grade", "school", "created_at", "updated_at")
    search_fields = ("name", "grade")
    list_filter = ("age", "school", "created_at", "updated_at")
    readonly_fields = ("created_at", "updated_at")
    list_per_page = 10

admin.site.register(Student, studentAdmin)