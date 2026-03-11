def fibonacci(posicao):
    a = 1
    b = 1

    if posicao == 0 or posicao == 1:
        return 1

    for i in range(2, posicao + 1):
        a, b = b, a + b

    return b

while True:
    print("\nSistema de Sequência Fibonacci")
    print("Digite a posição da sequência (ou 's' para sair): ")
    entrada = input()

    if entrada.lower() == 's':
        print("Saindo do programa...")
        break

    try:
        posicao = int(entrada)
        if posicao < 0:
            print("Por favor, digite um número positivo.")
            continue
        resultado = fibonacci(posicao)
        print("O número na posição", posicao, "é:", resultado)
    except ValueError:
        print("Entrada inválida. Digite um número ou 's' para sair.")