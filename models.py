from django.db import models
from django.urls import reverse


class Categoria(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    ativa = models.BooleanField(default=True)

    class Meta:
        ordering = ["nome"]
        verbose_name = "Categoria"
        verbose_name_plural = "Categorias"

    def __str__(self):
        return self.nome

    def get_absolute_url(self):
        return reverse("categoria_detail", kwargs={"pk": self.pk})


class Pagamento(models.Model):
    titulo = models.CharField(max_length=150)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    data_vencimento = models.DateField()
    pago = models.BooleanField(default=False)
    observacao = models.TextField()
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT,
        related_name="pagamentos",
    )

    class Meta:
        ordering = ["data_vencimento", "titulo"]
        verbose_name = "Pagamento"
        verbose_name_plural = "Pagamentos"

    def __str__(self):
        return self.titulo

    def get_absolute_url(self):
        return reverse("pagamento_detail", kwargs={"pk": self.pk})
