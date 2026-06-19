from django import forms
from .models import Contest
from problems.models import ContestProblemSet


class ContestForm(forms.ModelForm):
    class Meta:
        model = Contest
        fields = ['title', 'description', 'problemset', 'start_time', 'end_time', 'is_public']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control-codara'}),
            'description': forms.Textarea(attrs={'class': 'form-control-codara', 'rows': 3}),
            'problemset': forms.Select(attrs={'class': 'form-control-codara'}),
            'start_time': forms.DateTimeInput(attrs={'class': 'form-control-codara', 'type': 'datetime-local'}),
            'end_time': forms.DateTimeInput(attrs={'class': 'form-control-codara', 'type': 'datetime-local'}),
            'is_public': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def __init__(self, *args, coach=None, **kwargs):
        super().__init__(*args, **kwargs)
        if coach:
            self.fields['problemset'].queryset = ContestProblemSet.objects.filter(coach=coach)
        self.fields['problemset'].required = False
