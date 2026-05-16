from django import forms


class LetterGuessForm(forms.Form):
    letter = forms.CharField(max_length=1)
