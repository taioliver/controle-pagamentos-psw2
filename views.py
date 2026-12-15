from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import ProtectedError, Sum
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CategoriaForm, PagamentoForm
from .models import Categoria, Pagamento


def dashboard(request):
    total_pagamentos = Pagamento.objects.count()
    pagos = Pagamento.objects.filter(pago=True).count()
    pendentes = Pagamento.objects.filter(pago=False).count()
    total_pendente = Pagamento.objects.filter(pago=False).aggregate(total=Sum("valor"))["total"] or 0
    proximos = Pagamento.objects.filter(pago=False).order_by("data_vencimento")[:5]
    return render(request, "pagamentos/dashboard.html", {
        "total_pagamentos": total_pagamentos,
        "pagos": pagos,
        "pendentes": pendentes,
        "total_pendente": total_pendente,
        "proximos": proximos,
    })


def categoria_list(request):
    categorias = Categoria.objects.all()
    return render(request, "pagamentos/categoria_list.html", {"categorias": categorias})


def categoria_detail(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    return render(request, "pagamentos/categoria_detail.html", {"categoria": categoria})


@login_required
def categoria_create(request):
    form = CategoriaForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        categoria = form.save()
        messages.success(request, "Categoria cadastrada com sucesso!")
        return redirect("categoria_detail", pk=categoria.pk)
    return render(request, "pagamentos/form.html", {
        "form": form, "titulo": "Nova categoria", "voltar": "categoria_list"
    })


@login_required
def categoria_update(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    form = CategoriaForm(request.POST or None, instance=categoria)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Categoria atualizada com sucesso!")
        return redirect("categoria_detail", pk=categoria.pk)
    return render(request, "pagamentos/form.html", {
        "form": form, "titulo": "Editar categoria", "voltar": "categoria_detail",
        "voltar_pk": categoria.pk
    })


@login_required
def categoria_delete(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    if request.method == "POST":
        nome = categoria.nome
        try:
            categoria.delete()
            messages.success(request, f'Categoria "{nome}" excluída com sucesso!')
            return redirect("categoria_list")
        except ProtectedError:
            messages.error(request, "Não é possível excluir esta categoria porque existem pagamentos vinculados a ela.")
            return redirect("categoria_detail", pk=categoria.pk)
    return render(request, "pagamentos/confirm_delete.html", {
        "objeto": categoria, "titulo": "Excluir categoria", "voltar": "categoria_detail",
        "voltar_pk": categoria.pk
    })


def pagamento_list(request):
    pagamentos = Pagamento.objects.select_related("categoria").all()
    status = request.GET.get("status", "")
    if status == "pago":
        pagamentos = pagamentos.filter(pago=True)
    elif status == "pendente":
        pagamentos = pagamentos.filter(pago=False)
    return render(request, "pagamentos/pagamento_list.html", {
        "pagamentos": pagamentos, "status": status
    })


def pagamento_detail(request, pk):
    pagamento = get_object_or_404(Pagamento.objects.select_related("categoria"), pk=pk)
    return render(request, "pagamentos/pagamento_detail.html", {"pagamento": pagamento})


@login_required
def pagamento_create(request):
    form = PagamentoForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        pagamento = form.save()
        messages.success(request, "Pagamento cadastrado com sucesso!")
        return redirect("pagamento_detail", pk=pagamento.pk)
    return render(request, "pagamentos/form.html", {
        "form": form, "titulo": "Novo pagamento", "voltar": "pagamento_list"
    })


@login_required
def pagamento_update(request, pk):
    pagamento = get_object_or_404(Pagamento, pk=pk)
    form = PagamentoForm(request.POST or None, instance=pagamento)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Pagamento atualizado com sucesso!")
        return redirect("pagamento_detail", pk=pagamento.pk)
    return render(request, "pagamentos/form.html", {
        "form": form, "titulo": "Editar pagamento", "voltar": "pagamento_detail",
        "voltar_pk": pagamento.pk
    })


@login_required
def pagamento_delete(request, pk):
    pagamento = get_object_or_404(Pagamento, pk=pk)
    if request.method == "POST":
        titulo = pagamento.titulo
        pagamento.delete()
        messages.success(request, f'Pagamento "{titulo}" excluído com sucesso!')
        return redirect("pagamento_list")
    return render(request, "pagamentos/confirm_delete.html", {
        "objeto": pagamento, "titulo": "Excluir pagamento", "voltar": "pagamento_detail",
        "voltar_pk": pagamento.pk
    })
