# Você foi ao mercado mágico e, ao comprar 3 maçãs e 2 bananas, o caixa precisa da sua ajuda para calcular o total! Leia o preço de uma maçã e o preço de uma banana, calcule e imprima o total da sua compra.
# Dica: O total da compra é calculado como (3 * preço da maçã) + (2 * preço da banana).

# funcao para ler o preço da maca e retornar o valor como float
def preco_maca():
    preco = float(input(" Digite o preço da maçã: "))
    return preco
def preco_banana():
    preco = float(input(" Digite o preço da banana: "))
    return preco

# funcao para calcular o total da compra usando os preços da maca e da banana
def total_compra(preco_maca, preco_banana):
    # O total da compra é calculado multiplicando o preço da maçã por 3 e o preço da banana por 2, e somando os resultados.
    total = 3 * preco_maca + 2 * preco_banana
    return total

# funcao principal para chamar as funcoes de preco da maca e da banana, calcular o total da compra e imprimir o resultado
def main():
    preco_maca_valor = preco_maca()
    preco_banana_valor = preco_banana()
    # O total da compra é calculado usando a funcao total_compra, passando os preços da maca e da banana como argumentos.
    total = total_compra(preco_maca_valor, preco_banana_valor)
# O total da compra é formatado para mostrar 2 casas decimais usando :.2f no f-string.
    print(f"O total da compra é: {total:.2f}")
if __name__ == "__main__":
    main()
    