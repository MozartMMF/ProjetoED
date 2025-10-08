from collections import deque
from consulta import Consulta  

class GerenciadorConsultas:
    """
    Classe que gerencia as operações de consultas e a fila de espera.
    """
    def __init__(self):
        self.consultas_agendadas = []
        self.fila_de_espera = deque()

    def adicionar_consulta(self, paciente, medico, data_hora, prioridade):
        nova_consulta = Consulta(paciente, medico, data_hora, prioridade)
        self.consultas_agendadas.append(nova_consulta)
        print(f"\nConsulta para {paciente} agendada com sucesso!")

    def adicionar_paciente_fila_espera(self, paciente):
        self.fila_de_espera.append(paciente)
        print(f"\n{paciente} foi adicionado(a) à fila de espera.")

    def chamar_proximo_da_fila(self):
        if self.fila_de_espera:
            paciente_chamado = self.fila_de_espera.popleft()
            print(f"\nChamando próximo da fila: {paciente_chamado}")
            return paciente_chamado
        else:
            print("\nFila de espera está vazia.")
            return None
            
    def ordenar_consultas_por_data(self):
        # O código do Merge Sort
        if len(self.consultas_agendadas) > 1:
            meio = len(self.consultas_agendadas) // 2
            metade_esquerda = self.consultas_agendadas[:meio]
            metade_direita = self.consultas_agendadas[meio:]

            gerenciador_esq = GerenciadorConsultas()
            gerenciador_esq.consultas_agendadas = metade_esquerda
            gerenciador_esq.ordenar_consultas_por_data()

            gerenciador_dir = GerenciadorConsultas()
            gerenciador_dir.consultas_agendadas = metade_direita
            gerenciador_dir.ordenar_consultas_por_data()

            i = j = k = 0
            while i < len(gerenciador_esq.consultas_agendadas) and j < len(gerenciador_dir.consultas_agendadas):
                if gerenciador_esq.consultas_agendadas[i].data_hora < gerenciador_dir.consultas_agendadas[j].data_hora:
                    self.consultas_agendadas[k] = gerenciador_esq.consultas_agendadas[i]
                    i += 1
                else:
                    self.consultas_agendadas[k] = gerenciador_dir.consultas_agendadas[j]
                    j += 1
                k += 1

            while i < len(gerenciador_esq.consultas_agendadas):
                self.consultas_agendadas[k] = gerenciador_esq.consultas_agendadas[i]
                i += 1
                k += 1

            while j < len(gerenciador_dir.consultas_agendadas):
                self.consultas_agendadas[k] = gerenciador_dir.consultas_agendadas[j]
                j += 1
                k += 1

    def mostrar_consultas(self):
        if not self.consultas_agendadas:
            print("\nNenhuma consulta agendada.")
            return
        print("\n--- Agenda de Consultas ---")
        for consulta in self.consultas_agendadas:
            print(consulta)

    def mostrar_fila_espera(self):
        if not self.fila_de_espera:
            print("\nFila de espera vazia.")
            return
        print("\n--- Fila de Espera ---")
        for i, paciente in enumerate(self.fila_de_espera):
            print(f"{i+1}. {paciente}")