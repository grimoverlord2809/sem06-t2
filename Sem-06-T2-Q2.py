# Nem sempre as transações financeiras resultam em números inteiros. Vamos usar o round() para resolver isso! Peça ao usuário para inserir uma quantidade de dinheiro. Em seguida, arredonde esse valor para o número inteiro mais próximo e imprima o resultado.

# entrada de dados
#funcao para ler o valor do usuario e retornar o valor como float
def entrada_dados():
    valor = float(input(" Digite uma quantidade de dinheiro: "))
    return valor

# funcao arredondar o valor para o inteiro mais proximo usando a funcao round() do python
def arredondar(valor): 
    arredondado = round(valor)
    return arredondado

# funcao principal para chamar as funcoes de entrada de dados e arredondar o valor, e imprimir o resultado
def main():
    valor = entrada_dados()
    resultado = arredondar(valor)
    print(f" O valor arredondado é: {resultado}")
    
if __name__ == "__main__":
    main()