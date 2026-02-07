from django import forms

from .models import *

class Dept_Model(forms.ModelForm):
    
    class Meta:
        model = DepartmentModel
        fields = '__all__'
        
        
class Employee_Form(forms.ModelForm):
    
    class Meta:
        model = EmployeeModel
        fields = '__all__'
        
        widgets = {
            'name' :  forms.TextInput(attrs={'placeholder':'Emter your name'}),
            'Joining_date' : forms.DateInput(attrs={'type':'date'})
        }
        
        
        
class INFO_MODEL(forms.ModelForm):
    
    class Meta:
        model = Info_Model
        fields = '__all__'
        
        
class Salary_Form(forms.ModelForm):
    
    class Meta:
        model = SalaryModel
        fields = '__all__'
        exclude = ['total_salary']