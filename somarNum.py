numeros = []

def acharMediaValor():
    media = sum(numeros) / len(numeros)
    return media

for i in range(10):
    num = int(input(f'Insira um número({i+1}): '))
    numeros.append(num)

print(f'\nSoma: {sum(numeros)}\nMédia: {acharMediaValor()}\nMaior valor: {max(numeros)}\nMenor valor: {min(numeros)}')