from django import forms

class EnquiryForm(forms.Form):
    full_name = forms.CharField(max_length=100)
    phone_number = forms.CharField(max_length=15)    
    email = forms.EmailField()
    message = forms.CharField(widget=forms.Textarea)
    class_name = forms.CharField(max_length=100)
    