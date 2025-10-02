from django.contrib import admin

from first_app.models import Student, Teacher, Category, Product, About, Service

# Register your models here.
admin.site.register(Student)
admin.site.register(Teacher)
admin.site.register(Category)
admin.site.register(Product)
admin.site.register(About)
admin.site.register(Service)
