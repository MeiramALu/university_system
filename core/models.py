from django.db import models
from django.core.exceptions import ValidationError


# 1. Новая модель: Предметы
class Subject(models.Model):
    name = models.CharField("Название предмета", max_length=100)

    def __str__(self):
        return self.name


class Classroom(models.Model):
    number = models.CharField("Номер аудитории", max_length=20)
    capacity = models.PositiveIntegerField("Вместимость")

    def __str__(self):
        return f"{self.number} ({self.capacity} мест)"


class StudentGroup(models.Model):
    name = models.CharField("Группа", max_length=50)
    student_count = models.PositiveIntegerField("Кол-во студентов")
    course = models.PositiveIntegerField("Курс")

    def __str__(self):
        return f"{self.name} ({self.student_count} чел.)"


class Schedule(models.Model):
    DAYS = [
        (1, 'Понедельник'), (2, 'Вторник'), (3, 'Среда'),
        (4, 'Четверг'), (5, 'Пятница'), (6, 'Суббота')
    ]

    group = models.ForeignKey(StudentGroup, on_delete=models.CASCADE, verbose_name="Группа")
    classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE, verbose_name="Аудитория")

    # ИЗМЕНЕНИЕ ЗДЕСЬ: Теперь это ссылка на таблицу Subject, а не просто текст
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, verbose_name="Предмет")

    day = models.IntegerField("День недели", choices=DAYS)
    start_time = models.TimeField("Начало")
    end_time = models.TimeField("Конец")

    def clean(self):
        if self.group.student_count > self.classroom.capacity:
            raise ValidationError(f"Группа не влезает!")

        # Проверка занятости комнаты
        if Schedule.objects.filter(classroom=self.classroom, day=self.day, start_time__lt=self.end_time,
                                   end_time__gt=self.start_time).exclude(pk=self.pk).exists():
            raise ValidationError("Аудитория занята!")

        # Проверка занятости группы
        if Schedule.objects.filter(group=self.group, day=self.day, start_time__lt=self.end_time,
                                   end_time__gt=self.start_time).exclude(pk=self.pk).exists():
            raise ValidationError("Группа занята!")

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)