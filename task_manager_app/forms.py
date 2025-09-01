from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    
    class Meta:
        model =Task
        fields = ['title','description','status','created_at']

    #     Widgets=
    # {
    #     "title":forms.TextInput(attrs={'class':'form-control'}),
    #     "description":forms.TextInput(attrs={'class':'form-control'}),
    #     "status":forms.TextInput(attrs={'class':'form-control'}),
    #     "created_at":forms.DateInput(attrs={'class':'form-control','type':'date'}),
    # }
    

