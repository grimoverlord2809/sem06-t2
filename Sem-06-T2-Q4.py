# Um alienígena chamado Zob precisa de ajuda para converter anos terrestres em anos espaciais! Sabendo que 1 ano terrestre equivale a meio ano espacial, calcule e imprima uma idade inserida pelo usuário em anos espaciais.

#entrada de dados
def anos_terrestres():
    anos = int(input("Digite a idade em anos terrestres: "))
    return anos

#conversao de anos terrestres para anos espaciais inteiros pela divisao real
def anos_espaciais(anos):
    anos_espaciais = anos // 2
    return anos_espaciais

#funcao principal
def main():
    anos = anos_terrestres()
    anos_espaciais_resultado = anos_espaciais(anos)
    print(f"A idade em anos espaciais é: {anos_espaciais_resultado}")
    
#chamada da funcao principal
if __name__ == "__main__":
    main()