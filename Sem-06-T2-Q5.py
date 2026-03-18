# Você sabia que os pinguins usam jaquetas devido ao frio na Antártida? Vamos ajudá-los a converter temperaturas! Escreva um programa que leia uma temperatura em Celsius e mostre o resultado em Fahrenheit. Lembre-se:

# Fahrenheit = (Celsius x (9 / 5)) + 32
# funcao entrada de dados 
def celcius():
    c = float(input("Digite a temperatura em Celsius: "))
    return c

# funcao conversao de temperatura de Celsius para Fahrenheit usando a formula dada
def fahrenheit(c):
    f = (c * (9 / 5)) + 32
    return f

# funcao principal para chamar as funcoes de entrada de dados e conversao de temperatura, e imprimir o resultado
def main():
    c = celcius()
    f = fahrenheit(c)
    print(f"A temperatura em Fahrenheit é: {f:.2f}")

# chamada da funcao principal    
if __name__ == "__main__":    
    main()