from django import forms 
from .models import Tweets

class TweetForm(forms.ModelForm):
    content = forms.CharField(
        widget=forms.Textarea(attrs={'class':'form-control bg-black text-white','placeholder':"What's New",})
    )
    class Meta:
        model = Tweets
        fields = ['content']