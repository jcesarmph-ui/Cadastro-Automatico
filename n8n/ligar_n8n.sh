#!/bin/sh
# Liga o n8n local com acesso so a pasta do projeto e com o bloco "Execute Command" liberado.
export N8N_RESTRICT_FILE_ACCESS_TO="C:/Users/usuario/Projetos/FICHA DE CADASTRO AUTOMATICA"
export NODES_EXCLUDE="[]"
/c/Users/usuario/ferramentas/node/node.exe /c/Users/usuario/ferramentas/node/node_modules/n8n/bin/n8n start
