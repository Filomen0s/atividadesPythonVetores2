nomes = []
        
qntNomes = int(input('Quantos nomes você quer inserir?: '))

for i in range(qntNomes):
    nome = input(f'Insira um nome({i+1}): ')
    nomes.append(nome)

def listaReversa():
    nomes.reverse()
    return nomes

print(f'\nLista ordenada: {nomes}\nLista reversa: {listaReversa()}\nQuantidades de nomes: {qntNomes}')