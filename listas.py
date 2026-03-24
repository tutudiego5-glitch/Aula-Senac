'''listas = list() ou []
[] listas: são coleções de itens ordenadas por índice númerico.
Elas são mutáveis
Adicionar itens na lista:
lista.append('item') - adiciona o item no final da lista.
lista.insert(0:'item') - adiciona itens em posições diferentes na lista
Apagar itens da lista:
del.lista[3] - (apaga item pela numeração da lista)
lista.pop(3) - (apaga item pela numeração da lista ou apaga o último item).
lista.remove('item') (apaga pelo nome do item)
lista = list(range(4,11)) - criar listas com range
lista.sort() - colocar uma lista em ordem crescente
lista.sort(reverse=True) - colocar uma lista em ordem reversa '''

# numeros = [1,2,3,4]
# print(type(numeros))
# print(numeros)
# numeros.append(5)
# print(numeros)
# numeros.append(8)
# numeros.append(6)
# numeros.append(7)
# print(numeros)
# numeros.sort()
# print(numeros)
# numeros.sort(reverse=True)
# print(numeros) 

# nomes = ['Ana', 'João']
# nomes.append('José')
# nomes.append('Rita')
# print(nomes)

# pets = ['Thor', 'Lobinho']
# pets.append('Brutos')
# pets.append('Ralf')
# print(pets)
# pets.insert(0,'Rufos')
# print(pets)
# pets.insert(2, 'Costela')
# print(pets)
# pets.pop(1)
# print(pets)
# pets.remove('Costela')
# print(pets)

#Listas
comida = ['vatapá', 'carurú', 'tacacá']
preco = [25,00,15.00,25.00]
print(10*'*', 'Tabela de Preços',10*'*')
for prato in comida:
    print(f'Prato: {prato}')





# print(f'Prato: {comida[0]}')
# print(f'Prato: {comida[1]}')
# print(f'Prato: {comida[2]}')