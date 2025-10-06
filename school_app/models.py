from django.db import models

# Create your models here.
from django.db import models

# 1️⃣ One-to-One Relationship
class Principal(models.Model):
    name = models.CharField(max_length=100)
    experience = models.IntegerField()

    def __str__(self):
        return self.name


class School(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=200)
    principal = models.OneToOneField(Principal, on_delete=models.CASCADE)

    def __str__(self):
        return self.name


# 2️⃣ One-to-Many Relationship
class Teacher(models.Model):
    name = models.CharField(max_length=100)
    subject = models.CharField(max_length=50)
    school = models.ForeignKey(School, on_delete=models.CASCADE)

    def __str__(self):
        return self.name


# 3️⃣ Many-to-Many Relationship
class Student(models.Model):
    name = models.CharField(max_length=100)
    grade = models.CharField(max_length=10)
    teachers = models.ManyToManyField(Teacher)

    def __str__(self):
        return self.name
'''from school_app.models import *

# Create Principal and School
p1 = Principal.objects.create(name="Dr. Sharma", experience=15)
s1 = School.objects.create(name="Green Valley School", address="Pune", principal=p1)

# Create Teachers
t1 = Teacher.objects.create(name="Mr. Ramesh", subject="Maths", school=s1)
t2 = Teacher.objects.create(name="Ms. Kavita", subject="Science", school=s1)

# Create Students
st1 = Student.objects.create(name="Aarav", grade="8th")
st2 = Student.objects.create(name="Diya", grade="8th")

# Link Students ↔ Teachers (ManyToMany)
st1.teachers.add(t1, t2)
st2.teachers.add(t2)
# Get principal of a school
school = School.objects.get(name="Green Valley School")
print(school.principal.name)

# Get all teachers of a school
print(school.teacher_set.all())

# Get all students taught by a teacher
print(t2.student_set.all())

# Get all teachers of a student
print(st1.teachers.all())
Key Takeaways
Relationship	      Model Field      	           Example
One-to-One	        OneToOneField	                School ↔ Principal
One-to-Many	        ForeignKey	                    School → Teacher
Many-to-Many	    ManyToManyField         	Teacher ↔ Student
'''