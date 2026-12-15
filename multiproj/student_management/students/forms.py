from django import forms
from.models import Student

class StudenrForm(form,ModelForm):

    class Meta:
        model = Student
        field = '__all__'


    def clean_age(self):
        age = self.cleaned_data['age']

        if age < 18:
            raise forms.ValidationError(
                "Student age must be at the least 18."
            )

        return age