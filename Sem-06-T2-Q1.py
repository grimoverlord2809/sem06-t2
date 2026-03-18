# Você sabia que os computadores amam contar coisas? Eles são como pequenos nerds! 
# Vamos fazer um contador de letras. 
# Peça ao usuário para digitar uma frase qualquer e, 
# em seguida, imprima o número de caracteres
# nessa frase sem considerar espaços em branco no início ou final da frase digitada.

def contar_letras(frase):
    frase_sem_espacos = frase.strip()
    numero_de_letras = len(frase_sem_espacos)
    return numero_de_letras

def main():
    frase = input("Digite uma frase: ")
    resultado = contar_letras(frase)
    print(resultado)    
    
if __name__ == "__main__":
    main()