# CLAUDE.md

## Sobre o projeto
O `ia-dev-lab` é um projeto de laboratório para a atividade prática "Configuração do
Ambiente e Fluxo de Trabalho com IA". Contém um validador de CPF em Python (`src/`),
seus testes (`tests/`) e a documentação do processo de desenvolvimento assistido por IA
(`docs/`), incluindo ADRs e o comparativo de prompts fraco vs. eficaz.

## Comandos
- `python hello.py` -> roda o script de teste inicial do ambiente
- `python -m unittest discover -s tests` -> roda toda a suíte de testes
- `python -m src.cpf_validator` -> executa o módulo do validador de CPF diretamente

## Convenções de código
- Código em Python 3.12+, seguindo PEP 8.
- Funções e variáveis em `snake_case`; classes em `PascalCase`.
- Toda função pública deve ter type hints e docstring curta (uma linha).
- Testes usam a biblioteca padrão `unittest` (ver regra específica em `tests/CLAUDE.md`).

## Não fazer
- Não commitar diretamente na branch `main`; usar branches `feature/*`.
- Não adicionar dependências externas sem necessidade real (preferir a stdlib).
- Não aceitar mensagens de commit geradas por IA sem revisão humana antes do commit.
