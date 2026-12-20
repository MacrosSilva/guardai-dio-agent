# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## 🛡️ GuardAI — especialização deste projeto (Desafio Final DIO)

Este repositório é uma evolução do DIO Agent para o **projeto final do Bootcamp Santander
Cibersegurança**. A ideia do desafio é especializar o agente **só com arquivos** (nenhum modelo é
treinado): ele "aprende" pelo que está escrito na skill, no conhecimento e na persona.

**A especialização:** transformei o DIO Agent num **mentor de AppSec (GuardAI)**. Em vez de responder
direto, ele conduz uma análise de segurança como um profissional faria — **pergunta o contexto antes
de agir**, classifica o risco num formato padrão (impacto, probabilidade, severidade e técnica do
MITRE ATT&CK) e orienta a correção, sempre em ambiente de laboratório e **sem entregar exploit pronto**.

**Arquivos criados/alterados:**

| Arquivo | O que é |
|---------|---------|
| `skills/vulnerability-analysis/SKILL.md` | **Criado** — o roteiro que o agente segue na análise |
| `skills/vulnerability-analysis/README.md` | **Criado** — explica a skill para pessoas |
| `agent/knowledge/security-basics.md` | **Criado** — fundamentos (vulnerabilidade, ameaça, risco, tríade CIA, boas práticas) |
| `agent/persona.md` | **Alterado** — trecho da persona GuardAI (modo segurança) |
| `AGENTS.md` | **Alterado** — nova linha na tabela de skills + referência ao conhecimento |
| `README.md` | **Alterado** — esta seção + a skill na tabela |
| `lab/app.py` e `lab/app_fixed.py` | **Criados** — código vulnerável (SQL Injection) e a versão corrigida, para testar o agente |

**A melhoria que escolhi:** padronizar a saída da análise sempre no mesmo formato
(impacto / probabilidade / severidade / MITRE ATT&CK), para dar para comparar diferentes casos.

**Como rodar e testar:**
1. Abra o harness (ex.: Hermes) num terminal **dentro da pasta do projeto** (senão ele não acha os arquivos).
2. Peça ao agente, como especialista em AppSec, que analise o `lab/app.py`.
3. Ele deve **perguntar o contexto** e então apontar o SQL Injection, classificar o risco e orientar a correção.
4. Troque pelo `lab/app_fixed.py` (consulta parametrizada) e peça uma nova análise para confirmar a mitigação.

> **Nota pessoal:** O que mais chamou minha atenção foi ver que é possível criar um agente
> especialista sem precisar treinar modelos, apenas usando texto. Um arquivo `SKILL.md` bem
> estruturado transformou a postura dele: em vez de sair dando respostas imediatas, ele começou a
> investigar o cenário antes de tomar qualquer ação, exatamente como um especialista em segurança
> atuaria. Na prática, ficou claro que boas instruções escritas têm o mesmo peso que o código na
> construção de um agente.

### 🖼️ Evidências (GuardAI em ação)

O agente foi executado no harness (Claude Code), na pasta do projeto, analisando o `lab/app.py`:

1. **Pergunta o contexto antes de analisar** (o diferencial da skill):
   ![GuardAI pergunta o contexto](images/guardai-01-contexto.png)

2. **Análise, classificação padrão e validação da correção** (`app.py` × `app_fixed.py`):
   ![GuardAI analisa e valida](images/guardai-02-analise-validacao.png)

3. **Prevenção e próximos passos:**
   ![GuardAI orienta prevenção](images/guardai-03-prevencao.png)

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa uma vulnerabilidade do seu código de laboratório como um mentor de AppSec, orientando a correção | "Esse meu login está seguro contra SQL Injection?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
