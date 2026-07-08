alunos = {
    "Ana": 8.5,
    "Bruno": 6.0,
    "Carlos": 9.2,
    "Daniela": 7.5,
    "Eduardo": 5.8
}

notas = list(alunos.values())

media = sum(notas) / len(notas)

maior_nota = max(notas)

aprovados = []

for aluno, nota in alunos.items():
    if nota >= 7.0:
        aprovados.append(aluno)

print("=== RELATÓRIO DA TURMA ===")
print(f"Média da turma: {media:.2f}")
print(f"Maior nota: {maior_nota}")
print("Alunos aprovados:")

for aluno in aprovados:
    print(f"- {aluno}")