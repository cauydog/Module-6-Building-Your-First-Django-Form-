"""Display and process a student information form."""
from django.shortcuts import render
from .forms import StudentInformationForm


def student_information(request):
    if request.method == 'POST':
        form = StudentInformationForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            return render(request, 'students/results.html', {
                'student': data,
            })
    else:
        form = StudentInformationForm()

    return render(request, 'students/form.html', {'form': form})
