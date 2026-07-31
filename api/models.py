from django.db import models
from django.contrib import admin

# Create your models here.


class Student(models.Model):
    name = models.CharField(max_length=32)
    age = models.IntegerField()
    city = models.CharField(max_length=32)
    school = models.CharField(max_length=32)


class Publish(models.Model):
    name = models.CharField(max_length=32)
    address = models.CharField(max_length=32)
    city = models.CharField(max_length=32)


class Book(models.Model):
    name = models.CharField(max_length=32)
    price = models.IntegerField()
    publish = models.ForeignKey(
        to=Publish, to_field="id", on_delete=models.SET_NULL, null=True
    )
    author = models.ManyToManyField(to="Author")

    # 2026/07/31--12:42
    # @property
    # def publish_detail(self):
    #     return {
    #         "name": self.publish.name,
    #         "address": self.publish.address,
    #         "city": self.publish.city,
    #     }
    # @property
    # def author_list(self):
    #     return [
    #         {"name": author.name, "age": author.age, "addr": author.addr}
    #         for author in self.author.all()
    #     ]


class Author(models.Model):
    name = models.CharField(max_length=32)
    age = models.IntegerField()
    addr = models.CharField(max_length=32)


admin.site.register(Student)
