from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, CoachProfile, StudentProfile


class CoachRegisterForm(UserCreationForm):
    first_name = forms.CharField(max_length=100, required=True)
    last_name = forms.CharField(max_length=100, required=True)
    phone_number = forms.CharField(max_length=20, required=False)
    years_of_experience = forms.IntegerField(min_value=0, required=True)
    top_rank = forms.CharField(max_length=100, required=False)
    price_per_month = forms.DecimalField(max_digits=8, decimal_places=2, required=True)
    linkedin_link = forms.URLField(required=False)
    codeforces_link = forms.URLField(required=False)
    description = forms.CharField(widget=forms.Textarea(attrs={'rows': 4}), required=False)

    class Meta:
        model = User
        fields = ["email", "first_name", "last_name", "password1", "password2"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control-codara'})


class StudentRegisterForm(UserCreationForm):
    first_name = forms.CharField(max_length=100, required=True)
    last_name = forms.CharField(max_length=100, required=True)
    phone_number = forms.CharField(max_length=20, required=False)
    university = forms.CharField(max_length=200, required=False)

    class Meta:
        model = User
        fields = ["email", "first_name", "last_name", "password1", "password2"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control-codara'})


class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["first_name", "last_name", "email"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control-codara'})


class CoachProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = CoachProfile
        fields = ["profile_photo", "bio", "phone_number", "years_of_experience",
                  "top_rank", "expertise", "university", "price_per_month",
                  "linkedin_link", "codeforces_link", "github_link", "description", "is_available"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            if name != "profile_photo" and name != "is_available":
                field.widget.attrs.update({'class': 'form-control-codara'})


class StudentProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = StudentProfile
        fields = ["profile_photo", "bio", "phone_number", "university",
                  "github_username", "linkedin_url", "codeforces_username",
                  "leetcode_username", "atcoder_username", "codechef_username"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            if name != "profile_photo":
                field.widget.attrs.update({'class': 'form-control-codara'})