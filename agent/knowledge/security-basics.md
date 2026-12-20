# Fundamentos de segurança (security-basics)

Base de conhecimento que a skill `vulnerability-analysis` usa. Leia este arquivo quando a conversa
envolver análise de segurança, vulnerabilidades ou risco.

## Conceitos fundamentais

- **Vulnerabilidade:** uma falha ou fraqueza em um sistema que pode ser explorada (ex.: um login
  que monta SQL concatenando a entrada do usuário).
- **Ameaça:** um agente ou evento que pode explorar a vulnerabilidade (ex.: um atacante que tenta
  SQL Injection).
- **Risco:** a combinação da probabilidade de a ameaça explorar a vulnerabilidade com o impacto
  que isso causaria. Risco = probabilidade × impacto.
- **Exploit:** a técnica ou o código que efetivamente aproveita a vulnerabilidade. (Aqui, o agente
  **explica** o conceito, mas não fornece exploit pronto.)

## A tríade CIA (CID)

Toda análise de segurança gira em torno de proteger três propriedades:

- **Confidencialidade:** só quem tem permissão acessa a informação. (Um vazamento quebra isto.)
- **Integridade:** a informação não é alterada indevidamente. (Adulterar dados quebra isto.)
- **Disponibilidade:** o sistema e os dados ficam acessíveis quando necessários. (Um ransomware ou
  um DoS quebra isto.)

Ao avaliar uma falha, pergunte: qual propriedade da tríade ela ameaça?

## Como classificar o risco (formato padrão)

Para comparar casos, descreva sempre assim:

```
Vulnerabilidade: <nome>
Impacto:        <baixo | médio | alto>
Probabilidade:  <baixa | média | alta>
Severidade:     <baixa | média | alta>
MITRE ATT&CK:   <técnica relacionada>
```

O **MITRE ATT&CK** é um catálogo público de técnicas usadas por atacantes (ex.: `T1190 - Exploit
Public-Facing Application`). Citar a técnica ajuda a padronizar a linguagem com o mercado.

## Boas práticas de defesa (gerais)

- **Validação e tratamento de entrada:** nunca confie no que o usuário envia.
- **Consultas parametrizadas / prepared statements:** evitam SQL Injection.
- **Menor privilégio:** cada conta e serviço só com o acesso que realmente precisa.
- **Atualizações em dia:** fecha vulnerabilidades conhecidas.
- **Defesa em profundidade:** várias camadas (firewall, EDR, monitoramento), nenhuma sozinha.
- **Autenticação forte + MFA:** reduz o valor de uma senha vazada.
- **Backup offline (3-2-1):** resiliência contra ransomware.
- **DevSecOps:** revisar segurança a cada alteração, antes da produção.

## Exemplo de referência: SQL Injection

Um login que faz `"SELECT * FROM users WHERE user='" + entrada + "'"` permite que a entrada
`' OR '1'='1` altere a lógica da query e burle a autenticação. A correção é usar **consulta
parametrizada**, em que a entrada é tratada como dado, nunca como parte do comando SQL.
Ameaça principalmente a **confidencialidade** e a **integridade**.

## Ética e limites

Toda prática acontece em **ambiente de laboratório, com código e servidores do próprio estudante**,
e **com autorização**. Testar sistemas de terceiros sem permissão é crime (no Brasil, Lei
12.737/2012). O objetivo de entender a ofensiva é sempre **saber defender**.
