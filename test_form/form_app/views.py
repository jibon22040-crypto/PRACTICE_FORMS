from django.shortcuts import render,redirect
from .forms import *
from .models import *


def Department_List(request):
    department_data = DepartmentModel.objects.all()
    
    
    return render(request,'d_model/department_list.html',{'department_data':department_data})


def Add_Department(request):
    if request.method == "POST":
        dept_form = Dept_Model(request.POST,request.FILES)
        if dept_form.is_valid():
            dept_form.save()
            return redirect('Department_List')
    else:
        dept_form = Dept_Model()
    return render(request,'d_model/add_department.html',{'dept_form':dept_form})


def Edit_Department(request,id):
    department_data = DepartmentModel.objects.get(id = id)
    if request.method == "POST":
        dept_form = Dept_Model(request.POST,request.FILES,instance=department_data)
        if dept_form.is_valid():
            dept_form.save()
            return redirect('Department_List')
    else:
        dept_form = Dept_Model(instance=department_data)
    return render(request,'d_model/add_department.html',{'dept_form':dept_form})


def Delete_Department(request,id):
    DepartmentModel.objects.get(id = id).delete()
    return redirect('Department_List')



def Info_List(request):
    
    info_data = Info_Model.objects.all()
    
    return render(request,'i_model/info_list.html',{'info_data':info_data})



def Add_Info (request):
    
    if request.method == "POST":
        info_data = INFO_MODEL(request.POST,request.FILES)
        
        if info_data.is_valid():
            info_data.save()
            
            return redirect('Info_List')
    else:
        info_data =  INFO_MODEL()   
    return render(request,'I_model/add_info.html',{'info_data':info_data})


def Edit_Info (request,id):
    info_data = Info_Model.objects.get(id = id)
    
    if request.method == "POST":
        info_data = INFO_MODEL(request.POST,request.FILES,instance=info_data)
        
        if info_data.is_valid():
            info_data.save()
            
            return redirect('Info_List')
    else:
        info_data =  INFO_MODEL(instance=info_data)
           
    return render(request,'I_model/add_info.html',{'info_data':info_data})



def Delete_Info (request,id):
    Info_Model.objects.get(id = id).delete()
    return redirect('Info_List')




def Employee_List(request):
    
    employee_data = EmployeeModel.objects.all()
    
    return render(request,'e_model/employee_list.html',{'employee_data':employee_data})



def Employee_Add (request):
    
    if request.method == "POST":
        employee_data = Employee_Form(request.POST,request.FILES)
        
        if employee_data.is_valid():
            employee_data.save()
            
            return redirect('Employee_List')
    else:
        employee_data =  Employee_Form()   
    return render(request,'e_model/add_employee.html',{'employee_data':employee_data})


def Employee_Edit (request,id):
    employee_data = EmployeeModel.objects.get(id=id)
    if request.method == "POST":
        employee_data = Employee_Form(request.POST,request.FILES,instance=employee_data)
        
        if employee_data.is_valid():
            employee_data.save()
            
            return redirect('Employee_List')
    else:
        employee_data =  Employee_Form(instance=employee_data)   
    return render(request,'e_model/add_employee.html',{'employee_data':employee_data})

def Delete_Employee (request,id):
    EmployeeModel.objects.get(id=id).delete()
    return redirect('Employee_List')


def Salary_List(request):
    salary_list = SalaryModel.objects.all()
    return render(request, 's_model/salary_list.html',{'salary_list':salary_list})


def Add_Salary(request):
    if request.method == 'POST':
        salary_form = Salary_Form(request.POST)
        if salary_form.is_valid():
            salary = salary_form.save(commit=False)
            # salary.status = 'Paid'
            salary.total_salary = salary.basic_salary + salary.bonus
            salary.save()
            return  redirect('Salary_List')
    else:
        salary_form = Salary_Form()
    return render(request, 's_model/add_salary.html', {'salary_form': salary_form})


def Edit_Salary(request,id):
    salary_list = SalaryModel.objects.get(id=id)
    if request.method == 'POST':
        salary_form = Salary_Form(request.POST,instance=salary_list)
        if salary_form.is_valid():
            salary = salary_form.save(commit=False)
            # salary.status = 'Paid'
            salary.total_salary = salary.basic_salary + salary.bonus
            salary.save()
            return  redirect('Salary_List')
    else:
        salary_form = Salary_Form(instance=salary_list)
    return render(request, 's_model/add_salary.html', {'salary_form': salary_form})


def Delete_Salary(request,id):
    SalaryModel.objects.get(id=id).delete()
    return  redirect('Salary_List')