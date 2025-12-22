from rest_framework import serializers
from .models import Grade

class GradeSerializer(serializers.ModelSerializer):
    student_data = serializers.SerializerMethodField()
    course_data = serializers.SerializerMethodField()
    
    class Meta:
        model = Grade
        fields = '__all__'
    
    def get_student_data(self, obj):
        return {'id': obj.student.id, 'name': obj.student.name}
    
    def get_course_data(self, obj):
        return {'id': obj.course.id, 'name': obj.course.subject.name}
