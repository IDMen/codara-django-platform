from django import forms
from .models import ContestProblemSet, DailyTaskProblemSet


class ContestProblemSetForm(forms.ModelForm):
    class Meta:
        model = ContestProblemSet
        fields = ['title', 'description', 'difficulty', 'tags', 'problems_links', 'is_published']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control-codara', 'placeholder': 'e.g. DP Beginner Set'}),
            'description': forms.Textarea(attrs={'class': 'form-control-codara', 'rows': 3}),
            'difficulty': forms.Select(attrs={'class': 'form-control-codara'}),
            'tags': forms.TextInput(attrs={'class': 'form-control-codara', 'placeholder': 'DP, Graphs, Trees'}),
            'problems_links': forms.Textarea(attrs={'class': 'form-control-codara', 'rows': 6, 'placeholder': 'https://codeforces.com/...\nhttps://leetcode.com/...'}),
            'is_published': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

class DailyTaskProblemSetForm(forms.ModelForm):
    class Meta:
        model = DailyTaskProblemSet
        fields = ['title', 'description', 'difficulty', 'tags', 'problems_links', 'reward_points', 'is_published']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control-codara', 'placeholder': 'e.g. Daily DP Challenge'}),
            'description': forms.Textarea(attrs={'class': 'form-control-codara', 'rows': 3}),
            'difficulty': forms.Select(attrs={'class': 'form-control-codara'}),
            'tags': forms.TextInput(attrs={'class': 'form-control-codara', 'placeholder': 'DP, Arrays'}),
            'problems_links': forms.Textarea(attrs={'class': 'form-control-codara', 'rows': 4, 'placeholder': 'https://codeforces.com/...'}),
            'reward_points': forms.NumberInput(attrs={'class': 'form-control-codara'}),
            'is_published': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
