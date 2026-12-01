class Turma:
    def __init__(self, nome_turma):
        self.nome_turma = nome_turma
        self.alunos = []
        self.notas = []

    def Adicionar_aluno(self, nome, nota):
        self.alunos.append(nome)
        self.notas.append(nota)

    def Media_turma(self):
        if len(self.notas) == 0:
            return 0
        return sum(self.notas) / len(self.notas)

    def Melhor_aluno(self):
        if len(self.alunos) == 0:
            return None
        maior_nota = max(self.notas)
        indice = self.notas.index(maior_nota)
        return self.alunos[indice]

    def Exibir_turma(self):
        print(f"--- Turma: {self.nome_turma} ---")
        for i in range(len(self.alunos)):
            print(f"Aluno: {self.alunos[i]} | Nota: {self.notas[i]}")

# Exemplo de uso para testar o código:
turma1 = Turma("1º Ano A")
turma1.Adicionar_aluno("Ana", 8.5)
turma1.Adicionar_aluno("Bruno", 9.2)
turma1.Adicionar_aluno("Carla", 7.8)

turma1.Exibir_turma()
print(f"Média da turma: {turma1.Media_turma():.2f}")
print(f"Melhor aluno(a): {turma1.Melhor_aluno()}")