from django import forms
from . models import *
from datetime import date

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['title', 'description']

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter course title'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter course description'
            }),
        }

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'comment']



class AssignmentForm(forms.ModelForm):
    class Meta:
        model = Assignment
        fields = ['title', 'description', 'due_date']

        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
            'due_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date','min': date.today().isoformat()}),
        }

class ExamForm(forms.ModelForm):
    class Meta:
        model = Exam
        fields = ['title']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'})
        }

class AIQuestionInputForm(forms.Form):

    question = forms.CharField(

        label='Enter Question',

        widget=forms.Textarea(
            attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Example: What is Python?'
            }
        )
    )

class QuestionForm(forms.ModelForm):
    class Meta:
        model = Question
        fields = '__all__'
        widgets = {
            'question_text': forms.Textarea(attrs={'class': 'form-control'}),
            'option1': forms.TextInput(attrs={'class': 'form-control'}),
            'option2': forms.TextInput(attrs={'class': 'form-control'}),
            'option3': forms.TextInput(attrs={'class': 'form-control'}),
            'option4': forms.TextInput(attrs={'class': 'form-control'}),
            # 'correct_answer': forms.TextInput(attrs={'class': 'form-control'}),
        }



class CourseVideoForm(forms.ModelForm):

    class Meta:

        model = CourseVideo

        fields = [
            'title',
            'video',
            'description',
            'duration_minutes',
            'unlock_after_days'
        ]

        widgets = {

            'title': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'video': forms.FileInput(attrs={
                'class': 'form-control'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control'
            }),

            'duration_minutes': forms.NumberInput(attrs={
                'class': 'form-control'
            }),

            'unlock_after_days': forms.NumberInput(attrs={
                'class': 'form-control'
            }),
        }

