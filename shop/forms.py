from django import forms
from .models import Tovar


class TovarForm(forms.ModelForm):

    class Meta:

        model = Tovar

        fields = '__all__'

        widgets = {

            'naz': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Введите название товара'
            }),

            'cena': forms.NumberInput(attrs={
                'class': 'form-input',
                'placeholder': 'Введите цену'
            }),

            'skidka': forms.NumberInput(attrs={
                'class': 'form-input',
                'placeholder': 'Введите скидку'
            }),

            'foto': forms.FileInput(attrs={
                'class': 'form-input'
            }),

            'punkt': forms.Select(attrs={
                'class': 'form-input'
            }),
        }