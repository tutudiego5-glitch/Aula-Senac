# frase = 'Programador de Sistemas'
# print(frase[:11])
# print(frase[15:])
# print(frase)
# frase2 = frase[:11]
# print(f'o conteúdo da frase 2 é: {frase2}')
# print(len(frase))
# print(frase.count('a'))
# print(frase.find('Sistemas'))
# nome = input('Digite seu nome:')
# print(f'SEU NOME TEM{len(nome)} caracteres')
# print(f'total de espaços: {nome.count(' ')}')
# print(f'Seu nome tem:{len(nome)-nome.count(' ')} letras')
# print(nome.upper())
# print(nome.lower())
# print(nome.capitalize())
# print(nome.title( ))
# print(frase.replace('Sistemas','Jogos'))
# frase2 = frase.split(' ')
# print(frase2)
# frase3 = '-'.join(frase2)
# print(frase3) 

#tuplas
nomes = ('Ana', 'Maria', 'João', 'Pedro')
print(f'O primeiro cliente cadastrado foi: {nomes[0]}')
print(f'O segundo cliente cadastrado foi: {nomes[1]}')
print(f'O terceiro cliente cadastrado foi: {nomes[2]}')
print(f'O quarto cliente cadastrado foi: {nomes[3]}')

for contador,nome in enumerate(nomes):
    print(f'O {contador+1}° cliente cadastrado foi: {nome}')