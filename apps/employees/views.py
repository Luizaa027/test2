from django.shortcuts import render
from apps.employees.models import Employee

# Create your views here.

def employee_list(request):
    employees = Employee.objects.latest('id')
    return render(request, 'employee_list.html')