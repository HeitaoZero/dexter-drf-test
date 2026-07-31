from rest_framework import serializers
from .models import *


class StudentSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=20, min_length=2)
    age = serializers.IntegerField(min_value=1, max_value=100)
    city = serializers.CharField()
    school = serializers.CharField()
    # sch = serializers.CharField(
    #     min_length=2, max_length=4, source="school"
    # )  # 使用source 指定字段来源，不能和字段名一致，可以跨表

    def create(self, validated_data):
        # validated_data 字典 前端传过来校验过的数据
        return Student.objects.create(**validated_data)

    def update(self, instance, validated_data):
        # instance.name = validated_data.get("name", instance.name)
        # instance.age = validated_data.get("age", instance.age)
        # instance.city = validated_data.get("city", instance.city)
        # instance.school = validated_data.get("school", instance.school)

        # 批量修改
        for key, value in validated_data.items():
            setattr(instance, key, value)
        instance.save()
        return instance

    # 局部钩子的校验validate_字段名
    def validate_name(self, value):
        if value.startswith("D"):
            raise serializers.ValidationError("名字不能以D开头")
        return value

    # 全局钩子
    def validate(self, attrs):
        name = attrs.get("name")
        age = attrs.get("age")
        if age < 18:
            raise serializers.ValidationError("必须年满18岁")
        return attrs


# 2026/07/31--12:42
# class BookSerializer(serializers.Serializer):
#     name = serializers.CharField(max_length=32)
#     price = serializers.IntegerField()
#     publish_detail = serializers.DictField()
#     author_list = serializers.ListField()


# 2026/07/31--12:47
class BookSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=32)
    price = serializers.IntegerField()
    publish_detail = serializers.SerializerMethodField()
    author_list = serializers.SerializerMethodField()

    def get_publish_detail(self, obj):
        return {
            "name": obj.publish.name,
            "city": obj.publish.city,
            "address": obj.publish.address,
        }

    def get_author_list(self, obj):
        return [
            {
                "name": author.name,
                "age": author.age,
                "addr": author.addr,
            }
            for author in obj.author.all()
        ]


# ----------------------------------------------
# class PublishSerializer(serializers.Serializer):
#     name = serializers.CharField()
#     city = serializers.CharField()
#     address = serializers.CharField()


# class AuthorSerializer(serializers.Serializer):
#     name = serializers.CharField()
#     age = serializers.IntegerField()
#     addr = serializers.CharField()


# class BookSerializer(serializers.Serializer):
#     name = serializers.CharField(max_length=32)
#     price = serializers.IntegerField()
#     publish = PublishSerializer()
#     author = AuthorSerializer(many=True)
# ----------------------------------------------
class BookSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=32)
    price = serializers.IntegerField()
    publish_id = serializers.CharField()
    author = serializers.ListField()

    def validate_publish(self, value):
        return value

    def create(self, validated_data):
        print(validated_data)
        author = validated_data.pop("author")
        book = Book.objects.create(**validated_data)  # 一对多关系
        book.author.add(*author)  # 多对多关系
        return book

    def update(self, instance, validated_data):
        author = validated_data.pop("author")
        for key, value in validated_data.items():
            setattr(instance, key, value)
        instance.author.set(author)
        instance.save()
        return instance


# --------CharField-----------
# max_length 最大长度
# min_length 最小长度
# allow_blank 是否允许为空
# trim_whitespace 是否去除空格


# help_text 提示信息
# error_messages 错误信息
# label 标签
# widget 输入框
# validators 验证器
# style 样式
# source 指定字段来源
# initial 初始值
# label 提示信息


#  --------IntegerField--------
# max_value 最大值
# min_value 最小值

#  --------DateTimeField--------
# input_formats 输入格式
# format 输出格式
# DateTimeField(format="%Y-%m-%d %H:%M:%S")

#  --------所有字段都有--------
# allow_null 是否允许为空
# default 默认值
# required 是否必填


# read_only 只读 表明该字段仅应用于序列化输出
# write_only 只写 表明该字段仅应用于序列化输入


# 序列化
# 1 写一个类，继承serializers.Serializer
# 2 在类中写字段，一个字段一个对象
# age=serializers.IntegerField()
# 3 在视图类views.py.实例化得到对象
#  对象=Serializer(instance=qs对象/单个对象,many=True/False)
#  对象.data 字典(many=false)或列表(many=True)

# 反序列化
# 1 写一个类，继承serializers.Serializer
# 2 在类中写字段，一个字段一个对象
# age=serializers.IntegerField()
# 3 在视图类views.py.实例化得到对象
#  对象=Serializer(data=request.data) # 新增，没有instance对象
#  对象=Serializer(instance=qs对象/单个对象,data=request.data) # 修改，有instance对象
# 4 校验数据
#  对象.is_valid() 是否合法
#  对象.errors 错误信息
#  对象.validated_data 字段合法后的数据
# 5 校验通过，就调用save--->触发序列化类得到create或update
#  对象.save() 保存数据
