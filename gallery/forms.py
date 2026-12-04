from django import forms
from .models import Hall, Exhibit


# 1. фильтр экспонатов
class ExhibitFilterForm(forms.Form):
    q = forms.CharField(label='Поиск', required=False, widget=forms.TextInput(attrs={'placeholder': 'Название или автор...'}))
    hall = forms.ModelChoiceField(label='Зал', queryset=Hall.objects.all(), required=False, empty_label='Все залы')
    year_from = forms.IntegerField(label='Год от', required=False, widget=forms.NumberInput(attrs={'placeholder': 'Например: 1800'}))


# 2. полу crud экспоната без делита
class ExhibitForm(forms.ModelForm):
    class Meta:
        model = Exhibit
        fields = ['title', 'author', 'creation_year', 'technique', 'description', 'hall']
        labels = {
            'title': 'Название экспоната',
            'author': 'Автор',
            'creation_year': 'Год создания',
            'technique': 'Техника исполнения',
            'description': 'Описание',
            'hall': 'Зал размещения',
        }
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }

    # валидация
    def clean_creation_year(self):
        year = self.cleaned_data.get('creation_year')
        if year is not None and year > 2026:
            raise forms.ValidationError('Год создания не может быть в будущем (больше 2026)!')
        return year
