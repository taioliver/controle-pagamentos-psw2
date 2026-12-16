# Sistema de Controle de Pagamentos

Aplicação web desenvolvida com **Django** e **Bootstrap 5** para cadastrar categorias e controlar pagamentos, conforme os requisitos da avaliação final de PSW II.

## Funcionalidades

- Cadastro, listagem, visualização detalhada, edição e exclusão de categorias.
- Cadastro, listagem, visualização detalhada, edição e exclusão de pagamentos.
- Relacionamento 1:N: uma categoria pode possuir vários pagamentos.
- Proteção de integridade: uma categoria vinculada a pagamentos não pode ser excluída (`on_delete=models.PROTECT`).
- Login e logout com `django.contrib.auth`.
- Criação, edição e exclusão restritas a usuários autenticados.
- Mensagens de feedback com `django.contrib.messages`.
- Painel inicial com resumo dos pagamentos e próximos vencimentos.
- Filtro de pagamentos pagos e pendentes.
- Interface responsiva com Bootstrap 5.
- Views implementadas exclusivamente com Function-Based Views (FBVs).

## Tecnologias

- Python 3.10 ou superior
- Django 5.2
- SQLite
- HTML5, CSS3 e Bootstrap 5
