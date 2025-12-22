from rest_framework import serializers
from .models import Subject, Course

class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = '__all__'

class CourseSerializer(serializers.ModelSerializer):
    subject_data = SubjectSerializer(source='subject', read_only=True)
    teacher_data = serializers.SerializerMethodField()
    
    class Meta:
        model = Course
        fields = '__all__'
    
    def get_teacher_data(self, obj):
        return {'id': obj.teacher.id, 'name': obj.teacher.name}
