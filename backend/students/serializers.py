from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    faculty_data = serializers.SerializerMethodField()
    
    class Meta:
        model = Student
        fields = ['id', 'name', 'group', 'faculty', 'student_id', 
                 'enrollment_year', 'scholarship', 'faculty_data']
    
    def get_faculty_data(self, obj):
        return {'id': obj.faculty.id, 'name': obj.faculty.name}