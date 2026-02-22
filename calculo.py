"""Calculadora simples de desconto.

Melhorias:
- Função reutilizável `calcular_desconto`
- Validação de entrada (interativa ou via argumentos)
- Suporte a taxa personalizada (porcentagem)
- Formatação adequada de moeda BRL
"""
from typing import Tuple
import argparse


def calcular_desconto(preco: float, taxa: float = 0.10) -> Tuple[float, float]:
	"""Retorna (desconto, preco_final) dado um preço e uma taxa (0.10 = 10%)."""
	desconto = preco * taxa
	preco_final = preco - desconto
	return desconto, preco_final


def normalize_number_string(s: str) -> str:
	"""Normaliza entradas numéricas em formatos comuns BR/EN para parsear como float.

	Exemplos aceitos:
	- 1234.56
	- 1.234,56
	- 1,234.56 (assume ponto decimal quando apenas ponto presente)
	- R$ 1.234,56
	"""
	s = s.replace('R$', '').replace('r$', '').strip()
	if not s:
		return s
	# Se existir tanto '.' quanto ',' assume-se que '.' é separador de milhares
	if '.' in s and ',' in s:
		s = s.replace('.', '').replace(',', '.')
	else:
		s = s.replace(',', '.')
	return s


def format_brl(valor: float) -> str:
	"""Formata um número como moeda BRL, ex: 1.234,56 -> R$ 1.234,56"""
	s = f"{valor:,.2f}"  # ex: 1,234.56
	s = s.replace(',', 'X').replace('.', ',').replace('X', '.')
	return f"R$ {s}"


def obter_preco_interativo(prompt: str = "Digite o preço do produto: ") -> float:
	while True:
		raw = input(prompt)
		norm = normalize_number_string(raw)
		try:
			preco = float(norm)
			if preco < 0:
				print("O preço deve ser um valor não-negativo.")
				continue
			return preco
		except ValueError:
			print("Entrada inválida. Exemplo válido: 49.90 ou 1.234,56")


def obter_taxa_interativa() -> float:
	"""Apresenta opções comuns de porcentagem e retorna a taxa como decimal (ex: 0.10)."""
	opcoes = [5, 10, 15, 20, 25, 30]
	while True:
		print("Escolha a taxa de desconto:")
		for i, val in enumerate(opcoes, start=1):
			print(f"{i}. {val}%")
		print(f"{len(opcoes) + 1}. Outra porcentagem (digitar)")
		choice = input(f"Opção (1-{len(opcoes)+1}): ")
		try:
			ci = int(choice)
		except ValueError:
			print("Opção inválida. Digite o número da opção.")
			continue
		if 1 <= ci <= len(opcoes):
			return opcoes[ci - 1] / 100.0
		if ci == len(opcoes) + 1:
			raw = input("Digite a porcentagem (ex: 12.5): ")
			raw = raw.replace('%', '').strip()
			try:
				val = float(raw.replace(',', '.'))
				if val < 0:
					print("A porcentagem deve ser não-negativa.")
					continue
				return val / 100.0
			except ValueError:
				print("Porcentagem inválida.")
				continue
		print("Opção inválida. Tente novamente.")


def main() -> None:
	parser = argparse.ArgumentParser(description="Calcula desconto sobre um preço.")
	parser.add_argument("--preco", "-p", type=str, help="Preço do produto (ex: 49.90 ou 1.234,56)")
	parser.add_argument("--taxa", "-t", type=float, default=None, help="Taxa de desconto em porcentagem (ex: 10). Se omitido, mostra opções interativas.")
	args = parser.parse_args()


	# Taxa: se fornecida via argumento, usa; caso contrário, pede interativamente
	if args.taxa is None:
		taxa = obter_taxa_interativa()
	else:
		taxa = args.taxa / 100.0

	if args.preco:
		norm = normalize_number_string(args.preco)
		try:
			preco = float(norm)
		except ValueError:
			print("Preço inválido nos argumentos. Entrando em modo interativo.")
			preco = obter_preco_interativo()
	else:
		preco = obter_preco_interativo()

	desconto, preco_final = calcular_desconto(preco, taxa)

	print(f"O valor do desconto é: {format_brl(desconto)}")
	print(f"O preço final do produto é: {format_brl(preco_final)}")


if __name__ == "__main__":
	main()
