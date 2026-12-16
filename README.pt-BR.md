<p align="center">
  <b>🌐 Choose your language · Escolha o idioma</b><br/><br/>
  <a href="README.md">
    <img src="https://img.shields.io/badge/English-click_to_read_→-1F6FEB?style=for-the-badge" alt="Read in English"/>
  </a>
  <img src="https://img.shields.io/badge/✓_Português-atual-2EA043?style=for-the-badge" alt="Português (atual)"/>
</p>

---

<div align="center">

<img width="100%" src="docs/img/cf_pt_hero.svg" alt="Ficha de Cadastro Automática"/>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=19&pause=1200&color=58A6FF&center=true&vCenter=true&width=820&lines=L%C3%AA+o+PDF+do+plano+de+corte%3BConfere+cada+c%C3%B3digo+na+lista+de+numera%C3%A7%C3%A3o%3BCadastra+o+item+novo+com+o+pr%C3%B3ximo+n%C3%BAmero%3BGera+a+ficha+t%C3%A9cnica+com+aprova%C3%A7%C3%A3o+digital" alt=""/>
</p>


![n8n](https://img.shields.io/badge/n8n-EA4B71?style=for-the-badge&logo=n8n&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black) ![PowerShell](https://img.shields.io/badge/PowerShell-5391FE?style=for-the-badge&logo=powershell&logoColor=white) ![Excel](https://img.shields.io/badge/Excel-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white) ![Claude Code](https://img.shields.io/badge/Claude_Code-D97757?style=for-the-badge&logo=anthropic&logoColor=white) ![Status](https://img.shields.io/badge/status-em_desenvolvimento-ffd54f?style=for-the-badge)

**Automação que lê planos de corte em PDF, confere se cada item já está cadastrado
e cadastra sozinha os itens novos na lista de numeração, avisando quem precisa conferir.**

**Um conjunto de automações do processo de cadastro de itens:** cada módulo resolve um passo
(ler o plano, conferir, lançar na planilha, cadastrar, preencher a ficha técnica) e entra no
catálogo abaixo quando funciona.

**Leitor de planos em operação de teste:** o plano salvo numa pasta da rede é conferido
sozinho em segundos e separado em *já cadastrado* ou *precisa cadastrar*.

</div>

---

## 🧭 Navegação
[Visão Geral](#-visão-geral) · [Catálogo de automações](#-catálogo-de-automações) · [Ficha técnica](#-ficha-de-cadastro-técnico-assistida) · [Certificados](#-conferência-e-envio-de-certificados-de-qualidade-assistida) · [Leitor de planos](#-leitor-de-planos-pela-pasta-da-rede) · [Planilha de planos](#-planilha-de-acompanhamento-de-planos) · [Cadastro completo](#️-como-funciona-cadastro-completo) · [Regras de leitura](#-regras-de-leitura-do-plano) · [Arquitetura](#️-arquitetura) · [Roteiro](#️-roteiro) · [Histórico](#-histórico)

<img width="100%" src="docs/img/cf_pt_sec_1.svg" alt=""/>

## 🔎 Visão Geral

| ❌ Problema | 💡 Solução | ✅ Resultado |
|---|---|---|
| Cada plano de corte recebido exige conferir à mão se o item existe na lista de numeração | O fluxo lê o texto do PDF e procura cada código na lista | Conferência em segundos, sem digitação |
| Item novo é cadastrado copiando medidas e tolerâncias do plano, linha por linha | Espessura, largura, comprimento e tolerâncias são extraídos da descrição do plano | Cadastro sem erro de digitação, com o próximo número sequencial |
| Quem precisa conferir o cadastro depende de alguém avisar | Aviso automático com a tabela do que entrou | Registro do que foi cadastrado e quando |

<p align="center">
  <img src="docs/img/mm_README_pt-BR_1.svg" alt="Diagrama 1"/>
</p>

---

<img width="100%" src="docs/img/cf_pt_sec_2.svg" alt=""/>

## 📊 Em números

<table>
<tr><td width="25%"><img src="docs/img/cf_pt_card_1.svg" alt="~7 min por item, antes"/></td><td width="25%"><img src="docs/img/cf_pt_card_2.svg" alt="0 s cadastro agora"/></td><td width="25%"><img src="docs/img/cf_pt_card_3.svg" alt="~20 s pasta ao resultado"/></td><td width="25%"><img src="docs/img/cf_pt_card_4.svg" alt="26 planos reais conferidos"/></td></tr>
<tr><td width="25%"><img src="docs/img/cf_pt_card_5.svg" alt="22 linhas iguais à mão"/></td><td width="25%"><img src="docs/img/cf_pt_card_6.svg" alt="178 planos de 2 meses"/></td><td width="25%"><img src="docs/img/cf_pt_card_7.svg" alt="28 linhas, dia simulado"/></td><td width="25%"><img src="docs/img/cf_pt_card_8.svg" alt="5 automações"/></td></tr>
</table>

<details>
<summary><b>📋 Ver todos os números com explicação</b></summary>

| Indicador | Valor |
|---|---|
| **~7 min** por item novo cadastrado à mão, antes | Hoje: instantâneo |
| **~20 s** entre salvar o plano e ver o resultado | Sem nenhum clique |
| **26** planos reais conferidos num dia | 22 linhas idênticas às digitadas à mão |
| **178** planos de dois meses lidos | Todos com bobina, lote, peso e itens |
| **28** linhas lançadas num dia simulado | 12 cópias repetidas reconhecidas |
| **5** automações no catálogo | Em uso, em teste e assistidas |

</details>

---

<img width="100%" src="docs/img/cf_pt_sec_3.svg" alt=""/>

## ⏱️ Impacto: antes × depois

| Tarefa | ⏳ Antes | ⚡ Depois | 📉 Ganho |
|---|---|---|---|
| Cadastro de itens novos na lista de numeração | ~7 min | **Instantâneo** | ≈ **100%** do trabalho manual eliminado |

> [!NOTE]
> Tempos em **médias estimadas** por tarefa.

---

<img width="100%" src="docs/img/cf_pt_sec_4.svg" alt=""/>

## 🧩 Catálogo de automações

O repositório não é um programa único: é a **coleção das automações do processo**, construídas
uma a uma. Algumas rodam sozinhas, outras são **assistidas** (o Claude Code executa o trabalho
e pergunta só o que depende de decisão humana). Cada módulo ganha lugar no catálogo com o
estado real em que está.

<p align="center">
  <img src="docs/img/mm_README_pt-BR_2.svg" alt="Diagrama 2"/>
</p>

| Automação | O que faz | Aciona | Estado |
|---|---|---|---|
| [Leitor de planos](#-leitor-de-planos-pela-pasta-da-rede) | Confere cada código do plano de corte na lista de numeração e separa o PDF em *já cadastrado* ou *precisa cadastrar* | Plano salvo na pasta da rede | 🟡 em teste |
| [Planilha de acompanhamento](#-planilha-de-acompanhamento-de-planos) | Lança uma linha por plano na aba do mês, com a regra do tipo do corte | Busca a cada minuto | 🟢 ligada na planilha em uso |
| [Cadastro na lista de numeração](#️-como-funciona-cadastro-completo) | Cadastra o item novo com o próximo número sequencial | Fluxo do n8n | 🟡 testado em cópia |
| [Ficha de cadastro técnico](#-ficha-de-cadastro-técnico-assistida) | Preenche e gera em PDF a ficha técnica do produto, nova ou de revisão | Pedido em linguagem natural | 🤝 assistida |
| [Conferência das fichas aprovadas](#-aprovação-digital-sem-papel) | Informa quais fichas voltaram aprovadas, com a data, e quais faltam | Pedido em linguagem natural | 🤝 assistida |
| [Certificados de qualidade](#-conferência-e-envio-de-certificados-de-qualidade-assistida) | Confere a química, a camada e o dobramento, gera o PDF e envia ao cliente | Pedido em linguagem natural | 🤝 assistida |

> 🟢 em uso · 🟡 em teste · 🤝 assistida: o trabalho repetitivo é automático e as decisões
> continuam com uma pessoa, até a automação poder fazer tudo sozinha.

**Como uma automação entra no catálogo:** é testada com dados fictícios ou em cópia, a decisão
de arquitetura é registrada em [`docs/decisoes/`](docs/decisoes/) e o estado real (em uso,
em teste ou assistida) aparece na tabela, sem esconder o que ainda depende de pessoa.

<img width="100%" src="docs/img/cf_pt_sec_5.svg" alt=""/>

## ✅ Conferência e envio de certificados de qualidade (assistida)

A automação confere o certificado de qualidade do material, prepara o PDF e envia ao cliente, em uma
conversa com o Claude Code. O pedido é apenas o nome do cliente; o resto é feito pela automação, que
**para e avisa** quando algo exige decisão de uma pessoa.

| Etapa | O que a automação faz |
|---|---|
| 1. Leitura | Lê a especificação e a composição química do certificado de cada item |
| 2. Química | Compara com os limites da norma pedida (SAE J403 e NBR 5915-2, 5906, 7008-2 e 7008-3) |
| 3. Zincados | Confere se a camada medida atinge o mínimo do tipo pedido (Z100, Z275…) e se o dobramento consta |
| 4. Mecânica | Mantém as propriedades mecânicas que o último certificado do mesmo item mostrava e remove as demais |
| 5. PDF | Gera um PDF de uma página por certificado, com o nome padronizado por nota fiscal, ordem de fabricação e item |
| 6. Arquivo | Guarda o PDF e a planilha na pasta do cliente |
| 7. E-mail | Envia um e-mail por nota fiscal, com todos os PDFs daquela nota e os contatos do cliente |

Certificado reprovado, norma sem tabela, camada abaixo do mínimo, dobramento ausente ou cliente sem
contatos **não seguem para envio**: a automação informa o motivo. Os contatos de cada cliente novo são
cadastrados uma vez e reaproveitados nos envios seguintes.

---

## 📂 Leitor de planos pela pasta da rede

Primeira etapa em uso de teste: **só confere**, sem gravar nada na lista de numeração.
O plano que chega por e-mail é salvo numa pasta da rede, e o fluxo dispara sozinho, sem
ninguém clicar em nada.

<p align="center">
  <img src="docs/img/mm_README_pt-BR_3.svg" alt="Diagrama 3"/>
</p>

| Pasta | O que aparece nela |
|---|---|
| `1 - Novos` | Onde o plano é salvo. Fica vazia: cada PDF sai daqui em segundos |
| `2 - Já cadastrado` | Planos em que **todos** os códigos já existem na lista |
| `3 - Precisa cadastrar` | Planos com **pelo menos um** código novo (ou sem código legível), com o relatório ao lado |

<details>
<summary><b>Exemplo de relatório gerado (plano fictício de teste)</b></summary>

```
Plano: TESTE 2 - sem clicar (MOBL9998).pdf
Conferido em: 03/12/2026, 11:03:30
Resultado: PRECISA CADASTRAR

Precisam cadastrar: MOBL9998
Já cadastrados: MOBL0157 (30-725)
```

</details>

- **Tempo de resposta:** cerca de 20 segundos entre salvar o PDF e ele aparecer na pasta do resultado.
- **Vários códigos no mesmo plano:** cada um é conferido; os já cadastrados aparecem com o número da lista.
- **Lista de numeração intocada:** a planilha original é aberta só para leitura.
- **Sempre ligado:** o fluxo fica publicado no n8n e vigia a pasta continuamente; plano salvo com o PC desligado é conferido quando ele volta.

<img width="100%" src="docs/img/cf_pt_sec_6.svg" alt=""/>

## 📊 Planilha de acompanhamento de planos

Os planos que o PCP salva na pasta do dia viram, sozinhos, uma linha na planilha mensal de
acompanhamento: data do plano, bobina, lote, prazo de entrega, tipo do corte, peso e itens.
A pasta pode ter **qualquer nome e qualquer subpasta**; os dados saem de dentro do PDF.

<p align="center">
  <img src="docs/img/mm_README_pt-BR_4.svg" alt="Diagrama 4"/>
</p>

| Coluna | De onde vem |
|---|---|
| Recebimento do plano | Data impressa no plano |
| Bobina / Lote | Cabeçalho do plano (bobina e OV) |
| Prazo de entrega | Entrega mais cedo entre os itens |
| Tipo do corte | Regra abaixo (em **amarelo, com comentário**, quando não há certeza) |
| Dias úteis para entrega | Fórmula da própria planilha |
| Peso do plano | Peso da bobina no cabeçalho |
| Itens | Códigos do plano, na ordem em que aparecem |

<details>
<summary><b>Regra do tipo do corte</b></summary>

| Situação | Tipo |
|---|---|
| Rolo | CL1 |
| Blank ou chapa até 550 mm de largura | CL+CT3 |
| Blank ou chapa acima de 550 mm | CL+CT1 |
| Bobina já na largura do item | direto para o CT (sem CL) |
| Trapézio | CL+CT1+GL2 |
| Trapézio com a bobina já na largura | CT1+GL2 🟡 |
| Itens do mesmo plano em máquinas diferentes (CT1 e CT3) | as duas 🟡 |
| Largura do item fora do plano e da lista de numeração | vazio 🟡 |

</details>

- **Conferido com planos reais:** num dia com 26 planos, 22 linhas saíram idênticas às digitadas
  à mão; nas outras 4, a regra do tipo do corte apontou divergência (3 delas marcadas em amarelo).
- **Sem linha repetida:** plano que já está na planilha (mesma data, bobina, lote e item) é reconhecido e não é lançado de novo.
- **Mês novo:** a aba é criada sozinha, copiando o formato e o quadro de resumo do mês anterior.
- **Planilha aberta por alguém:** nada é gravado; o plano entra no minuto seguinte, quando ela estiver livre.
- **Anexos baixados em .zip** (o "baixar tudo" do e-mail): o arquivo é aberto numa pasta à parte, sem mexer na pasta do PCP; o mesmo plano solto e dentro do .zip conta uma vez só.
- **Dois modelos de plano** lidos (com e sem "mm" na largura, datas com e sem zero, bobina com código de rolo, peso com vírgula); prazo ausente ou anterior à data do plano fica 🟡 para conferir.
- **Total do quadro de resumo** das abas novas conta todos os planos do mês.
- **Simulação de um dia real:** 15 arquivos de um dia (12 PDFs e 3 .zip) viraram 28 linhas, com 12 cópias repetidas reconhecidas. Em 178 planos de dois meses, todos tiveram bobina, lote, peso e itens lidos.

<img width="100%" src="docs/img/cf_pt_sec_7.svg" alt=""/>

## ⚙️ Como funciona (cadastro completo)

<p align="center">
  <img src="docs/img/mm_README_pt-BR_5.svg" alt="Diagrama 5"/>
</p>

1. **Leitura:** a lista de numeração e os planos de corte da pasta de entrada são abertos pelo fluxo.
2. **Conferência:** os códigos de item do plano são procurados na lista. O resultado é *já cadastrado* (com o número) ou *precisa cadastrar*.
3. **Montagem:** cada item novo tem a linha do plano separada em descrição, material, espessura, largura e comprimento, cada um com a sua tolerância.
4. **Cadastro:** a última linha da planilha é copiada (fórmulas e formatação) e os campos de entrada são preenchidos com o próximo número sequencial. Código repetido nunca é cadastrado duas vezes.
5. **Aviso:** um e-mail lista o que entrou e o que precisa de conferência humana.

<img width="100%" src="docs/img/cf_pt_sec_8.svg" alt=""/>

## 📋 Ficha de cadastro técnico (assistida)

A ficha de cadastro técnico de cada produto novo era preenchida à mão, campo por campo, a partir
da lista de numeração. Agora um pedido simples (o item e quem elabora) gera o **PDF pronto**,
com tudo o que vem da planilha preenchido, **em vermelho**, para quem confere ver de relance
o que foi preenchido automaticamente.

<p align="center">
  <img src="docs/img/mm_README_pt-BR_6.svg" alt="Diagrama 6"/>
</p>

| Campo da ficha | De onde vem |
|---|---|
| Identificação (item, cliente, nº do produto, data) | Lista de numeração e data do dia |
| Especificação | Montada por regra: tipo + acabamento + norma + medidas (cristais minimizados só nos zincados que admitem) |
| Norma aplicada e NCM | Regra por material (zincado ou não) e tabela fiscal interna |
| Dimensões nominais, mínimas e máximas | Lista de numeração (mín./máx. são as **tolerâncias**) |
| Acabamento e camada de revestimento | Deduzidos do material (ex.: camada Z100) |
| Embalagem | Palete de madeira e proteção em plástico; peso máximo por palete lido da lista |
| Peso do palete | Lido do desenho do palete, quando existe; senão, informado |
| Aparência, segurança, certificado, processos, dureza | **Perguntados** a cada ficha, em botões de sim/não ou texto |

<details>
<summary><b>Ficha de revisão: só o que mudou</b></summary>

Quando o produto já existe e **só um dado mudou**, a ficha de revisão leva apenas:

- a identificação do item, com **Revisão** marcada;
- a parte revisada (por exemplo, a nova descrição, lida da **anotação** que o cadastro deixa
  na célula do item na lista de numeração);
- a seção *somente para produtos revisados* (existência de estoque).

Todo o restante fica em branco.

</details>

### ✅ Aprovação digital, sem papel

O PDF sai com um **quadrado de aprovação**: ao clicar, aparecem o ✔, o nome do responsável e a
data, e o campo **trava** (não dá para desmarcar). O PDF volta por e-mail e a conferência
informa, pela comparação com o arquivo enviado, **quais fichas voltaram aprovadas, em que
data, e quais ainda faltam**. O programa nunca marca a aprovação no lugar de quem aprova.

- **Nome do arquivo:** `Cliente_N.No.pdf`; quando o número do cliente é diferente do N.No, ele também entra no nome.
- **Lote de itens de uma vez:** vários itens saem em sequência, cada um com a sua ficha.
- **Planilha intocada:** a lista de numeração é lida só em cópia temporária; nada é gravado nela.
- **Rapidez:** a geração leva poucos segundos por ficha (um atraso de cerca de 1 minuto, causado pela liberação do Excel ao encerrar, foi eliminado).
- **Aviso de arquivo aberto:** se o PDF antigo estiver aberto em outro programa, a ficha avisa que não foi salva e segue para os demais itens.
- **Acesso rápido:** atalho na área de trabalho abre o Claude Code já na pasta do projeto; basta dizer o item.

<img width="100%" src="docs/img/cf_pt_sec_9.svg" alt=""/>

## 📐 Regras de leitura do plano

<details>
<summary><b>Exemplo de linha e o que sai dela</b></summary>

Linha do plano (dados fictícios):

```
MOBL9999 345 BLANK NORMA-ST-S-CR420LA (ESP.1,20±0,06X345,0±0,3X565,0+1-0) 3 99%
```

| Campo | Valor extraído |
|---|---|
| Código | `MOBL9999` |
| Descrição | `BLANK NORMA-ST-S-CR420LA` (a do plano, sem as dimensões) |
| Material | `CR420LA` (última parte da descrição) |
| Espessura | 1,20 mm, tolerância +0,06 / −0,06 |
| Largura | 345,0 mm, tolerância +0,3 / −0,3 |
| Comprimento | 565,0 mm, tolerância +1 / −0 |
| Tipo | **Chapa** (tem comprimento); sem comprimento vira **Bobina** |

</details>

- Tolerância simétrica (`±0,3`) e assimétrica (`+1-0`) são reconhecidas.
- Item com dois comprimentos (trapézio) ou sem tolerância **não é cadastrado**: vai para conferência humana.

<img width="100%" src="docs/img/cf_pt_sec_10.svg" alt=""/>

## 🏗️ Arquitetura

<p align="center">
  <img src="docs/img/mm_README_pt-BR_7.svg" alt="Diagrama 7"/>
</p>

| Tecnologia | Aplicação no projeto |
|---|---|
| **n8n** (instalado num PC da rede) | Orquestração do fluxo: leitura de arquivos, extração de PDF e planilha, aviso por e-mail |
| **Local File Trigger** do n8n | Disparo automático quando um plano novo chega à pasta da rede (com *polling*, que funciona em pasta compartilhada) |
| **JavaScript** (blocos Code) | Conferência dos códigos e separação de medidas e tolerâncias com expressões regulares |
| **PowerShell** | Movimentação do PDF para a pasta do resultado; gravação na planilha pelo Excel, preservando fórmulas e formatação |
| **JSON** | Troca de dados entre o n8n e o script de gravação; cópia versionada do fluxo |
| **Python** | Geração da ficha técnica: leitura da lista, regras de dedução e preenchimento |
| **Excel (automação COM)** | Preenchimento do modelo da ficha e exportação para PDF, sem abrir janela |
| **PyMuPDF** | Campos de aprovação no PDF (quadrado travável, data) e leitura do peso no desenho do palete |
| **xlrd** | Leitura da lista de numeração (incluindo as anotações das células) |
| **Microsoft Edge** (sem janela) | Geração de planos de corte fictícios em PDF para os testes |

Decisões registradas em [`docs/decisoes/`](docs/decisoes/).

<img width="100%" src="docs/img/cf_pt_sec_11.svg" alt=""/>

## 🛠️ Como foi desenvolvido
- Desenvolvido com **Claude Code**, bloco a bloco, com cada etapa do fluxo testada antes da próxima.
- Testes com item fictício injetado no texto do plano (*pin data* do n8n), sem depender de um plano real novo.
- Gravação testada sempre em cópia da planilha, nunca na lista em uso.
- Leitor de planos testado com **plano fictício em PDF** (um código existente e um inventado),
  gerado automaticamente, e com o fluxo publicado recebendo o arquivo sem nenhum clique.

<img width="100%" src="docs/img/cf_pt_sec_12.svg" alt=""/>

## 🗺️ Roteiro
- [x] Ler planos de corte em PDF e a lista de numeração
- [x] Conferir se cada código já está cadastrado
- [x] Separar descrição, material, medidas e tolerâncias
- [x] Cadastrar itens novos com o próximo número sequencial
- [x] Conferência automática ao salvar o plano numa pasta da rede, sem clique
- [x] Resultado separado em pastas, com relatório do que falta cadastrar
- [x] Fluxo publicado, vigiando a pasta continuamente
- [x] Planilha de acompanhamento preenchida a partir da pasta de planos, com tipo do corte e alerta amarelo
- [x] Planilha de acompanhamento ligada na planilha em uso
- [ ] Aviso ativo para quem recebe o plano (hoje o resultado é visto na pasta)
- [ ] Aviso por e-mail com conta própria das automações
- [ ] Itens com dois comprimentos (trapézio) e segunda operação
- [ ] Número da bobina-mãe preenchido automaticamente
- [ ] Execução em servidor Linux, com gravação sem depender do Excel
- [ ] Receber o plano direto do e-mail
- [x] Ficha de cadastro técnico em PDF, com campos em vermelho, modo revisão e aprovação digital (assistida)
- [x] Conferência das fichas aprovadas que voltam por e-mail
- [ ] Ficha técnica sem perguntas: processos, certificado e dureza vindos de cadastros
- [ ] Ficha enviada ao responsável pela aprovação direto, sem passo manual
- [x] Certificados de qualidade: conferência da química, camada e dobramento, PDF e envio por nota fiscal (assistida)
- [ ] Tabelas de normas europeias e de montadoras para a conferência dos certificados

<img width="100%" src="docs/img/cf_pt_sec_13.svg" alt=""/>

## 📁 Estrutura do repositório
```
├── n8n/
│   ├── leitor_planos.json              # leitor de planos: pasta da rede → conferência → pastas de resultado
│   ├── conferir_codigos_pasta.js      # bloco Code do leitor: confere e decide a pasta
│   ├── montar_fluxo_leitor.js         # monta o .json do leitor a partir do código acima
│   ├── criar_pdf_teste.js             # gera um plano de corte fictício para teste
│   ├── conferir_plano.json            # fluxo completo do n8n (com cadastro)
│   ├── montar_cadastro.js             # bloco Code: separa medidas e tolerâncias
│   ├── cadastrar_itens.ps1             # grava os itens novos na planilha pelo Excel
│   ├── planilha_planos/               # planilha de acompanhamento de planos
│   │   ├── ler_plano.js               # lê o plano e aplica a regra do tipo do corte
│   │   ├── procurar_planos_novos.ps1  # acha PDFs novos em qualquer subpasta
│   │   ├── gravar_na_planilha.ps1     # lança as linhas pelo Excel (aba do mês, amarelo, registro)
│   │   └── montar_fluxo_planilha.js   # monta o .json do fluxo
│   ├── testes/                        # leitura do PDF igual à do n8n e conferência com a planilha
│   ├── ligar_n8n.sh
│   └── ligar_n8n_escondido.vbs        # liga o n8n sem janela na inicialização do Windows
├── ficha/                             # ficha de cadastro técnico (assistida)
│   ├── gerar_ficha.py                 # lê a lista, aplica as regras e gera o PDF (nova ou revisão)
│   └── conferir_assinadas.py          # informa quais fichas voltaram aprovadas
└── docs/decisoes/                     # decisões de arquitetura (ADR)
```

<img width="100%" src="docs/img/cf_pt_sec_14.svg" alt=""/>

## 📜 Histórico

| Data | Etapa |
|---|---|
| 2026-12-01 | Fluxo de conferência e cadastro montado e testado em cópia da lista de numeração |
| 2026-12-03 | Leitor de planos pela pasta da rede: disparo automático, resultado em pastas com relatório, fluxo publicado e testado com plano fictício |
| 2026-12-03 | Planilha de acompanhamento de planos: busca periódica na pasta do PCP, regra do tipo do corte com alerta amarelo, aba do mês criada sozinha; testada em cópia com 26 planos reais |
| 2026-12-03 | Planilha de planos ligada: .zip do e-mail, modelo novo de plano, Total do resumo corrigido; simulação de um dia inteiro com 28 planos |
| 2026-12-10 | Ficha de cadastro técnico assistida: PDF com aprovação digital, campos preenchidos em vermelho, modo revisão, embalagem e dureza; geração em poucos segundos |

<img width="100%" src="docs/img/cf_pt_sec_15.svg" alt=""/>

## 🎯 Competências
Automação de processos com **n8n** e **Python** · preenchimento de formulários em PDF e Excel · automação assistida por IA (Claude Code) · extração de dados de PDF · expressões regulares · integração entre ferramentas (n8n ↔ PowerShell ↔ Excel) · desenho de fluxos com conferência humana.

---

<div align="center">

**Do plano de corte à lista de numeração, sem digitação: o que dependia de alguém conferir e copiar passa a acontecer sozinho, com registro.**

</div>

<p align="center">
  <img width="100%" src="docs/img/cf_rodape.svg" alt=""/>
</p>
