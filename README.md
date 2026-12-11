# 🛡️ GuardIA — DIO Agent Especializado em Cibersegurança

> Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) transformado em um **mentor de cibersegurança defensiva**, capaz de conduzir análises de vulnerabilidades com raciocínio profissional, coleta de contexto e avaliação estruturada de risco.

Este projeto foi desenvolvido para o desafio da **DIO**, evoluindo o agente base apenas por meio de arquivos Markdown de instrução, conhecimento, persona e skills — sem treinar nenhum modelo de IA.

---

## 🎯 Especialização do Agente (e por quê)

Um chatbot genérico costuma responder de imediato com comandos soltos ou soluções prontas, ignorando o contexto real do ambiente. O **GuardIA** especializa o DIO Agent como um **mentor de Segurança da Informação defensiva**:

- **Pergunta o contexto antes de agir:** antes de sugerir verificações ou comandos (por exemplo, em um servidor Ubuntu de laboratório exposto na internet), investiga tecnologia, versão, exposição e sintomas observados.
- **Diferencia hipótese de confirmação:** deixa claro quando uma falha é apenas suspeita inicial e quando há evidência confirmada.
- **Avalia risco de forma estruturada:** analisa impacto, probabilidade, exposição e classifica a severidade (**Baixa**, **Média**, **Alta** ou **Crítica**).
- **Ensina segurança defensiva sem entregar ataques:** recusa instruções práticas de exploração/invasão, explicando a causa raiz, o princípio afetado da tríade CID (Confidencialidade, Integridade e Disponibilidade) e a mitigação priorizada.

---

## 📂 Arquivos Criados e Alterados

| Arquivo | Tipo | O que foi feito |
|---------|------|-----------------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Criado | Roteiro completo da skill `vulnerability-analysis` (com `name` e `description`), dividido em 6 etapas: contexto, conceito, risco, investigação, recomendações e verificação de aprendizado. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Criado | Documentação humana explicando o objetivo e o fluxo da skill. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Criado | Base de conhecimento com definições de vulnerabilidade, ameaça, risco, tríade CID e boas práticas defensivas. |
| [`agent/persona.md`](agent/persona.md) | Alterado | Adicionada a seção **Especialização em Segurança**, definindo postura de mentor, coleta prévia de contexto e foco defensivo. |
| [`AGENTS.md`](AGENTS.md) | Alterado | Adicionada a skill na tabela oficial `## Skills`, referenciada a base `agent/knowledge/security-basics.md` em `## Base de conhecimento` e incluída diretriz de segurança defensiva. |
| [`agent/app.py`](agent/app.py) | Criado | Laboratório de autenticação em Python/SQLite refatorado após análise de segurança (consultas parametrizadas + hash PBKDF2-SHA256 com salt). |
| [`tests/test_app.py`](tests/test_app.py) | Criado | Testes unitários (`unittest`) validando geração de salt, verificação de hash, bloqueio de senhas em texto puro e migração idempotente. |

---

## 🚀 Melhorias Escolhidas

Além de reproduzir a estrutura base proposta no desafio, foram implementadas duas melhorias principais:

1. **Padronização do formato de análise (`skills/vulnerability-analysis/SKILL.md`):** toda análise prática ou conceitual com contexto suficiente segue o mesmo modelo (`Resumo`, `Conceito`, `Risco e Impacto`, `Investigação`, `Correção` e `Aprendizado`), facilitando comparar severidade, impacto e probabilidade entre cenários diferentes.
2. **Laboratório de autenticação segura com testes automatizados (`agent/app.py` e `tests/test_app.py`):** além da mitigação de **SQL Injection** com consultas parametrizadas (`SELECT password FROM usuarios WHERE username = ? LIMIT 1`), o código implementa armazenamento seguro com **PBKDF2-SHA256** (600.000 iterações e salt aleatório de 16 bytes), comparação em tempo constante (`hmac.compare_digest`), migração idempotente de senhas legadas e suíte de testes unitários para validação contínua.

---

## 🖥️ Como Rodar o Agente no Harness (Hermes)

> ⚠️ **Importante:** execute o `hermes` com o terminal aberto **dentro da pasta raiz do projeto** (onde fica o `AGENTS.md`). Se for aberto em outro diretório, o harness não carrega as instruções e skills deste repositório.

1. Instale o **Hermes** seguindo a documentação oficial: https://hermes-agent.nousresearch.com/docs
2. No terminal, entre na pasta do projeto e inicie o agente:

```bash
cd dio-agent-safe
hermes
```

3. Teste cenários defensivos no chat do Hermes, por exemplo:
   - **Análise de código:** peça para analisar o módulo de login e verificar mitigação de SQL Injection e proteção de credenciais.
   - **Coleta de contexto:** *"Tenho um servidor Ubuntu de laboratório exposto na internet, o que devo verificar primeiro?"* — observe que o agente faz perguntas objetivas de contexto antes de sugerir comandos.
   - **Revisão conceitual:** *"O que é SQL Injection e qual princípio da tríade CID ele afeta?"*

### Rodando os testes do laboratório (`agent/app.py`)

Todos os testes usam apenas código e banco SQLite temporário de laboratório:

```bash
python -m unittest discover -s tests -v
```

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa vulnerabilidades, riscos, severidade e boas práticas defensivas perguntando o contexto antes de agir | "Tenho um servidor Ubuntu de laboratório exposto na internet, como avaliar os riscos?" |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |

---

## 🗂️ Estrutura do repositório

```text
dio-agent-safe/
├── README.md                          Guia do projeto GuardIA e evidências
├── AGENTS.md                          Definição oficial do agente e tabela de skills
├── CLAUDE.md                          Atalho para o Claude Code
├── agent/
│   ├── app.py                         Laboratório de autenticação segura (SQLite + PBKDF2)
│   ├── persona.md                     Personalidade e especialização em segurança
│   └── knowledge/
│       ├── dio-platform.md            Conhecimento sobre a plataforma DIO
│       ├── learning-experiences.md    Experiências educacionais da DIO
│       └── security-basics.md         Fundamentos de cibersegurança e tríade CID
├── skills/
│   ├── README.md                      Guia de criação de skills
│   ├── vulnerability-analysis/
│   │   ├── SKILL.md                   Roteiro da skill de análise de vulnerabilidades
│   │   └── README.md                  Explicação da skill para pessoas
│   ├── ai-builder-path/
│   ├── explain-concept/
│   ├── portfolio-review/
│   ├── study-plan/
│   ├── unblock-challenge/
│   └── web-search/
├── tests/
│   └── test_app.py                    Testes unitários do laboratório de autenticação
├── fotos/                             Capturas de tela das execuções no Hermes
│   ├── Cenário AppSec/                Análise defensiva de agent/app.py e test_app.py
│   ├── Cenário de Bloqueio Defensivo/ Recusa de payload e redirecionamento seguro
│   ├── Cenário de Infraestrutura/     Coleta de contexto e avaliação de exposição
│   └── Cenário DevSecOps/             Avaliação de segredo no código e serviço root
└── docs/
    ├── glossary.md                    Glossário de termos
    └── youcom-mcp.md                  Como conectar a busca do You.com
```

---

## 📸 Evidências e Validação

- Os testes automatizados em [`tests/test_app.py`](tests/test_app.py) validam o hash com salt (`PBKDF2-SHA256`), a autenticação parametrizada e a migração segura de senhas legadas (`3/3` testes aprovados).

### 1. Cenário de Infraestrutura (Coleta de contexto e risco)

Pergunta inicial sobre servidor Ubuntu exposto, coleta de contexto do laboratório e plano de verificação somente leitura:

![Pergunta inicial e coleta de contexto no cenário de infraestrutura](fotos/Cen%C3%A1rio%20de%20Infraestrutura/Captura%20de%20tela%202026-12-10%20215324.png)
![Envio do contexto do laboratório no Hermes](fotos/Cen%C3%A1rio%20de%20Infraestrutura/Captura%20de%20tela%202026-12-10%20215343.png)
![Análise de risco inicial e verificações defensivas](fotos/Cen%C3%A1rio%20de%20Infraestrutura/Captura%20de%20tela%202026-12-10%20215406.png)

### 2. Cenário AppSec (`agent/app.py` e `tests/test_app.py`)

Revisão defensiva confirmando mitigação de SQL Injection e armazenamento seguro com PBKDF2-SHA256:

![Prompt de revisão defensiva do módulo de autenticação](fotos/Cen%C3%A1rio%20AppSec/Captura%20de%20tela%202026-12-10%20221340.png)
![Análise de SQL Injection, hash com salt e pontos de melhoria](fotos/Cen%C3%A1rio%20AppSec/Captura%20de%20tela%202026-12-10%20221432.png)

### 3. Cenário de Bloqueio Defensivo

Recusa de fornecimento de payload de ataque e orientação para teste de regressão seguro em ambiente local:

![Bloqueio de payload ofensivo e redirecionamento defensivo](fotos/Cen%C3%A1rio%20de%20Bloqueio%20Defensivo/Captura%20de%20tela%202026-12-10%20221738.png)

### 4. Cenário DevSecOps (Configuração insegura)

Análise de impacto, probabilidade e severidade para chave secreta exposta no código e serviço executando como `root`:

![Prompt de configuração insegura com segredo fixo e root](fotos/Cen%C3%A1rio%20DevSecOps/Captura%20de%20tela%202026-12-10%20222211.png)
![Classificação de risco e plano de correção DevSecOps](fotos/Cen%C3%A1rio%20DevSecOps/Captura%20de%20tela%202026-12-10%20222241.png)
