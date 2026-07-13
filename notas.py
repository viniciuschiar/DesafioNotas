alunos = [
    {"nome": "Ana", "nota": 8.5},
    {"nome": "Bruno", "nota": 5.5},
    {"nome": "Carlos", "nota": 9.0},
    {"nome": "Diana", "nota": 6.5},
    {"nome": "Eduardo", "nota": 7.0}
    {"nome": "Fernanda", "nota": 8.0},
    {"nome": "Gabriel", "nota": 7.5},
    {"nome": "Helena", "nota": 5.0}
]

notas = []

for aluno in alunos:
    notas.append(aluno["nota"])

media = sum(notas) / len(notas)

maior_nota = max(notas)

aprovados = []

for aluno in alunos:
    if aluno["nota"] >= 7.0:
        aprovados.append(aluno["nome"])

print("RELATÓRIO DA TURMA")
print(f"Média da turma: {media:.2f}")
print(f"Maior nota: {maior_nota}")
print("Alunos aprovados:")

for aluno in aprovados:
    print(f"- {aluno}")