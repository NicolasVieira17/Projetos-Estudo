while True:
    x = float(input("Digite o primeiro número : "))
    y = float(input("Digite o segundo número : "))
    z = input("Digite a operação desejada (+, -, *, /): ")
    if z not in ['+', '-', '*', '/']:
        print("Operação inválida. Por favor, escolha entre +, -, *, /.")
        continue
    if z == '+':
     resultado = x + y
    elif z == '-':
     resultado = x - y
    elif z == '*':
     resultado = x * y
    elif z == '/':
     if y == 0:
        print("Erro: Divisão por zero não é permitida.")
        continue
     else:
        resultado = x / y

    print("O resultado da operação é:", resultado)
    continuar = input("Deseja realizar outra operação? (s/n): ")
    if continuar.lower() != 's':
        print("Encerrando a calculadora...")
        break
