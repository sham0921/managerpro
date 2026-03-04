import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE','managerpro.settings')
import django
django.setup()
from faker import Faker
from managerapp.models import Emp


def insert(n):
    for i in range (n):

        fake=Faker()
        fname=fake.name()
        fdesig=fake.random_elements(["hr","dev","testting","UI"],1)[0]
        fsal=fake.random_int(min=10000,max=40000)
        fage=fake.random_int(min=19,max=40)
        Emp.objects.get_or_create(name=fname,sal=fsal,desig=fdesig,age=fage)
     
num=eval(input("enter the number"))
insert(num)
print(f"{num} record strored successfully")