from rest_framework import serializers
from .models import Student,Course,Instructor
class StudentSerializer(serializers.ModelSerializer):
    courses=serializers.StringRelatedField(many=True,read_only=True)
    class Meta:
        model=Student
        fields=["student_id","student_name","courses"]
class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model=Course
        fields=["course_id","course_name","inst_id"]
    def validate_course_name(self,object):
        if Course.objects.filter(course_name=object).exists():
            raise serializers.ValidationError("course name already exists!")
        else:
            return object
class InstructorSerializer(serializers.ModelSerializer):
    courses_created=serializers.StringRelatedField(many=True,read_only=True)
    class Meta:
        model=Instructor
        fields=["instructor_id","instructor_name","courses_created"]