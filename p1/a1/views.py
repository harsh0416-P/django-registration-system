from django.shortcuts import render

from.forms import RegistrationForm

def home(request):
    return render(request,'index.html')

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():
            student=form.cleaned_data.copy()
            student['department_display']=dict(
                form.fields['department'].choices
            )[student['department']]
            student['semester_display']=dict(
                form.fields['semester'].choices
            )[student['semester']]
            return render(request,'output.html',{'i':student})
    else:
        form=RegistrationForm()

    return render(request,'register.html',{'form':form})
