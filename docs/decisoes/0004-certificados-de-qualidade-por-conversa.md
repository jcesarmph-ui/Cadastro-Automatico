# 0004 — Conferência e envio de certificados de qualidade por conversa

**Data:** 2026-12-16 · **Situação:** aceita

## Contexto
Cada nota fiscal de material gera certificados de qualidade que precisam ser conferidos contra a
norma pedida, convertidos em PDF e enviados ao cliente. As regras mudam conforme a norma, o cliente e
o item (quais propriedades mecânicas aparecem, camada mínima e dobramento nos zincados), e cada
cliente tem os seus contatos.

## Decisão
Fazer a automação como fluxo **assistido**, por conversa com o Claude Code, sem servidor e sem
programa com janela: o pedido é o nome do cliente e a automação executa tudo, inclusive o envio pelo
Outlook instalado no computador, parando para avisar quando houver reprovação ou dúvida.

- A **norma** é lida da especificação do certificado e comparada com as tabelas já transcritas e
  conferidas por uma pessoa; norma sem tabela interrompe o fluxo.
- A **parte mecânica** repete a do último certificado enviado do mesmo item.
- Nos **zincados**, a camada medida deve atingir o mínimo pedido e o dobramento deve constar.
- Os **contatos** de cada cliente novo são cadastrados uma vez, a partir de uma imagem, e reutilizados.

## Consequências
- Sem infraestrutura nova: o fluxo depende só do Excel e do Outlook do computador.
- Regras, contatos e caminhos ficam **fora do repositório** (instruções locais), por conterem dados
  da empresa; o repositório guarda apenas esta decisão e a descrição da automação.
- Normas europeias e de montadoras ainda dependem de transcrição de tabelas.
