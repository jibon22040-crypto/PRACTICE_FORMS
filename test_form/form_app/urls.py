from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    path('',Department_List,name='Department_List'),
    path('Add_Department/',Add_Department,name='Add_Department'),
    path('Edit_Department/<int:id>/',Edit_Department,name='Edit_Department'),
    path('Delete_Department/<int:id>/',Delete_Department,name='Delete_Department'),
    
    path('Info_List/',Info_List,name='Info_List'),
    path('Add_Info/',Add_Info,name='Add_Info'),
    path('Edit_Info/<int:id>/',Edit_Info,name='Edit_Info'),
    path('Delete_Info/<int:id>/',Delete_Info,name='Delete_Info'),
    
    path('Employee_List/',Employee_List,name='Employee_List'),
    path('Employee_Add/',Employee_Add,name='Employee_Add'),
    path('Employee_Edit/<int:id>/',Employee_Edit,name='Employee_Edit'),
    path('Delete_Employee/<int:id>/',Delete_Employee,name='Delete_Employee'),
    
    path('Salary_List/',Salary_List,name='Salary_List'),
    path('Add_Salary/',Add_Salary,name='Add_Salary'),
    path('Edit_Salary/<int:id>/',Edit_Salary,name='Edit_Salary'),
    path('Delete_Salary/<int:id>/',Delete_Salary,name='Delete_Salary'),
]
