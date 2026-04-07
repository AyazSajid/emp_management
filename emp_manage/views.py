from django.shortcuts import render, redirect, get_object_or_404
from .models import Employee
# Create your views here.

def allemployee(request):
    emp = Employee.objects.all()

    return render(request, "emp_manage/allemployee.html", {"allemployees":emp})

def singleemployee(request, empid):
    e = get_object_or_404(Employee, pk=empid)
    return render(request, "emp_manage/singleemployee.html", {"singleemp": e})


def addemployee(request):
    #   emp = Employee.objects.all()
    #   return render(request, "emp_manage/allemployee.html", {"allemployees":emp})

     if  request.method == "POST":
        employeeid = request.POST.get('employeeid')
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        address = request.POST.get('address')

        # Create object
        e = Employee()
        e.employeeid = employeeid
        e.name = name
        e.phone = phone
        e.email = email
        e.address = address
        
        e.save()
        return redirect("/allemployee")
     return render(request, "emp_manage/addemployee.html")


def deleteemployee(request, empid): 
    e = Employee.objects.get(pk= empid)
    e.delete()
    return redirect("allemployee")

def updateemployee(request, empid):
     e = Employee.objects.get(pk = empid)
    #  return redirect("allemployee")
     return render(request, "emp_manage/updateemployee.html", {"singleemp": e})

def doupdateemployee(request, empid):

    if request.method == "POST":

        emp = get_object_or_404(Employee, pk=empid)

        emp.employeeid = request.POST.get('employeeid')
        emp.name = request.POST.get('name')
        emp.phone = request.POST.get('phone')
        emp.email = request.POST.get('email')
        emp.address = request.POST.get('address')

        emp.save()

        return redirect('allemployee')

    return redirect('allemployee')