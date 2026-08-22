# ia-dev-lab

Projeto de laboratório da atividade prática "Configuração do Ambiente e Fluxo de
Trabalho com IA" (disciplina Desenvolvimento de Software com IA, PPGTI/IMD-UFRN).
Contém um validador de CPF em Python usado como funcionalidade de exemplo para
praticar configuração de ferramenta de IA, contexto de projeto (`CLAUDE.md`), boas
práticas de prompt e integração com Git/GitHub e MCP.

## Instalação

Requisitos: Python 3.12+ (apenas biblioteca padrão, sem dependências externas).

```bash
git clone <url-do-repositorio>
cd ia-dev-lab
```

## Comandos principais

| Comando | O que faz |
|---|---|
| `python hello.py` | Roda o script de teste inicial do ambiente |
| `python -m unittest discover -s tests` | Roda toda a suíte de testes |
| `python -m src.cpf_validator` | Executa o validador de CPF com exemplos |

## Estrutura do projeto

```
ia-dev-lab/
|-- CLAUDE.md
|-- README.md
|-- hello.py
|-- .mcp.json
|-- docs/
|   |-- adr/
|   |   `-- 0001-escolha-da-ferramenta-de-ia.md
|   `-- prompts-comparacao.md
|-- src/
|   `-- cpf_validator.py
`-- tests/
    |-- CLAUDE.md
    `-- test_cpf_validator.py
```

## Documentação

- Decisões de arquitetura: [`docs/adr/`](docs/adr/)
- Comparação de prompt fraco vs. eficaz: [`docs/prompts-comparacao.md`](docs/prompts-comparacao.md)
