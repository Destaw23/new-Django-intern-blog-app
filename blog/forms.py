from django import forms
from .models import Blog
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
class BlogForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = [
            'title',
            'content',
            'isPublished'
        ]
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'w-full p-3 border-2 border-gray-300 rounded-lg text-base focus:outline-none focus:ring-1  focus:border-black',
                'placeholder': 'Enter blog title',
            }),

            'content': forms.Textarea(attrs={
                'class': 'w-full p-3 border-2 border-gray-300 rounded-lg text-base min-h-44 resize-y focus:outline-none focus:ring-1  focus:border-black',
                'placeholder': 'Write your blog here...',
            }),

            'isPublished': forms.CheckboxInput(attrs={
                'class': 'w-5 h-5 mr-2 text-blue-600 rounded',
            }),
        }

class RegisterForm(UserCreationForm):
    #email = forms.EmailField()
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].help_text = None
        self.fields['password1'].help_text = None
        self.fields['password2'].help_text = None

        