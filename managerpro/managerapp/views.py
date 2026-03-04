from django.shortcuts import render
from .models import Emp

# Create your views here.
def ext_views(request):

    data=Emp.objects.sal_filteration(18000,25000)
    return render(request,'index.html',{'data':data})