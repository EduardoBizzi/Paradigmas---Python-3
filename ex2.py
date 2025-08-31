n = int(input("Quantos alunos deseja cadastrar? "))
alunos = []         
matriculas = set()   

for i in range(n):
    aluno = {}
    aluno["nome"] = input("Nome: ")
    aluno["matrícula"] = input("Matrícula: ")
    aluno["nota"] = float(input("Nota final: "))
    
    if aluno["matrícula"] not in matriculas:
        alunos.append(aluno)
        matriculas.add(aluno["matrícula"])

print("\n=== Lista de alunos (sem duplicatas) ===")
for a in alunos:
    print(f"Nome: {a['nome']}, Matrícula: {a['matrícula']}, Nota: {a['nota']}")
