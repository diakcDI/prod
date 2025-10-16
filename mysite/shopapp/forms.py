from django import forms

from shopapp.models import Product

class MultipleFileInput(forms.ClearableFileInput):
    """ стандартный класс с опцией множественного выбора файлов, что бы использовать в форме продукта"""
    allow_multiple_selected = True

class MultipleImageField(forms.ImageField):
    """ кастомное поле множественного выбора файла картинки """

    def __init__(self, *args, **kwargs):
        kwargs.setdefault("widget", MultipleFileInput())
        super().__init__(*args, **kwargs)
    def clean(self, data, initial=None):
        single_file_clean = super().clean
        if isinstance(data, (list, tuple)):
            result = [single_file_clean(d, initial) for d in data]
        else:
            result = single_file_clean(data, initial)
        return result

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = "name", "price", "description", "discount", "preview"


    images = MultipleImageField(
        label='Images',
        # widget=forms.ClearableFileInput(attrs={'multiple': True}), # так в курсе и так не работает
        required=False
    )

class CSVImportForm(forms.Form):
    csv_file = forms.FileField()
