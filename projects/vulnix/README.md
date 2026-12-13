![Vulnix · Vulnerability management for Windows](vulnix.svg)

**Vulnix** is a portable Windows application that helps teams review findings from authorized security assessments and turn them into reports. I worked on it with my university capstone team.

## From a finding to a report

A technical result is only useful to the person fixing it if they can tell what it affects and what to check next. Vulnix brings that review into a single desktop application.

| Step | What the reviewer needs |
| :--- | :--- |
| Identify the asset | Which system does this observation belong to? |
| Review the finding | What did the assessment show, and what still needs confirmation? |
| Prepare the report | What information should the team responsible for the system receive? |

## A reporting example

> **Illustrative example · fictional data**  
> **Asset** · Internal training portal  
> **Observation** · The service inventory lists an older software version.  
> **Next step** · Ask the application owner to confirm the installed version and update the inventory.

The example keeps the observation separate from the conclusion. An outdated inventory entry alone does not establish a vulnerability.

## Engineering decisions

The team connected a **Python and FastAPI** backend to a **Laravel and Livewire** interface. Packaging with **NativePHP and Electron** lets the reviewer use the application on Windows without installing a separate development environment.

This page describes the project. The source code and build files are private.

<details>
<summary><strong>Em português</strong></summary>

O **Vulnix** foi meu TCC em equipe. Criamos um aplicativo portátil para Windows que organiza os resultados de avaliações de segurança autorizadas e gera relatórios.

A interface em Laravel e Livewire se comunica com uma API em Python e FastAPI. O exemplo acima usa dados fictícios. A documentação pública apresenta o projeto sem distribuir o código-fonte.

</details>

---

[← Back to the portfolio](https://github.com/Stawyn) · [LinkedIn](https://www.linkedin.com/in/joaovictorbrandini/)
