from datetime import date
from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Categoria, Pagamento


class ControlePagamentosTests(TestCase):
    def setUp(self):
        self.usuario = User.objects.create_user(username="teste", password="SenhaForte123")
        self.categoria = Categoria.objects.create(
            nome="Moradia", descricao="Despesas da casa", ativa=True
        )
        self.pagamento = Pagamento.objects.create(
            titulo="Conta de água",
            valor=Decimal("85.50"),
            data_vencimento=date(2026, 12, 20),
            pago=False,
            observacao="Conta mensal",
            categoria=self.categoria,
        )

    def test_relacionamento_categoria_pagamento(self):
        self.assertEqual(self.pagamento.categoria, self.categoria)
        self.assertEqual(str(self.categoria), "Moradia")

    def test_categoria_nao_pode_ser_excluida_com_pagamento_vinculado(self):
        from django.db.models import ProtectedError
        with self.assertRaises(ProtectedError):
            self.categoria.delete()

    def test_dashboard_publico(self):
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 200)

    def test_criacao_exige_login(self):
        response = self.client.get(reverse("categoria_create"))
        self.assertEqual(response.status_code, 302)

    def test_usuario_autenticado_pode_listar(self):
        self.client.login(username="teste", password="SenhaForte123")
        response = self.client.get(reverse("pagamento_list"))
        self.assertEqual(response.status_code, 200)
