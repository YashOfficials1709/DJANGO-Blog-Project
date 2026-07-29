from django import forms
from .models import Post,Comment

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'slug', 'body']

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['name','email','body']

class EmailPostForm(forms.Form):

    name = forms.CharField(
        max_length=50
    )

    email = forms.EmailField()

    to = forms.EmailField()

    comments = forms.CharField(
        required=False,
        widget=forms.Textarea
    )

class SearchForm(forms.Form):
    query = forms.CharField(
        label='Search',
        max_length=100,
        widget=forms.TextInput(attrs={
            'placeholder': 'Enter keyword...'
        })
    )
