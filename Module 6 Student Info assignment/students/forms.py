"""HTML form widgets and server-side validation for student details."""
from django import forms

MAJORS = [
    ('', 'Select a major'),
    ('Computer Science', 'Computer Science'),
    ('Software Development', 'Software Development'),
    ('Information Technology', 'Information Technology'),
    ('Business Administration', 'Business Administration'),
    ('Nursing', 'Nursing'),
    ('Undecided', 'Undecided'),
]
CLASS_STANDINGS = [
    ('Freshman', 'Freshman'),
    ('Sophomore', 'Sophomore'),
    ('Junior', 'Junior'),
    ('Senior', 'Senior'),
]
LANGUAGES = [
    ('Python', 'Python'),
    ('Java', 'Java'),
    ('JavaScript', 'JavaScript'),
    ('C++', 'C++'),
    ('C#', 'C#'),
    ('SQL', 'SQL'),
]

class StudentInformationForm(forms.Form):
    student_name = forms.CharField(label='Student Name', max_length=100, required=True,
                                   widget=forms.TextInput(attrs={'placeholder': 'Enter full name'}),
                                   error_messages={'required': 'Student Name cannot be blank.'})
    student_id = forms.CharField(label='Student ID', max_length=30, required=True,
                                 widget=forms.TextInput(attrs={'placeholder': 'Enter student ID'}),
                                 error_messages={'required': 'Student ID cannot be blank.'})
    major = forms.ChoiceField(label='Major', choices=MAJORS, required=True)
    class_standing = forms.ChoiceField(label='Class Standing', choices=CLASS_STANDINGS,
                                       widget=forms.RadioSelect, required=True)
    programming_languages = forms.MultipleChoiceField(label='Programming Languages Known',
                                                       choices=LANGUAGES, widget=forms.CheckboxSelectMultiple,
                                                       required=False)
    graduation_year = forms.IntegerField(label='Expected Graduation Year', required=True,
                                         min_value=2020, max_value=2100,
                                         widget=forms.NumberInput(attrs={'min': 2020, 'max': 2100}))
    comments = forms.CharField(label='Comments', required=False,
                               widget=forms.Textarea(attrs={'rows': 4, 'placeholder': 'Optional comments'}))

    def clean_student_name(self):
        name = self.cleaned_data['student_name'].strip()
        if not name:
            raise forms.ValidationError('Student Name cannot be blank.')
        return name

    def clean_student_id(self):
        student_id = self.cleaned_data['student_id'].strip()
        if not student_id:
            raise forms.ValidationError('Student ID cannot be blank.')
        return student_id
