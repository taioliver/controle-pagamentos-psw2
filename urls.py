from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("categorias/", views.categoria_list, name="categoria_list"),
    path("categorias/nova/", views.categoria_create, name="categoria_create"),
    path("categorias/<int:pk>/", views.categoria_detail, name="categoria_detail"),
    path("categorias/<int:pk>/editar/", views.categoria_update, name="categoria_update"),
    path("categorias/<int:pk>/excluir/", views.categoria_delete, name="categoria_delete"),
    path("pagamentos/", views.pagamento_list, name="pagamento_list"),
    path("pagamentos/novo/", views.pagamento_create, name="pagamento_create"),
    path("pagamentos/<int:pk>/", views.pagamento_detail, name="pagamento_detail"),
    path("pagamentos/<int:pk>/editar/", views.pagamento_update, name="pagamento_update"),
    path("pagamentos/<int:pk>/excluir/", views.pagamento_delete, name="pagamento_delete"),
]
