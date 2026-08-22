# Comparação: Prompt Fraco vs. Prompt Eficaz

Funcionalidade escolhida: função de validação de CPF (`src/cpf_validator.py`).

## Prompt fraco

> "Crie uma função pra validar CPF."

**Resposta (Claude Sonnet 5):**
```python
def validar_cpf(cpf):
    if len(cpf) == 11:
        return True
    return False
```
Apenas verifica o comprimento da string — aceita qualquer sequência de 11 caracteres,
inclusive `"aaaaaaaaaaa"` ou `"11111111111"`, como CPF válido.

**Resposta (Claude Haiku 4.5, mesmo prompt):** produziu uma implementação correta e
razoavelmente completa por conta própria (algoritmo de módulo 11, tratamento de
pontuação, rejeição de dígitos repetidos, bloco de auto-teste). Isso mostra que a
qualidade de um prompt fraco depende bastante da capacidade do modelo: um modelo mais
forte pode compensar a falta de contexto explícito.

## Prompt eficaz

> Contexto: Estou desenvolvendo o módulo `src/cpf_validator.py` do projeto `ia-dev-lab`
> (Python 3.12, apenas biblioteca padrão, PEP 8, snake_case, type hints e docstring
> curta de uma linha em toda função pública).
>
> Tarefa: Implemente uma função `validar_cpf(cpf: str) -> bool` que valida um CPF
> brasileiro usando o algoritmo oficial dos dígitos verificadores (módulo 11), não
> apenas o tamanho da string.
>
> Exemplo de padrão de código a seguir: `def normalizar_cpf(cpf: str) -> str: """Remove
> pontuação e espaços do CPF, retornando apenas dígitos.""" ...`
>
> Restrições: sem dependências externas; tratar CPFs com e sem pontuação; rejeitar CPFs
> com todos os dígitos iguais (passam no módulo 11 mas são inválidos na prática);
> rejeitar strings com tamanho diferente de 11 dígitos após normalização.
>
> Forma de validar: incluir testes `unittest` cobrindo CPF válido (com/sem pontuação),
> dígito verificador inválido, todos os dígitos iguais e tamanho inválido.

**Resposta (Claude Sonnet 5 e Claude Haiku 4.5):** ambos os modelos produziram uma
implementação correta do algoritmo de módulo 11, com `normalizar_cpf` +
`validar_cpf`, rejeição de dígitos repetidos e suíte de testes `unittest` cobrindo os
casos pedidos. O resultado ficou salvo em [`src/cpf_validator.py`](../src/cpf_validator.py)
e [`tests/test_cpf_validator.py`](../tests/test_cpf_validator.py) (versão do Haiku, mais
testes extras, usada como final). Todos os 16 testes passam.

## Diferenças observadas

1. **Correção**: o prompt fraco gerou uma "validação" que não valida nada de fato
   (aceita CPFs inválidos); o prompt eficaz implementou o algoritmo real de dígitos
   verificadores.
2. **Cobertura de casos extremos**: só o prompt eficaz tratou explicitamente CPFs com
   pontuação, dígitos repetidos e tamanhos inválidos — porque essas restrições foram
   pedidas explicitamente.
3. **Testabilidade**: apenas o prompt eficaz produziu testes automatizados junto com o
   código, porque a "forma de validar o resultado" fazia parte do pedido.
4. **Aderência às convenções do projeto**: o prompt eficaz gerou código já alinhado ao
   `CLAUDE.md` (type hints, docstring curta, stdlib apenas) por ter recebido esse
   contexto; o prompt fraco ignorou completamente essas convenções.
5. **Efeito do modelo**: a diferença entre os dois modelos foi grande no prompt fraco
   (Haiku "adivinhou" contexto que o Sonnet, ao seguir o pedido ao pé da letra, não
   assumiu) e pequena no prompt eficaz — evidência de que um bom prompt reduz a
   dependência da qualidade/capacidade do modelo. Ressalva: o exemplo de padrão dado no
   prompt eficaz já incluía a assinatura de `normalizar_cpf`, o que aproximou bastante
   as duas respostas — em um teste mais rigoroso, esse exemplo deveria ser menos
   específico.

**Modelos utilizados:** Claude Sonnet 5 (modelo principal) e Claude Haiku 4.5 (modelo de
menor performance, para repetição pedida no item 5 da Etapa 4).
