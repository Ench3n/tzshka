from django.db import models

class Subject(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Назва предмета")
    description = models.TextField(blank=True, verbose_name="Опис")

    def __str__(self):
        return self.name

class Teacher(models.Model):
    first_name = models.CharField(max_length=50, verbose_name="Ім'я")
    last_name = models.CharField(max_length=50, verbose_name="Прізвище")
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, verbose_name="Предмет")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class SchoolClass(models.Model):
    name = models.CharField(max_length=10, unique=True, verbose_name="Назва класу")
    year = models.IntegerField(verbose_name="Рік навчання")

    def __str__(self):
        return self.name

class Student(models.Model):
    first_name = models.CharField(max_length=50, verbose_name="Ім'я")
    last_name = models.CharField(max_length=50, verbose_name="Прізвище")
    school_class = models.ForeignKey(SchoolClass, on_delete=models.CASCADE, verbose_name="Клас")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Schedule(models.Model):
    day_of_week = models.CharField(max_length=20, verbose_name="День тижня")
    start_time = models.TimeField(verbose_name="Час початку")
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    school_class = models.ForeignKey(SchoolClass, on_delete=models.CASCADE)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)

class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    grade_value = models.IntegerField(verbose_name="Оцінка")
    date = models.DateField(verbose_name="Дата")