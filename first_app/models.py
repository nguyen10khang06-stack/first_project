from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=255, unique = True)
    def __str__(self):
        return self.name

class Teacher(models.Model):
    title = models.CharField(max_length=255, unique = True)
    subject = models.CharField(max_length=255, unique = True)
    def __str__(self):
        return self.title + ' - ' + self.subject

class Category(models.Model):
    name = models.CharField(max_length=255, unique = True)
    def __str__(self):
        return self.name

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    title = models.CharField(max_length=255, unique = True)
    description = models.TextField()
    price = models.FloatField()
    def __str__(self):
        return f"Title: {self.title} - Price: {self.price} - Category: {self.category}"

class About(models.Model):
    name = models.CharField(max_length=255, unique = True)
    title = models.CharField(max_length=255, unique = True)
    description = models.TextField(unique = True)
    content = models.TextField(unique = True)
    def __str__(self):
        return self.title

class Service(models.Model):
    name = models.CharField(max_length=255, unique = True)
    description = models.TextField(unique = True)
    image = models.TextField(unique = True)
    def __str__(self):
        return self.name