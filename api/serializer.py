from rest_framework import serializers
from .models import Student


class StudentSerializer(serializers.Serializer):
    name = serializers.CharField()
    age = serializers.IntegerField()
    city = serializers.CharField()
    school = serializers.CharField()

    def create(self, validated_data):
        # validated_data 字典 前端传过来校验过的数据
        return Student.objects.create(**validated_data)

    def update(self, instance, validated_data):
        # instance.name = validated_data.get("name", instance.name)
        # instance.age = validated_data.get("age", instance.age)
        # instance.city = validated_data.get("city", instance.city)
        # instance.school = validated_data.get("school", instance.school)

        # 批量修改
        for (key, value) in validated_data.items():
            setattr(instance, key, value)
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
