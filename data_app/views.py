
from django.shortcuts import render

from .models import my_Table


# Create your views here.

def Table_show(request):
    table=my_Table.objects.all()
    if request.method=='POST':
        name=request.POST['name']
        email=request.POST['email']
        table1=my_Table(name=name,email=email)
        table1.save()
    return render(request,'table.html',{'table':table})
