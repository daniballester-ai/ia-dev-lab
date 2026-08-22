# Relatório Final — Configuração do Ambiente e Fluxo de Trabalho com IA

**Repositório:** https://github.com/daniballester-ai/ia-dev-lab
**Pull Request:** https://github.com/daniballester-ai/ia-dev-lab/pull/1

## 1. Ferramenta(s) de IA configurada(s) e por quê
Usei o **Claude Code**, integrado ao VS Code via extensão. Escolhi essa ferramenta
porque ela cobre, ao mesmo tempo, as duas categorias pedidas (CLI agent e assistente
de IDE), tem acesso nativo a terminal/Git/arquivos do projeto, e suporta
nativamente os formatos exigidos pela atividade (`CLAUDE.md` e `.mcp.json`). Detalhes
da decisão em [`docs/adr/0001-escolha-da-ferramenta-de-ia.md`](docs/adr/0001-escolha-da-ferramenta-de-ia.md).

## 2. Trecho mais útil do CLAUDE.md
A seção "Comandos" foi a mais útil na prática:
```
## Comandos
- python hello.py -> roda o script de teste inicial do ambiente
- python -m unittest discover -s tests -> roda toda a suíte de testes
- python -m src.cpf_validator -> executa o módulo do validador de CPF diretamente
```
Isso evitou que eu precisasse reexplicar, a cada prompt, como rodar os testes do
projeto — a IA passou a responder corretamente com base só nisso (validado na
Etapa 2, pergunta "qual comando eu uso para rodar os testes?").

## 3. Diferença principal entre prompt fraco e prompt eficaz
O prompt fraco ("Crie uma função pra validar CPF") gerou, no meu modelo principal, uma
função que só checava o tamanho da string — não validava CPF de fato. O prompt
eficaz, com contexto do projeto, exemplo de padrão de código, restrições explícitas
(tratar pontuação, rejeitar dígitos repetidos, usar apenas stdlib) e forma de validar
(testes unitários), gerou uma implementação correta do algoritmo de dígitos
verificadores, já com testes cobrindo os casos de borda pedidos. A diferença de
qualidade foi maior no modelo principal do que no modelo menor (Haiku), que "advinhou"
boa parte do contexto mesmo com o prompt fraco — evidência de que bons prompts
importam mais quanto menor a capacidade do modelo, mas seguem sendo essenciais mesmo
com modelos fortes. Detalhes completos em
[`docs/prompts-comparacao.md`](docs/prompts-comparacao.md).

## 4. Obstáculo enfrentado e como tentei resolver
Não consegui validar, dentro da mesma sessão de chat, uma conexão *ao vivo* com o
servidor MCP `filesystem` configurado em `.mcp.json`, porque o `.mcp.json` de um
projeto só é carregado pelo Claude Code no início da sessão a partir do diretório de
trabalho — e o projeto `ia-dev-lab` foi criado durante a própria sessão em uso.
Contornei isso testando o servidor isoladamente via `npx` (confirmando que baixa e
inicia corretamente) e documentei o passo a passo para validação em uma nova sessão
em [`docs/mcp-setup.md`](docs/mcp-setup.md).
