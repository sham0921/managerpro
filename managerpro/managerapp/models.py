from django.db import models

# Create your models here.
class Custom_name(models.Manager):
    def get_queryset(self):
        return super().get_queryset().order_by('name')


class Myclass(models.Manager):
    def sal_filteration(self, min, max):
        return super().get_queryset().filter(sal__range=(min, max))
    

        


    

class Emp(models.Model):
    name=models.CharField(max_length=20)
    age=models.IntegerField()
    sal=models.FloatField()
    desig=models.CharField(max_length=20)
    # objects=Custom_name()
    objects=Myclass()