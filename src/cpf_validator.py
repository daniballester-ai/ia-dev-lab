"""Validador de CPF (Cadastro de Pessoas Físicas) usando o algoritmo oficial de dígitos verificadores."""


def normalizar_cpf(cpf: str) -> str:
    """Remove pontuação e espaços do CPF, retornando apenas dígitos."""
    return "".join(c for c in cpf if c.isdigit())


def _calcular_digito(cpf_parcial: str) -> int:
    """Calcula um dígito verificador a partir dos dígitos anteriores do CPF."""
    peso_inicial = len(cpf_parcial) + 1
    soma = sum(int(digito) * peso for digito, peso in zip(cpf_parcial, range(peso_inicial, 1, -1)))
    resto = soma % 11
    return 0 if resto < 2 else 11 - resto


def validar_cpf(cpf: str) -> bool:
    """Valida um CPF brasileiro, com ou sem pontuação, usando o módulo 11."""
    digitos = normalizar_cpf(cpf)

    if len(digitos) != 11:
        return False
    if digitos == digitos[0] * 11:
        return False

    primeiro_digito = _calcular_digito(digitos[:9])
    segundo_digito = _calcular_digito(digitos[:10])

    return digitos[9] == str(primeiro_digito) and digitos[10] == str(segundo_digito)


if __name__ == "__main__":
    exemplos = ["529.982.247-25", "111.111.111-11", "123.456.789-00"]
    for exemplo in exemplos:
        print(f"{exemplo}: {'valido' if validar_cpf(exemplo) else 'invalido'}")
