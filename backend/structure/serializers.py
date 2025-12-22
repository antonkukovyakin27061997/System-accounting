from rest_framework import serializers
from .models import University, Faculty, Department

class UniversitySerializer(serializers.ModelSerializer):
    class Meta:
        model = University
        fields = '__all__'



class FacultySerializer(serializers.ModelSerializer):
    university_data = UniversitySerializer(source='university', read_only=True)
    university_name = serializers.CharField(source='university.name',read_only=True)
    
    class Meta:
        model = Faculty
        fields = ['id', 'name', 'short_name', 'university', 'building', 'university_data','university_name']

class DepartmentSerializer(serializers.ModelSerializer):
    faculty_data = FacultySerializer(source='faculty', read_only=True)
    
    class Meta:
        model = Department
        fields = ['id', 'name', 'faculty', 'office', 'faculty_data']