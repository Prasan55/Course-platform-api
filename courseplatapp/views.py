from django.shortcuts import render
from .serializers import StudentSerializer,CourseSerializer,InstructorSerializer
from .models import Student,Course,Instructor
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated,AllowAny,IsAdminUser
from rest_framework.exceptions import PermissionDenied
from rest_framework.throttling import UserRateThrottle,AnonRateThrottle
from rest_framework.filters import OrderingFilter
from rest_framework.pagination import LimitOffsetPagination

class MyPagination(LimitOffsetPagination):
    default_limit=3
    limit_query_param="query_limit"
    offset_query_param="query_offset"
    max_limit=7

#only admin and instructors are allowed to add courses
class GetCourseAPI(generics.ListCreateAPIView):
    queryset=Course.objects.all()
    serializer_class=CourseSerializer
    filter_backends=[OrderingFilter]
    ordering_fields=['course_name']
    pagination_class=MyPagination
    def get_permissions(self):
        if self.request.method=="GET":
            return [AllowAny()]
        if self.request.method=="POST":
            if hasattr(self.request.user,"instructor"):
                return [IsAuthenticated()]
            elif not hasattr(self.request.user,"instructor"):
                return [IsAdminUser()]
            else:
                raise PermissionDenied("Not authorized!") 
        return super().get_permissions()     
    def get_throttles(self):
        if self.request.method=="GET":
            return [AnonRateThrottle()]
        else:
            return [UserRateThrottle()]

#only admin is allowed to modify courses
class EditCourseAPI(generics.RetrieveUpdateDestroyAPIView):
    queryset=Course.objects.all()
    serializer_class=CourseSerializer
    def get_permissions(self):
        if self.request.method=="GET":
            return [AllowAny()]
        if self.request.method=="PUT" or self.request.method=="PATCH":
            return [IsAdminUser()]
        elif self.request.method=="DELETE":
            return [IsAdminUser()]
        else:
            raise PermissionDenied("Not authorized!")

#only admin is allowed to add students
class StudentAPI(generics.ListCreateAPIView):
    queryset=Student.objects.all()
    serializer_class=StudentSerializer
    throttle_classes=[AnonRateThrottle]
    filter_backends=[OrderingFilter]
    ordering_fields=['student_name']
    pagination_class=MyPagination
    def get_permissions(self):
        if self.request.method=="GET":
            return [AllowAny()]
        if self.request.method=="POST":
            return [IsAdminUser()]
        return super().get_permissions()
    
#only admin is allowed to modify student lists
class EditStudentAPI(generics.RetrieveUpdateDestroyAPIView):
    queryset=Student.objects.all()
    serializer_class=StudentSerializer
    def get_permissions(self):
        if self.request.method=="GET":
            return [AllowAny()]
        if self.request.method=="PUT" or self.request.method=="PATCH":
            return [IsAdminUser()]
        elif self.request.method=="DELETE":
            return [IsAdminUser()]
        return super().get_permissions()

#only admin is allowed to add instructors
class GetInstructorAPI(generics.ListCreateAPIView):
    queryset=Instructor.objects.all()
    serializer_class=InstructorSerializer
    throttle_classes=[AnonRateThrottle]
    def get_permissions(self):
        if self.request.method=="GET":
            return [AllowAny()]
        if self.request.method=="POST":
            return [IsAdminUser()]
        return super().get_permissions()
    
#only admin is allowed to modify instructors list
class EditInstructorAPI(generics.RetrieveUpdateDestroyAPIView):
    queryset=Instructor.objects.all()
    serializer_class=InstructorSerializer
    def get_permissions(self):
        if self.request.method=="PUT" or self.request.method=="PATCH":
            return [IsAdminUser()]
        elif self.request.method=="GET" or self.request.method=="DELETE":
            return [IsAdminUser()]
        return super().get_permissions()


# Create your views here.
