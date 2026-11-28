# dio-agent-cybersecurity
Especialização do DIO Agent em cibersegurança, com foco em análise de vulnerabilidades e segurança de aplicações.

## Sobre o projeto

O DIO Agent é um agente mentor que apoia estudantes na aprendizagem de tecnologia. Este projeto especializa suas orientações em cibersegurança, com ênfase em análise defensiva de vulnerabilidades e segurança de aplicações.

O Hermes Agent é utilizado como ambiente de execução: ele carrega as instruções, a persona, a base de conhecimento e as Skills do projeto para orientar as conversas.

## Projeto original e créditos

O projeto original é o **DIO Agent**, disponível em [https://github.com/digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent). Este repositório foi desenvolvido a partir do projeto original da DIO.

Como parte deste estudo, foram adicionadas personalizações para o contexto de cibersegurança, a Skill de análise de vulnerabilidades, a base de conhecimento de segurança e o laboratório didático de SQL Injection.

Os arquivos originais pertencem aos seus respectivos titulares. O arquivo `LICENSE`, que continha uma licença MIT para este repositório, foi removido porque não há confirmação de autorização para relicenciar os arquivos originais da DIO. Essa remoção não cria uma nova licença nem concede autorização para redistribuir os arquivos originais. Respeite os direitos e as condições aplicáveis definidos pelos respectivos titulares.

## Objetivos

- Apoiar o aprendizado de conceitos de cibersegurança com explicações acessíveis e exemplos práticos.
- Orientar análises defensivas de código e vulnerabilidades, distinguindo evidências, hipóteses e lacunas de informação.
- Ensinar a avaliar riscos e propor correções que tratem a causa do problema.
- Incentivar práticas seguras e testes somente em ambientes próprios ou explicitamente autorizados.
- Demonstrar SQL Injection e consultas parametrizadas em um laboratório local e controlado.

## Tecnologias e ferramentas

- **Python:** implementação dos exemplos de aplicação e do laboratório.
- **SQLite:** banco utilizado pelos exemplos do laboratório; os scripts SQL Injection usam uma base em memória.
- **Hermes Agent:** ambiente de execução do agente e carregamento das instruções e dos arquivos de conhecimento.
- **Markdown:** formato das instruções, Skills, documentação e base de conhecimento.
- **Git e GitHub:** versionamento e apresentação do projeto.

## Estrutura do projeto

```text
.
├── AGENTS.md
├── README.md
├── agent/
│   ├── app.py
│   ├── persona.md
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md
├── docs/
│   ├── glossary.md
│   └── youcom-mcp.md
├── lab/
│   └── sql-injection/
│       ├── app_vulneravel.py
│       └── app_corrigido.py
└── skills/
    ├── vulnerability-analysis/
    │   ├── SKILL.md
    │   └── README.md
    ├── explain-concept/
    ├── portfolio-review/
    ├── study-plan/
    ├── unblock-challenge/
    └── web-search/
```

- **`agent/`:** reúne a persona, exemplos de código e arquivos de conhecimento do agente.
- **`skills/`:** contém guias especializados que orientam o agente em tarefas como análise de vulnerabilidades, explicação de conceitos e revisão de portfólio.
- **`docs/`:** reúne documentação de apoio, como o glossário do projeto.
- **`lab/sql-injection/`:** contém as duas versões do exemplo didático de SQL Injection.
- **`AGENTS.md`:** define as orientações gerais, aponta arquivos de conhecimento e relaciona as Skills do projeto.

## Personalizações realizadas

- **Skill `vulnerability-analysis`:** define um processo para entender o contexto, confirmar autorização antes de recomendar testes ativos, inspecionar código, explicar achados, avaliar riscos, sugerir correções e considerar riscos residuais. A Skill também orienta a relacionar MITRE ATT&CK somente quando houver correspondência adequada.
- **Base `security-basics.md`:** reúne fundamentos de segurança, tríade CIA, princípios de proteção, segurança de aplicações, monitoramento, continuidade, OWASP, MITRE ATT&CK, análise defensiva e autorização.
- **Persona em `agent/persona.md`:** orienta o DIO Agent como mentor, priorizando autonomia, paciência, clareza e encorajamento. Esses princípios sustentam uma abordagem didática também nos temas de cibersegurança.
- **Referências em `AGENTS.md`:** incluem a base de segurança e as Skills de análise de vulnerabilidades e revisão de portfólio, orientando o agente sobre quando consultar cada recurso.

## Laboratório SQL Injection

O laboratório compara duas formas de construir uma consulta de autenticação:

- **`app_vulneravel.py`:** concatena os valores recebidos diretamente no texto SQL. Isso mistura entrada com a estrutura do comando e permite que a consulta interprete dados como parte de sua sintaxe.
- **`app_corrigido.py`:** usa parâmetros vinculados (`?`) e envia os valores separadamente ao SQLite. Assim, os valores são tratados como dados, não como parte da instrução SQL.

Os dois scripts criam uma base SQLite em memória com dados fictícios. A demonstração é local e não se conecta a serviços ou bancos externos.

## Testes e validações

Nos resultados observados para o projeto:

- A análise identificou a SQL Injection na versão que concatena os valores à consulta.
- A causa e a correção com consultas parametrizadas foram explicadas.
- A mesma entrada de demonstração foi rejeitada pela versão corrigida.
- O Hermes Agent carregou os novos arquivos de Skill e de conhecimento.
- Antes de recomendar testes ativos, o agente perguntou se o ambiente era próprio ou autorizado.

## Como executar

Abra um terminal na raiz do projeto. Para iniciar o Hermes Agent, execute:

```powershell
hermes
```

Para executar os exemplos do laboratório no Windows, use Python:

```powershell
python .\lab\sql-injection\app_vulneravel.py
```

```powershell
python .\lab\sql-injection\app_corrigido.py
```

Cada script cria sua própria base SQLite em memória durante a execução.

## Aprendizados

O projeto oferece prática e material de estudo sobre:

- Identificação e análise defensiva de vulnerabilidades.
- Avaliação contextual de riscos e comunicação de achados.
- SQL Injection e a diferença entre concatenação SQL e consultas parametrizadas.
- Correção da causa raiz e verificação do comportamento corrigido.
- Comportamento responsável de agentes, incluindo a confirmação de autorização antes de orientar testes ativos.

## Limitações e segurança

O laboratório é didático, local e limitado aos exemplos apresentados. Ele não substitui uma auditoria profissional, uma avaliação completa da aplicação nem uma revisão especializada do ambiente.

Testes ativos devem ocorrer somente em sistemas próprios ou com autorização explícita, sempre dentro do escopo permitido. Não utilize os exemplos como justificativa para testar sistemas de terceiros.
