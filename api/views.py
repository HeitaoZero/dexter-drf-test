from django.shortcuts import get_object_or_404, render, HttpResponse

# Create yofromur views here.
from django.views import View
from rest_framework.views import APIView, get_view_name
from rest_framework.response import Response
from rest_framework.status import (
    HTTP_201_CREATED,
    HTTP_204_NO_CONTENT,
    HTTP_400_BAD_REQUEST,
    HTTP_200_OK,
    HTTP_404_NOT_FOUND,
    HTTP_500_INTERNAL_SERVER_ERROR,
)

from api.serializer import *
from api.models import *


class DemoView(APIView):
    def get(self, request):
        print(get_view_name(self))
        print(request.method)
        # print(request.META)
        return Response(
            data=["ok--get--demo", [1, 2, 3], {"name": "Dexter", "age": 18}],
            status=203,  # 状态码
            # status=HTTP_201_CREATED,
            headers={"name": "zhangsan"},
        )  # Response("ok--get--demo") ok--get--demo数据放入相应体中

    def post(self, request):
        print(get_view_name(self))
        print(request.method)
        print(request.data)
        print(request.GET is request.query_params)
        # request.GET 本质就是 request.query_params 为了迎合REST风格
        # request_request 原来老的request
        return HttpResponse("ok--post--demo")


from rest_framework.renderers import JSONRenderer, BrowsableAPIRenderer, StaticHTMLRenderer


class StudentView(APIView):
    # http://127.0.0.1:8000/api/v1/students/
    renderer_classes = [BrowsableAPIRenderer,JSONRenderer]

    def get(self, request):
        # 1 获取所有数据
        students = Student.objects.all()
        # 2 序列化 ---> drf提供的序列化类来完成 ---> 实例化得到对象时，需要传参数
        serializer = StudentSerializer(
            instance=students, many=True
        )  # many=True 多个数据
        # students = Student.objects.filter(name="Dexter")
        # students = Student.objects.filter(name__contains="Dexter")
        # students = Student.objects.filter(name__icontains="Dexter")
        # students = Student.objects.filter(name__startswith="Dexter")
        # 3 返回响应
        return Response(data=serializer.data)

    def post(self, request):
        # 1 获取数据
        data = request.data
        # 2 序列化类实例化得到对象
        serializer = StudentSerializer(data=data)
        # 3 数据校验
        if serializer.is_valid():
            # 4 保存---》不知道要保存在哪个表中---》所以一定要在序列化类中重写create 方法
            # serializer.save 如果是新增，会触发serializer.create方法的执行
            serializer.save()
            # 5 返回给前端新增对象 和状态码
            return Response(data=serializer.data, status=HTTP_201_CREATED)
        else:
            #  返回错误信息
            return Response(data=serializer.errors)  # 5 返回给前端错误信息


class StudentDetailView(APIView):
    # http://127.0.0.1:8000/api/v1/students/1/
    def get(self, request, pk):
        # 1 获取单个数据
        student = Student.objects.get(pk=pk)
        # 2 获取单个数据进行序列化
        serializer = StudentSerializer(instance=student)
        # 3 返回响应
        return Response(data=serializer.data)

    def put(self, request, pk):
        # 1 获取数据
        data = request.data
        # 2 获取对象
        student = Student.objects.get(pk=pk)
        # 3 创建序列化类对象
        serializer = StudentSerializer(instance=student, data=data)
        # 4 数据校验
        if serializer.is_valid():
            # 5 保存
            serializer.save()
            return Response(data=serializer.data)
        else:
            # 6 返回错误信息
            return Response(data=serializer.errors)

    def delete(self, request, pk):
        # student = Student.objects.get(pk=pk)
        student = get_object_or_404(Student, pk=pk)
        student.delete()
        return Response(status=HTTP_204_NO_CONTENT)


# ----------------作业----------------
import json


def wrapper(func):
    def inner(*args, **kwargs):
        request = args[0]
        try:
            # 只有是json格式编码才能转成功
            request.data = json.loads(request.body)
        except Exception as e:
            return HttpResponse("请使用json格式编码", e)
        print("开始执行")
        res = func(*args, **kwargs)
        print("结束执行")
        return res

    return inner


@wrapper
def index(request):
    return HttpResponse("ok")


#  序列化之定制返回格式 一对多关系
class BookDetailView(APIView):
    def get(self, request, pk):
        book = Book.objects.get(pk=pk)
        serializer = BookSerializer(instance=book)
        return Response(data=serializer.data)

    def put(self, request, pk):
        print(request.data)
        book = Book.objects.get(pk=pk)
        serializer = BookSerializer(instance=book, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(status=HTTP_200_OK)
        else:
            return Response(data=serializer.errors)


class BookListView(APIView):

    # def get(self, request):
    #     books = Book.objects.all()
    #     serializer = BookSerializer(instance=books, many=True)
    #     return Response(data=serializer.data)

    def post(self, request):
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(status=HTTP_201_CREATED)
        else:
            return Response(data=serializer.errors, status=HTTP_400_BAD_REQUEST)


# 写一个文件上传接口
from rest_framework.parsers import MultiPartParser, JSONParser, FormParser


class UploadFile(APIView):
    # 只处理form-data格式的数据
    parser_classes = [MultiPartParser]

    def post(self, request):
        # 这个接口只处理form-data格式的数据
        # assert request.content_type == "multipart/form-data"
        # 要求前端传的数据{name:"zdz",myfile:file}
        # 1 获取数据
        name = request.data.get("name")
        # 2 获取文件
        myfile = request.data.get("myfile")
        # 3 数据存到数据库，文件保存到本地
        print(name)
        print(myfile)
        assert myfile, "请上传文件"
        with open(myfile.name, "wb") as f:
            for line in myfile.chunks():
                f.write(line)

        # 4 返回结果给前端
        return Response(data={"status": "ok"})


# 方式二：全局配置--》所有接口都生效=====>settings.py
# 使用的规则是： 先用类中找parser_classes，没有再找settings.py中的parser_classes
