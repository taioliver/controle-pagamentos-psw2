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

## Como executar localmente

### 1. Clonar o repositório

```bash
git clone https://github.com/SEU-USUARIO/controle-pagamentos.git
cd controle-pagamentos
```

### 2. Criar e ativar o ambiente virtual

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Windows (Prompt de Comando):

```bat
python -m venv .venv
.venv\Scripts\activate
```

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instalar dependências

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Aplicar as migrações

```bash
python manage.py migrate
```

### 5. Criar o usuário administrador

```bash
python manage.py createsuperuser
```

Informe nome de usuário, e-mail (opcional) e senha quando solicitado.

### 6. Iniciar o servidor

```bash
python manage.py runserver
```

Acesse: http://127.0.0.1:8000/

## Acesso

- Página inicial: `/`
- Categorias: `/categorias/`
- Pagamentos: `/pagamentos/`
- Login: `/contas/login/`
- Administração Django: `/admin/`

As telas de consulta podem ser acessadas sem login. Para criar, editar ou excluir registros, entre com um usuário cadastrado.

## Estrutura do projeto

```text
controle_pagamentos/
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── pagamentos/
│   ├── migrations/
│   │   └── 0001_initial.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── static/
│   └── css/style.css
├── templates/
│   ├── registration/login.html
│   └── pagamentos/
├── manage.py
└── requirements.txt
```

## Testes automatizados

Execute:

```bash
python manage.py test
```

Os testes verificam o relacionamento entre os modelos, a proteção da categoria vinculada, o acesso à página inicial e a exigência de login para operações de cadastro.

## Modelo de dados

### Categoria

- `id`: chave primária automática.
- `nome`: texto de até 100 caracteres.
- `descricao`: texto.
- `ativa`: booleano.

### Pagamento

- `id`: chave primária automática.
- `titulo`: texto de até 150 caracteres.
- `valor`: decimal com 10 dígitos e 2 casas decimais.
- `data_vencimento`: data.
- `pago`: booleano.
- `observacao`: texto.
- `categoria`: chave estrangeira para `Categoria`.

## Observações para publicação

Antes de usar em produção, altere `SECRET_KEY`, defina `DEBUG = False`, configure `ALLOWED_HOSTS` e utilize variáveis de ambiente para dados sensíveis. O Bootstrap é carregado pelo CDN, portanto a interface precisa de conexão com a internet para carregar os estilos.

## Autoria

Projeto acadêmico individual — Práticas de Software Web II.
