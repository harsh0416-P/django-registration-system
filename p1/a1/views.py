import logging

from django.shortcuts import render
from pymongo.errors import PyMongoError

from .forms import RegistrationForm
from .mongodb import list_students, save_student

logger = logging.getLogger(__name__)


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
            try:
                save_student(student)
            except PyMongoError as error:
                logger.error(
                    'Could not save student registration to MongoDB (%s).',
                    type(error).__name__,
                )
                form.add_error(
                    None,
                    'We could not save your registration right now. Please try again later.',
                )
            else:
                try:
                    students = list_students()
                except PyMongoError as error:
                    logger.error(
                        'Student was saved but registrations could not be loaded from MongoDB (%s).',
                        type(error).__name__,
                    )
                    return render(
                        request,
                        'output.html',
                        {
                            'students': [student],
                            'display_error': 'Your student details were saved, but we could not load the other registrations right now.',
                        },
                    )
                return render(request, 'output.html', {'students': students})
    else:
        form=RegistrationForm()

    return render(request,'register.html',{'form':form})
