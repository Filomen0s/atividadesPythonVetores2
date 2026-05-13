numeros = []

while True:
    escolha = input('\nDeseja:\nAdicionar um número(1)\nRemover um número(2)\nBuscar pisoção(3)\nSair(0)\n')
    while escolha != '0' and escolha != '1' and escolha != '2' and escolha != '3':
        escolha = input('\nInsira um valor válido!(1/2/3/0): ')
    if escolha == '0':
        break
    elif escolha == '1':
        addNumero = float(input('\nQual número você deseja adicionar?: '))
        if addNumero in numeros:
            print('\nEste número já está na lista!')
        else:
            numeros.append(addNumero)
            print('\nNúmero adicionado!')
    elif escolha == '2':
        rmvNumero = float(input('\nQual número você deseja remover?: '))
        if rmvNumero not in numeros:
            print('\nEste número não existe na lista!')
        else:
            numeros.remove(rmvNumero)
            print('\nNÚMERO REMOVIDO')
    elif escolha == '3':
        acharPosNumero = float(input('\nQual número você deseja encontrar a casa?: '))
        if acharPosNumero not in numeros:
            print('\nEste número não está na lista!')
        else:
            print(f'O número: {acharPosNumero} está localizado na casa: {numeros.index(acharPosNumero)}!')
