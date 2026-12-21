# GuardAI: Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades

Projeto desenvolvido para o desafio final do Bootcamp **Santander Cibersegurança do Zero à Prática** (DIO).

## Objetivo
Evoluir um agente base (DIO Agent / Hermes) para atuar como o **GuardAI**, um especialista em AppSec capaz de identificar falhas em código e recomendar correções seguras utilizando instruções e *skills* em Markdown.

## Estrutura do Repositório
- `skills/appsec_analyzer.md`: Definição da persona e metodologia de análise de vulnerabilidades do GuardAI.
- `exemplos/login_sqli.py`: Demonstração prática de um login vulnerável a **SQL Injection** e sua respectiva correção com **consulta parametrizada** (`?`).

## Vulnerabilidade Analisada: SQL Injection
- **Problema:** Concatenação direta de entrada do usuário na query SQL (`f"SELECT ... '{usuario}'"`), permitindo injeção de comandos como `' OR '1'='1`.
- **Solução:** Uso de *Prepared Statements* (consultas parametrizadas), separando a lógica da query dos dados enviados pelo usuário.
