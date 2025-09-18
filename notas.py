# Lista criada
notas = []
quantidade = int(input("Quantas notas você deseja inserir? "))

for i in range(quantidade):
    nota = float(input(f"Digite a nota {i+1}: "))
    notas.append(nota)

# Verificação de nenhuma nota inserida
if len(notas) == 0:
    print("Nenhuma nota foi inserida.")
else:
    # Cálculo da média
    media = sum(notas) / len(notas)

    # Verificação de aprovação
    print(f"A média das notas é {media:.2f}")
    if media >= 7:
        print("O aluno está aprovado.")
    else:
        print("O aluno está reprovado.")