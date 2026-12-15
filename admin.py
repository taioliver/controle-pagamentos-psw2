from django.contrib import admin
from .models import Categoria, Pagamento


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("nome", "ativa")
    list_filter = ("ativa",)
    search_fields = ("nome", "descricao")


@admin.register(Pagamento)
class PagamentoAdmin(admin.ModelAdmin):
    list_display = ("titulo", "valor", "data_vencimento", "pago", "categoria")
    list_filter = ("pago", "categoria", "data_vencimento")
    search_fields = ("titulo", "observacao")
    date_hierarchy = "data_vencimento"
