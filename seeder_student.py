import os

from numba.scripts.generate_lower_listing import description

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "first_project.settings")
import django
django.setup()

import random
from first_app.models import Student, Teacher, Category, Product
from faker import Faker
fakegen = Faker()
def add_student():
    t = Student.objects.get_or_create(name = fakegen.company())[0]
    t.save()
    return t
def add_teacher():
    t = Teacher.objects.get_or_create(name = fakegen.company(), subject = fakegen.company())[0]
    t.save()
    return t
def add_category():
    t = Category.objects.get_or_create(name = fakegen.company())[0]
    t.save()
    return t
def seeder(N = 5):
    for i in range(N):
        name1 = add_category()
        product = Product.objects.get_or_create(category = name1, title = fakegen.company(), description = fakegen.texts(), price = fakegen.random_int())[0]
if __name__ == '__main__':
    print('seeder')
    seeder(10)
    print('seeder success')