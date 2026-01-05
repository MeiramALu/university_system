from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Classroom, StudentGroup, Schedule, Subject  # <-- Импорт Subject
from .serializers import ClassroomSerializer, StudentGroupSerializer, ScheduleSerializer, SubjectSerializer


class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer


# ClassroomViewSet и StudentGroupViewSet оставляем без изменений...
class ClassroomViewSet(viewsets.ModelViewSet):
    queryset = Classroom.objects.all()
    serializer_class = ClassroomSerializer


class StudentGroupViewSet(viewsets.ModelViewSet):
    queryset = StudentGroup.objects.all()
    serializer_class = StudentGroupSerializer


class ScheduleViewSet(viewsets.ModelViewSet):
    queryset = Schedule.objects.all()
    serializer_class = ScheduleSerializer

    def create(self, request, *args, **kwargs):
        try:
            return super().create(request, *args, **kwargs)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, *args, **kwargs):
        try:
            return super().update(request, *args, **kwargs)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['post'])
    def clear_all(self, request):
        Schedule.objects.all().delete()
        return Response({"status": "Очищено"})

    @action(detail=False, methods=['post'])
    def auto_generate(self, request):
        Schedule.objects.all().delete()

        groups = StudentGroup.objects.all()
        classrooms = Classroom.objects.order_by('capacity')

        # БЕРЕМ ПРЕДМЕТЫ ИЗ БАЗЫ
        subjects_pool = list(Subject.objects.all())

        if not subjects_pool:
            return Response({"error": "Нет предметов в базе! Добавьте их через админку."}, status=400)

        created_count = 0

        for group in groups:
            needed_lessons = 18
            lessons_scheduled = 0

            for day in range(1, 7):
                for hour in range(9, 15):
                    if lessons_scheduled >= needed_lessons: break

                    start_str = f"{hour:02d}:00:00"
                    end_str = f"{hour:02d}:50:00"

                    subject = subjects_pool[lessons_scheduled % len(subjects_pool)]  # Берем объект Subject

                    for room in classrooms:
                        if room.capacity < group.student_count: continue
                        if Schedule.objects.filter(classroom=room, day=day, start_time=start_str).exists(): continue
                        if Schedule.objects.filter(group=group, day=day, start_time=start_str).exists(): continue

                        Schedule.objects.create(
                            group=group,
                            classroom=room,
                            subject=subject,  # <-- Django сам возьмет ID
                            day=day,
                            start_time=start_str,
                            end_time=end_str
                        )
                        lessons_scheduled += 1
                        created_count += 1
                        break

        return Response({"status": f"Создано {created_count} пар!"})