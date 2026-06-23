from django import forms

class PathForm(forms.Form):
    path = forms.CharField(
        label='Folder Path',
        max_length=500,
        widget=forms.TextInput(
            attrs={
                'placeholder': 'Enter Your Folder Path',
                'class': 'form-control'
            }
        )
    )