#!/bin/sh
# Liga o n8n local com o bloco "Execute Command" e o gatilho de pasta liberados.
# Pastas que o n8n pode ler/gravar (separadas por ;):
#  - a pasta do projeto;
#  - a pasta de teste do PCP (onde chegam os planos);
#  - a pasta da planilha da Fornecedor (o fluxo só LÊ a planilha);
#  - a pasta ATUALIZAÇÃO do PCP (planos que viram linha na planilha "Planos Fornecedor").
export N8N_RESTRICT_FILE_ACCESS_TO="C:/Users/usuario/Projetos/FICHA DE CADASTRO AUTOMATICA;//servidor/Empresa/PCP/teste leitor de planos;//servidor/Empresa/ENGENHARIA/Códigos - Clientes e Empresa/030 - FORNECEDOR;//servidor/Empresa/PCP/planos/ATUALIZAÇÃO"
export NODES_EXCLUDE="[]"
# O n8n abre um "ajudante" (task runner) chamando "node" pelo nome: a pasta do Node precisa estar no PATH
export PATH="/c/Users/usuario/ferramentas/node:$PATH"
/c/Users/usuario/ferramentas/node/node.exe /c/Users/usuario/ferramentas/node/node_modules/n8n/bin/n8n start
