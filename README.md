<p align="center">
  <b>🌐 Choose your language · Escolha o idioma</b><br/><br/>
  <img src="https://img.shields.io/badge/✓_English-current-1F6FEB?style=for-the-badge" alt="English (current)"/>
  <a href="README.pt-BR.md">
    <img src="https://img.shields.io/badge/Português-clique_para_ler_→-2EA043?style=for-the-badge" alt="Ler em português"/>
  </a>
</p>

---

<div align="center">

<img width="100%" src="docs/img/cf_en_hero.svg" alt="Automatic Registration Sheet"/>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=19&pause=1200&color=58A6FF&center=true&vCenter=true&width=820&lines=Reads+the+cutting+plan+PDF%3BChecks+every+code+in+the+numbering+list%3BRegisters+new+items+with+the+next+number%3BGenerates+the+technical+sheet+with+digital+approval" alt=""/>
</p>


![n8n](https://img.shields.io/badge/n8n-EA4B71?style=for-the-badge&logo=n8n&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black) ![PowerShell](https://img.shields.io/badge/PowerShell-5391FE?style=for-the-badge&logo=powershell&logoColor=white) ![Excel](https://img.shields.io/badge/Excel-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white) ![Claude Code](https://img.shields.io/badge/Claude_Code-D97757?style=for-the-badge&logo=anthropic&logoColor=white) ![Status](https://img.shields.io/badge/status-in_development-ffd54f?style=for-the-badge)

**Automation that reads cutting plans in PDF, checks whether each item is already registered
and registers new items on its own in the numbering list, notifying whoever needs to review.**

**A set of automations for the item registration process:** each module solves one step
(read the plan, check, post to the spreadsheet, register, fill in the technical sheet) and enters
the catalog below once it works.

**Plan reader in test operation:** a plan saved in a network folder is checked
automatically within seconds and sorted into *already registered* or *needs registration*.

</div>

---

## 🧭 Navigation
[Overview](#-overview) · [Automation catalog](#-automation-catalog) · [Technical sheet](#-technical-registration-sheet-assisted) · [Certificates](#-quality-certificate-check-and-delivery-assisted) · [Plan reader](#-plan-reader-via-network-folder) · [Plan tracking spreadsheet](#-plan-tracking-spreadsheet) · [Full registration](#️-how-it-works-full-registration) · [Reading rules](#-plan-reading-rules) · [Architecture](#️-architecture) · [Roadmap](#️-roadmap) · [History](#-history)

<img width="100%" src="docs/img/cf_en_sec_1.svg" alt=""/>

## 🔎 Overview

| ❌ Problem | 💡 Solution | ✅ Result |
|---|---|---|
| Every cutting plan received requires manually checking whether the item exists in the numbering list | The flow reads the PDF text and looks up each code in the list | Check in seconds, no typing |
| A new item is registered by copying dimensions and tolerances from the plan, line by line | Thickness, width, length and tolerances are extracted from the plan description | Registration without typing errors, with the next sequential number |
| Whoever must review the registration depends on someone telling them | Automatic notice with the table of what was added | Record of what was registered and when |

<p align="center">
  <img src="docs/img/mm_README_1.svg" alt="Diagram 1"/>
</p>

---

<img width="100%" src="docs/img/cf_en_sec_2.svg" alt=""/>

## 📊 In numbers

<table>
<tr><td width="25%"><img src="docs/img/cf_en_card_1.svg" alt="~7 min per item, before"/></td><td width="25%"><img src="docs/img/cf_en_card_2.svg" alt="0 s registration now"/></td><td width="25%"><img src="docs/img/cf_en_card_3.svg" alt="~20 s folder to result"/></td><td width="25%"><img src="docs/img/cf_en_card_4.svg" alt="26 real plans checked"/></td></tr>
<tr><td width="25%"><img src="docs/img/cf_en_card_5.svg" alt="22 rows identical by hand"/></td><td width="25%"><img src="docs/img/cf_en_card_6.svg" alt="178 plans from 2 months"/></td><td width="25%"><img src="docs/img/cf_en_card_7.svg" alt="28 rows, simulated day"/></td><td width="25%"><img src="docs/img/cf_en_card_8.svg" alt="5 automations"/></td></tr>
</table>

<details>
<summary><b>📋 See all numbers with explanations</b></summary>

| Indicator | Value |
|---|---|
| **~7 min** per new item registered by hand, before | Today: instant |
| **~20 s** between saving the plan and seeing the result | Without a single click |
| **26** real plans checked in one day | 22 rows identical to the hand-typed ones |
| **178** plans from two months read | All with coil, batch, weight and items read |
| **28** rows posted in a simulated day | 12 repeated copies recognized |
| **5** automations in the catalog | In use, in test and assisted |

</details>

---

<img width="100%" src="docs/img/cf_en_sec_3.svg" alt=""/>

## ⏱️ Impact: before × after

| Task | ⏳ Before | ⚡ After | 📉 Gain |
|---|---|---|---|
| Registering new items in the numbering list | ~7 min | **Instant** | ≈ **100%** of the manual work eliminated |

> [!NOTE]
> Times are **estimated averages** per task.

---

<img width="100%" src="docs/img/cf_en_sec_4.svg" alt=""/>

## 🧩 Automation catalog

The repository is not a single program: it is the **collection of the process automations**, built
one by one. Some run on their own, others are **assisted** (Claude Code does the work
and asks only what depends on a human decision). Each module earns its place in the catalog with
the real state it is in.

<p align="center">
  <img src="docs/img/mm_README_2.svg" alt="Diagram 2"/>
</p>

| Automation | What it does | Triggered by | State |
|---|---|---|---|
| [Plan reader](#-plan-reader-via-network-folder) | Checks each code of the cutting plan in the numbering list and sorts the PDF into *already registered* or *needs registration* | Plan saved in the network folder | 🟡 in test |
| [Tracking spreadsheet](#-plan-tracking-spreadsheet) | Posts one row per plan in the month tab, with the cut-type rule | Search every minute | 🟢 connected to the spreadsheet in use |
| [Registration in the numbering list](#️-how-it-works-full-registration) | Registers the new item with the next sequential number | n8n flow | 🟡 tested on a copy |
| [Technical registration sheet](#-technical-registration-sheet-assisted) | Fills in and generates as PDF the product technical sheet, new or revision | Request in natural language | 🤝 assisted |
| [Check of approved sheets](#-digital-approval-no-paper) | Reports which sheets came back approved, with the date, and which are missing | Request in natural language | 🤝 assisted |
| [Quality certificates](#-quality-certificate-check-and-delivery-assisted) | Checks chemistry, coating and bend test, generates the PDF and sends it to the customer | Request in natural language | 🤝 assisted |

> 🟢 in use · 🟡 in test · 🤝 assisted: the repetitive work is automatic and the decisions
> remain with a person, until the automation can do everything on its own.

**How an automation enters the catalog:** it is tested with fictional data or on a copy, the architecture
decision is recorded in [`docs/decisoes/`](docs/decisoes/) and the real state (in use,
in test or assisted) appears in the table, without hiding what still depends on a person.

<img width="100%" src="docs/img/cf_en_sec_5.svg" alt=""/>

## ✅ Quality certificate check and delivery (assisted)

The automation checks the material quality certificate, prepares the PDF and sends it to the customer,
in a conversation with Claude Code. The request is just the customer's name; the automation does the
rest and **stops and reports** whenever something needs a person's decision.

| Step | What the automation does |
|---|---|
| 1. Reading | Reads the specification and the chemical composition of each item's certificate |
| 2. Chemistry | Compares it with the limits of the requested standard (SAE J403 and NBR 5915-2, 5906, 7008-2 and 7008-3) |
| 3. Galvanized | Checks that the measured coating reaches the minimum of the requested type (Z100, Z275…) and that the bend test is present |
| 4. Mechanical | Keeps the mechanical properties shown by the last certificate of the same item and removes the others |
| 5. PDF | Generates a one-page PDF per certificate, named by invoice, production order and item |
| 6. Filing | Stores the PDF and the spreadsheet in the customer's folder |
| 7. E-mail | Sends one e-mail per invoice, with all PDFs of that invoice, to the customer's contacts |

A failed certificate, a standard without a table, coating below the minimum, a missing bend test or a
customer without contacts **do not go out**: the automation reports the reason. Each new customer's
contacts are registered once and reused in later deliveries.

---

## 📂 Plan reader via network folder

First stage in test use: it **only checks**, without writing anything to the numbering list.
The plan that arrives by email is saved in a network folder, and the flow fires on its own, with
nobody clicking anything.

<p align="center">
  <img src="docs/img/mm_README_3.svg" alt="Diagram 3"/>
</p>

| Folder | What shows up in it |
|---|---|
| `1 - Novos` | Where the plan is saved. It stays empty: each PDF leaves here within seconds |
| `2 - Já cadastrado` | Plans where **all** codes already exist in the list |
| `3 - Precisa cadastrar` | Plans with **at least one** new code (or no readable code), with the report beside it |

<details>
<summary><b>Example of a generated report (fictional test plan)</b></summary>

```
Plano: TESTE 2 - sem clicar (MOBL9998).pdf
Conferido em: 03/12/2026, 11:03:30
Resultado: PRECISA CADASTRAR

Precisam cadastrar: MOBL9998
Já cadastrados: MOBL0157 (30-725)
```

</details>

- **Response time:** about 20 seconds between saving the PDF and it showing up in the result folder.
- **Several codes in the same plan:** each one is checked; those already registered appear with their list number.
- **Numbering list untouched:** the original spreadsheet is opened read-only.
- **Always on:** the flow stays published in n8n and watches the folder continuously; a plan saved while the PC is off is checked when it comes back.

<img width="100%" src="docs/img/cf_en_sec_6.svg" alt=""/>

## 📊 Plan tracking spreadsheet

The plans that the PCP saves in the day folder become, on their own, a row in the monthly tracking
spreadsheet: plan date, coil, batch, delivery deadline, cut type, weight and items.
The folder can have **any name and any subfolder**; the data comes from inside the PDF.

<p align="center">
  <img src="docs/img/mm_README_4.svg" alt="Diagram 4"/>
</p>

| Column | Where it comes from |
|---|---|
| Plan receipt | Date printed on the plan |
| Coil / Batch | Plan header (coil and sales order) |
| Delivery deadline | Earliest delivery among the items |
| Cut type | Rule below (in **yellow, with a comment**, when there is no certainty) |
| Business days to delivery | Formula in the spreadsheet itself |
| Plan weight | Coil weight in the header |
| Items | Plan codes, in the order they appear |

<details>
<summary><b>Cut-type rule</b></summary>

| Situation | Type |
|---|---|
| Roll | CL1 |
| Blank or sheet up to 550 mm wide | CL+CT3 |
| Blank or sheet over 550 mm | CL+CT1 |
| Coil already at the item width | straight to CT (no CL) |
| Trapezoid | CL+CT1+GL2 |
| Trapezoid with the coil already at width | CT1+GL2 🟡 |
| Items of the same plan on different machines (CT1 and CT3) | both 🟡 |
| Item width outside the plan and the numbering list | empty 🟡 |

</details>

- **Checked with real plans:** on a day with 26 plans, 22 rows came out identical to the hand-typed ones;
  in the other 4, the cut-type rule pointed out a divergence (3 of them marked in yellow).
- **No repeated rows:** a plan already in the spreadsheet (same date, coil, batch and item) is recognized and not posted again.
- **New month:** the tab is created on its own, copying the format and the summary box of the previous month.
- **Spreadsheet open by someone:** nothing is written; the plan goes in the next minute, once it is free.
- **Attachments downloaded as .zip** (the email's "download all"): the file is opened in a separate folder, without touching the PCP folder; the same plan loose and inside the .zip counts once.
- **Two plan models** read (with and without "mm" in the width, dates with and without zero, coil with roll code, weight with comma); a missing deadline, or one earlier than the plan date, is 🟡 for review.
- **Total of the summary box** in the new tabs counts all the month's plans.
- **Simulation of a real day:** 15 files from one day (12 PDFs and 3 .zip) became 28 rows, with 12 repeated copies recognized. In 178 plans from two months, all had coil, batch, weight and items read.

<img width="100%" src="docs/img/cf_en_sec_7.svg" alt=""/>

## ⚙️ How it works (full registration)

<p align="center">
  <img src="docs/img/mm_README_5.svg" alt="Diagram 5"/>
</p>

1. **Reading:** the numbering list and the cutting plans in the input folder are opened by the flow.
2. **Check:** the item codes of the plan are looked up in the list. The result is *already registered* (with the number) or *needs registration*.
3. **Assembly:** for each new item, the plan line is split into description, material, thickness, width and length, each with its tolerance.
4. **Registration:** the last row of the spreadsheet is copied (formulas and formatting) and the input fields are filled with the next sequential number. A repeated code is never registered twice.
5. **Notice:** an email lists what was added and what needs human review.

<img width="100%" src="docs/img/cf_en_sec_8.svg" alt=""/>

## 📋 Technical registration sheet (assisted)

The technical registration sheet of each new product used to be filled in by hand, field by field, from
the numbering list. Now a simple request (the item and who prepares it) generates the **ready PDF**,
with everything that comes from the spreadsheet filled in **in red**, so whoever reviews sees at a glance
what was filled in automatically.

<p align="center">
  <img src="docs/img/mm_README_6.svg" alt="Diagram 6"/>
</p>

| Sheet field | Where it comes from |
|---|---|
| Identification (item, customer, product no., date) | Numbering list and today's date |
| Specification | Built by rule: type + finish + standard + dimensions (minimized spangle only on galvanized grades that allow it) |
| Applied standard and NCM | Rule by material (galvanized or not) and internal tax table |
| Nominal, minimum and maximum dimensions | Numbering list (min./max. are the **tolerances**) |
| Finish and coating layer | Deduced from the material (e.g., Z100 layer) |
| Packaging | Wooden pallet and plastic protection; maximum weight per pallet read from the list |
| Pallet weight | Read from the pallet drawing, when it exists; otherwise, entered |
| Appearance, safety, certificate, processes, hardness | **Asked** for each sheet, in yes/no buttons or text |

<details>
<summary><b>Revision sheet: only what changed</b></summary>

When the product already exists and **only one data point changed**, the revision sheet carries only:

- the item identification, with **Revision** checked;
- the revised part (for example, the new description, read from the **note** that the registration leaves
  in the item's cell in the numbering list);
- the section *for revised products only* (stock availability).

Everything else stays blank.

</details>

### ✅ Digital approval, no paper

The PDF comes out with an **approval box**: when clicked, the ✔, the name of the person responsible and the
date appear, and the field **locks** (it cannot be unchecked). The PDF comes back by email and the check
reports, by comparing with the file that was sent, **which sheets came back approved, on what
date, and which are still missing**. The program never ticks the approval on behalf of the approver.

- **File name:** `Customer_N.No.pdf`; when the customer's number differs from the N.No, it also goes in the name.
- **Batch of items at once:** several items come out in sequence, each with its own sheet.
- **Spreadsheet untouched:** the numbering list is read only from a temporary copy; nothing is written to it.
- **Speed:** generation takes a few seconds per sheet (a delay of about 1 minute, caused by Excel releasing on exit, was eliminated).
- **Open-file warning:** if the old PDF is open in another program, the sheet reports it was not saved and moves on to the other items.
- **Quick access:** a desktop shortcut opens Claude Code already in the project folder; just say the item.

<img width="100%" src="docs/img/cf_en_sec_9.svg" alt=""/>

## 📐 Plan reading rules

<details>
<summary><b>Example of a line and what comes out of it</b></summary>

Plan line (fictional data):

```
MOBL9999 345 BLANK NORMA-ST-S-CR420LA (ESP.1,20±0,06X345,0±0,3X565,0+1-0) 3 99%
```

| Field | Extracted value |
|---|---|
| Code | `MOBL9999` |
| Description | `BLANK NORMA-ST-S-CR420LA` (the plan's, without the dimensions) |
| Material | `CR420LA` (last part of the description) |
| Thickness | 1.20 mm, tolerance +0.06 / −0.06 |
| Width | 345.0 mm, tolerance +0.3 / −0.3 |
| Length | 565.0 mm, tolerance +1 / −0 |
| Type | **Sheet** (has a length); without a length it becomes **Coil** |

</details>

- Symmetric (`±0,3`) and asymmetric (`+1-0`) tolerances are recognized.
- An item with two lengths (trapezoid) or without a tolerance **is not registered**: it goes to human review.

<img width="100%" src="docs/img/cf_en_sec_10.svg" alt=""/>

## 🏗️ Architecture

<p align="center">
  <img src="docs/img/mm_README_7.svg" alt="Diagram 7"/>
</p>

| Technology | Application in the project |
|---|---|
| **n8n** (installed on a network PC) | Flow orchestration: file reading, PDF and spreadsheet extraction, email notice |
| **Local File Trigger** from n8n | Automatic firing when a new plan reaches the network folder (with *polling*, which works on a shared folder) |
| **JavaScript** (Code blocks) | Code checking and splitting of dimensions and tolerances with regular expressions |
| **PowerShell** | Moving the PDF to the result folder; writing to the spreadsheet through Excel, preserving formulas and formatting |
| **JSON** | Data exchange between n8n and the writing script; versioned copy of the flow |
| **Python** | Technical sheet generation: list reading, deduction rules and filling |
| **Excel (COM automation)** | Filling the sheet template and exporting to PDF, without opening a window |
| **PyMuPDF** | Approval fields in the PDF (lockable box, date) and reading the weight from the pallet drawing |
| **xlrd** | Reading the numbering list (including the cell notes) |
| **Microsoft Edge** (windowless) | Generating fictional cutting plans in PDF for the tests |

Decisions recorded in [`docs/decisoes/`](docs/decisoes/).

<img width="100%" src="docs/img/cf_en_sec_11.svg" alt=""/>

## 🛠️ How it was built
- Built with **Claude Code**, block by block, with each flow step tested before the next.
- Tests with a fictional item injected into the plan text (n8n *pin data*), without depending on a new real plan.
- Writing always tested on a copy of the spreadsheet, never on the list in use.
- Plan reader tested with a **fictional PDF plan** (one existing code and one made up),
  generated automatically, and with the published flow receiving the file with no clicks.

<img width="100%" src="docs/img/cf_en_sec_12.svg" alt=""/>

## 🗺️ Roadmap
- [x] Read cutting plans in PDF and the numbering list
- [x] Check whether each code is already registered
- [x] Split description, material, dimensions and tolerances
- [x] Register new items with the next sequential number
- [x] Automatic check when the plan is saved in a network folder, no click
- [x] Result sorted into folders, with a report of what is missing
- [x] Flow published, watching the folder continuously
- [x] Tracking spreadsheet filled from the plans folder, with cut type and yellow alert
- [x] Tracking spreadsheet connected to the spreadsheet in use
- [ ] Active notice for whoever receives the plan (today the result is seen in the folder)
- [ ] Email notice with the automations' own account
- [ ] Items with two lengths (trapezoid) and second operation
- [ ] Parent coil number filled in automatically
- [ ] Running on a Linux server, writing without depending on Excel
- [ ] Receiving the plan directly from email
- [x] Technical registration sheet in PDF, with red fields, revision mode and digital approval (assisted)
- [x] Check of the approved sheets that come back by email
- [ ] Technical sheet without questions: processes, certificate and hardness coming from records
- [ ] Sheet sent straight to the approver, without a manual step
- [x] Quality certificates: chemistry, coating and bend-test check, PDF and delivery per invoice (assisted)
- [ ] Tables of European and carmaker standards for the certificate check

<img width="100%" src="docs/img/cf_en_sec_13.svg" alt=""/>

## 📁 Repository structure
```
├── n8n/
│   ├── leitor_planos.json              # plan reader: network folder → check → result folders
│   ├── conferir_codigos_pasta.js      # reader Code block: checks and decides the folder
│   ├── montar_fluxo_leitor.js         # builds the reader .json from the code above
│   ├── criar_pdf_teste.js             # generates a fictional cutting plan for testing
│   ├── conferir_plano.json            # full n8n flow (with registration)
│   ├── montar_cadastro.js             # Code block: splits dimensions and tolerances
│   ├── cadastrar_itens.ps1            # writes the new items to the spreadsheet through Excel
│   ├── planilha_planos/               # plan tracking spreadsheet
│   │   ├── ler_plano.js               # reads the plan and applies the cut-type rule
│   │   ├── procurar_planos_novos.ps1  # finds new PDFs in any subfolder
│   │   ├── gravar_na_planilha.ps1     # posts the rows through Excel (month tab, yellow, record)
│   │   └── montar_fluxo_planilha.js   # builds the flow .json
│   ├── testes/                        # PDF reading identical to n8n's and check against the spreadsheet
│   ├── ligar_n8n.sh
│   └── ligar_n8n_escondido.vbs        # starts n8n windowless at Windows startup
├── ficha/                             # technical registration sheet (assisted)
│   ├── gerar_ficha.py                 # reads the list, applies the rules and generates the PDF (new or revision)
│   └── conferir_assinadas.py          # reports which sheets came back approved
└── docs/decisoes/                     # architecture decisions (ADR)
```

<img width="100%" src="docs/img/cf_en_sec_14.svg" alt=""/>

## 📜 History

| Date | Stage |
|---|---|
| 2026-12-01 | Check and registration flow built and tested on a copy of the numbering list |
| 2026-12-03 | Plan reader via network folder: automatic firing, result in folders with a report, flow published and tested with a fictional plan |
| 2026-12-03 | Plan tracking spreadsheet: periodic search in the PCP folder, cut-type rule with yellow alert, month tab created on its own; tested on a copy with 26 real plans |
| 2026-12-03 | Plan spreadsheet connected: email .zip, new plan model, summary Total fixed; simulation of a whole day with 28 plans |
| 2026-12-10 | Assisted technical registration sheet: PDF with digital approval, fields filled in red, revision mode, packaging and hardness; generation in a few seconds |

<img width="100%" src="docs/img/cf_en_sec_15.svg" alt=""/>

## 🎯 Skills
Process automation with **n8n** and **Python** · filling PDF and Excel forms · AI-assisted automation (Claude Code) · PDF data extraction · regular expressions · tool integration (n8n ↔ PowerShell ↔ Excel) · flow design with human review.

---

<div align="center">

**From the cutting plan to the numbering list, without typing: what depended on someone checking and copying now happens on its own, with a record.**

</div>

<p align="center">
  <img width="100%" src="docs/img/cf_rodape.svg" alt=""/>
</p>
