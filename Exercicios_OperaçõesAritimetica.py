#EXERCICIOS DE OPERAÇÃO ARITIMETICA

# EX1
# Calcule o total de alunos em duas turmas:
# uma com 28 alunos e outra com 32.

print("\n\n")
print("======== EXERCICIO 1 ========")
print("\n\n")

turma1 = 28
turma2 = 32
total = turma1 + turma2
print("Turma 1: ", turma1)
print("Turma 2: ", turma2)
print("Total: ", total)

# EX2
# Um pacote de dados tem 500MB.
# Após baixar 150MB, quanto resta?

print("\n\n")
print("======== EXERCICIO 2 ========")
print("\n\n")

TotalDeMb = 500
MbGasto = 150
Restante = TotalDeMb - MbGasto
print("Valor Total de MB: ", TotalDeMb)
print("MB baixado: ", MbGasto)
print("Restante: ", Restante)

# EX3
# Uma caixa contém 24 ovos.
# Quantos ovos existem em 8 caixas?

print("\n\n")
print("======== EXERCICIO 3 ========")
print("\n\n")

TotaldeUmaCaixa = 24
QtCaixas = 8
total = TotaldeUmaCaixa * QtCaixas
print("Total de Ovos em uma caixa: ", TotaldeUmaCaixa)
print("Quantidade de Caixas: ", QtCaixas)
print("Total: ", total)

# EX4
# Divida 10 litros de suco igualmente
# entre 3 pessoas e mostre o resultado.

print("\n\n")
print("======== EXERCICIO 4 ========")
print("\n\n")

TotaldeL = 10
QtPessoas = 3
totalParaCada = (TotaldeL / QtPessoas)
print("Total de Litros de suco: ", TotaldeL)
print("Quantidade de Pessoas: ", QtPessoas)
print("Quantidade de suco para cada pessoa: ", totalParaCada)

# EX5
# Use divisão inteira para descobrir
# quantas pessoas recebem 3 litros inteiros
# dos 10 litros disponíveis.

print("\n\n")
print("======== EXERCICIO 5 ========")
print("\n\n")

TotaldeL = 10
QtPessoas = 3
totalParaCada = int(TotaldeL / QtPessoas)
print("Total de Litros de suco: ", TotaldeL)
print("Quantidade de Pessoas: ", QtPessoas)
print("Quantidade de suco para cada pessoa: ", totalParaCada)

# EX6
# Calcule o resto da divisão de 10 por 3.

print("\n\n")
print("======== EXERCICIO 6 ========")
print("\n\n")

TotaldeL = 10
QtPessoas = 3
totalParaCada = TotaldeL % QtPessoas
print("Total de Litros de suco: ", TotaldeL)
print("Quantidade de Caixas: ", QtPessoas)
print("Quantidade de suco para cada pessoa: ", totalParaCada)

# EX7
# Calcule 2 elevado à potência 8.

print("\n\n")
print("======== EXERCICIO 7 ========")
print("\n\n")

ResultadoEX7 = 2 ** 8

print("2 elevado a potencia 8 = ", ResultadoEX7)

# EX8
# Calcule a raiz quadrada de 81
# usando exponenciação.

print("\n\n")
print("======== EXERCICIO 8 ========")
print("\n\n")

ResultadoEX8 = 81 ** (1/2)

print("Raiz de 81 = ", ResultadoEX8)

# EX9
# Calcule a expressão:
# (10 + 5) * 2 - 8 / 4

print("\n\n")
print("======== EXERCICIO 9 ========")
print("\n\n")

resultadoEX9 = (10 + 5) * 2 - 8 / 4
print("(10 + 5) * 2 - 8 / 4 = ", resultadoEX9)

# EX10
# Mostre o resultado da divisão de -7 por 2
# usando divisão inteira e o operador de resto.

print("\n\n")
print("======== EXERCICIO 10 ========")
print("\n\n")

resultadoEX10 = -7 // 2
resto = -7 % 2
print("-7 divido por 2: ", resultadoEX10)
print("Resto: ", resto)
