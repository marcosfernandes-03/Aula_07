#i = int(input('quer contar a partir de quanto?:'))
#f = int(input('contar até quanto?:'))


#while i < f:
    #print(f'{i+1} olá mundo!')
    #i += 1
    #i = i + 1

#print('saiu do loop')
#print(f'o valor de "n" é {i}')

# soma = 0.0
# continuar = 'S'

# while continuar == 'S':
#     numero = float(input('informe o número:'))
#     soma = soma + numero

#     continuar = input("quer continuar? (S/N)")[0].upper()
#     print(f'você escolheu {continuar}')

#     print(f'o resultado da soma é {soma}')

# notas = []
# continuar = 'S'

# while continuar.upper() == 'S':
#     nota = float(input('informe a nota:'))
#     notas.append(nota)

#     continuar = input('quer continuar?')

# media = sum(notas) / len(notas)
# print(f'\nNotas digitadas {notas}')
# print(f'A média foi {media}')

pessoas = []
continuar = 'S'

while continuar.upper() == 'S':
    nome = input('digite o nome')
    idade = int(input(f'informe a idade de {nome}'))

    pessoa = {
        'Nome': nome,
        'Idade': idade
    }

    pessoas.append(pessoa)

    continuar = input('quer continuar? [S/N]')[0]

print('\nPessoas Cadastradas')
print(pessoas)

for p in pessoas:
    print(f'Nome: {p["Nome"]}, Idade: {p["Idade"]}')