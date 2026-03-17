from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Curso, Quarto, Encarregado, Estudante, Pagamento, Ocorrencia

# Personalizar o cabeçalho do Admin
admin.site.site_header = "Administração do Internato IICB"
admin.site.site_title = "Portal IICB"
admin.site.index_title = "Bem-vindo ao Sistema de Gestão"

# Registar as tabelas para aparecerem no painel
admin.site.register(Curso)
admin.site.register(Quarto)
admin.site.register(Encarregado)
admin.site.register(Estudante)
admin.site.register(Pagamento)
admin.site.register(Ocorrencia)