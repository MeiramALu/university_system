from rest_framework import serializers
from .models import Classroom, StudentGroup, Schedule, Subject


class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = '__all__'


class ClassroomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Classroom
        fields = '__all__'


class StudentGroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentGroup
        fields = '__all__'


class ScheduleSerializer(serializers.ModelSerializer):
    classroom_details = ClassroomSerializer(source='classroom', read_only=True)
    group_details = StudentGroupSerializer(source='group', read_only=True)

    # Добавляем детали предмета для чтения (чтобы React видел название)
    subject_details = SubjectSerializer(source='subject', read_only=True)

    class Meta:
        model = Schedule
        fields = ['id', 'group', 'classroom', 'subject', 'day', 'start_time', 'end_time',
                  'classroom_details', 'group_details', 'subject_details']

    def validate(self, data):
        if self.instance:
            check_instance = Schedule(
                pk=self.instance.pk,
                group=data.get('group', self.instance.group),
                classroom=data.get('classroom', self.instance.classroom),
                subject=data.get('subject', self.instance.subject),
                day=data.get('day', self.instance.day),
                start_time=data.get('start_time', self.instance.start_time),
                end_time=data.get('end_time', self.instance.end_time)
            )
        else:
            check_instance = Schedule(**data)
        check_instance.clean()
        return data