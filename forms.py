from django import forms
from .models import Categoria, Pagamento


class BootstrapModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs["class"] = "form-check-input"
            elif isinstance(field.widget, forms.Select):
                field.widget.attrs["class"] = "form-select"
            else:
                field.widget.attrs["class"] = "form-control"


class CategoriaForm(BootstrapModelForm):
    class Meta:
        model = Categoria
        fields = ["nome", "descricao", "ativa"]
        widgets = {
            "descricao": forms.Textarea(attrs={"rows": 3}),
        }


class PagamentoForm(BootstrapModelForm):
    class Meta:
        model = Pagamento
        fields = ["titulo", "valor", "data_vencimento", "pago", "observacao", "categoria"]
        widgets = {
            "data_vencimento": forms.DateInput(attrs={"type": "date"}),
            "observacao": forms.Textarea(attrs={"rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["categoria"].queryset = Categoria.objects.filter(ativa=True)
