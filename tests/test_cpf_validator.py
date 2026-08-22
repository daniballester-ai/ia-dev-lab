"""Tests for CPF validation module."""

import unittest
from src.cpf_validator import validar_cpf, normalizar_cpf


class TestNormalizarCPF(unittest.TestCase):
    """Tests for the normalizar_cpf function."""

    def test_normalizar_cpf_com_pontuacao(self) -> None:
        """Normaliza CPF com pontuação corretamente."""
        self.assertEqual(normalizar_cpf("529.982.247-25"), "52998224725")

    def test_normalizar_cpf_sem_pontuacao(self) -> None:
        """Normaliza CPF sem pontuação corretamente."""
        self.assertEqual(normalizar_cpf("52998224725"), "52998224725")

    def test_normalizar_cpf_com_espacos(self) -> None:
        """Normaliza CPF com espaços corretamente."""
        self.assertEqual(normalizar_cpf("529 982 247 25"), "52998224725")


class TestValidarCpf(unittest.TestCase):
    """Tests for the validar_cpf function."""

    def test_validar_cpf_valido_com_pontuacao(self) -> None:
        """Valida CPF válido com pontuação."""
        # arrange
        cpf = "529.982.247-25"
        # act
        resultado = validar_cpf(cpf)
        # assert
        self.assertTrue(resultado)

    def test_validar_cpf_valido_sem_pontuacao(self) -> None:
        """Valida CPF válido sem pontuação."""
        self.assertTrue(validar_cpf("52998224725"))

    def test_validar_cpf_digito_verificador_invalido(self) -> None:
        """Rejeita CPF com dígito verificador inválido."""
        # arrange
        cpf = "123.456.789-00"
        # act
        resultado = validar_cpf(cpf)
        # assert
        self.assertFalse(resultado)

    def test_validar_cpf_digito_verificador_invalido_segundo(self) -> None:
        """Rejeita CPF com segundo dígito verificador inválido."""
        self.assertFalse(validar_cpf("529.982.247-26"))

    def test_validar_cpf_todos_digitos_iguais(self) -> None:
        """Rejeita CPF com todos os dígitos iguais."""
        self.assertFalse(validar_cpf("111.111.111-11"))

    def test_validar_cpf_todos_digitos_iguais_zeros(self) -> None:
        """Rejeita CPF com todos zeros."""
        self.assertFalse(validar_cpf("000.000.000-00"))

    def test_validar_cpf_todos_digitos_iguais_noves(self) -> None:
        """Rejeita CPF com todos noves."""
        self.assertFalse(validar_cpf("999.999.999-99"))

    def test_validar_cpf_tamanho_invalido_curto(self) -> None:
        """Rejeita CPF com tamanho inferior a 11 dígitos."""
        self.assertFalse(validar_cpf("123.456.789"))

    def test_validar_cpf_tamanho_invalido_muito_curto(self) -> None:
        """Rejeita CPF muito curto."""
        self.assertFalse(validar_cpf("123"))

    def test_validar_cpf_tamanho_invalido_longo(self) -> None:
        """Rejeita CPF com tamanho superior a 11 dígitos."""
        self.assertFalse(validar_cpf("529.982.247-251"))

    def test_validar_cpf_string_vazia(self) -> None:
        """Rejeita CPF vazio."""
        self.assertFalse(validar_cpf(""))

    def test_validar_cpf_com_letras(self) -> None:
        """Rejeita CPF contendo letras."""
        self.assertFalse(validar_cpf("529.982.24A-25"))

    def test_validar_cpf_outro_valido(self) -> None:
        """Valida outro CPF válido conhecido."""
        self.assertTrue(validar_cpf("111.444.777-35"))


if __name__ == "__main__":
    unittest.main()
