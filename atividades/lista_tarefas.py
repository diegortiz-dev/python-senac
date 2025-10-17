class Tarefa:
    def __init__(self, descricao: str):
        self.descricao = descricao
        self.concluida = False

    def concluir(self):
        self.concluida = True

    def __str__(self):
        status = "Concluída" if self.concluida else "Pendente"
        return f"{self.descricao} - [{status}]"


class ListaTarefas:
    def __init__(self, nome_lista: str):
        self.nome_lista = nome_lista
        self.tarefas = []

    def adicionar_tarefa(self, tarefa: Tarefa):
        self.tarefas.append(tarefa)

    def concluir_tarefa(self, descricao: str):
        for tarefa in self.tarefas:
            if tarefa.descricao == descricao:
                tarefa.concluir()
                break

    def listar_tarefas(self):
        for tarefa in self.tarefas:
            print(tarefa)

    def listar_pendentes(self):
        for tarefa in self.tarefas:
            if not tarefa.concluida:
                print(tarefa)

    def salvar_em_arquivo(self):
        with open(f"{self.nome_lista}.txt", "w", encoding="utf-8") as arquivo:
            arquivo.write(f"Lista: {self.nome_lista}\n\n")
            for tarefa in self.tarefas:
                arquivo.write(str(tarefa) + "\n")
