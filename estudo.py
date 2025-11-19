# ESSA PARTE DO CÓDIGO FAZ A ADIÇÃO

print('Olá, seja bem-vindo!')
print('Primeiro iremos fazer a adição.')
numero1 = float(input('Digite o primeiro número:'))
numero2 = float(input('Digite o segundo número:'))

print(f'Agora vamos calcular a soma entre {numero1} e {numero2}')

while True:
    tecla =input('Aperte ENTER para continuar:')
    if tecla == '':
        break 
    else:
        print('Só aperte ENTER, nada mais!')

soma = numero1 + numero2 
print(f'A soma entre {numero1} e {numero2} é: {soma}')

# ESSA PARTE DO CÓDIGO FAZ A SUBTRAÇÃO

print ('Agora digite dois números que deseja fazer a subtração.')
n1 = float(input('Digite o primeiro número:'))
n2 = float(input('Digite o segundo número:'))

some = n1 - n2 
print(f'{n1} menos {n2} é: {some}')

# MULTILICAÇÃO ENTRE OS NÚMEROS

print('Chegou a vez da multiplicação!')
mult1 = float(input('Digite o primeiro número:'))
mult2 = float(input('Digite o segundo número:'))

while True:
    teclado =input('Aparte ENTER para continuar:')
    if teclado == '':
        break
    else:
        print('Só aperte ENTER, nada mais!')

somado = mult1 * mult2 
print(f'A multiplicação de {mult1} e {mult2} é: {somado}')

# AQUI IREMOS FAZER A DIVISÃO

print('A divisão chegou!')
numerodivisao1 =float(input('Digite o primeiro número:'))
numerodivisao2 = float(input('Digite o segundo número:'))

resultadodivisao = numerodivisao1 / numerodivisao2
print(f'O resultado da divisão entre {numerodivisao1} e {numerodivisao2} é: {resultadodivisao}')

