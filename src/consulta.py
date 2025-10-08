import datetime

# --- Definição do TAD Principal (Consulta) --- 
# Classe que representa uma consulta médica.

class Consulta:
    """
    Classe que representa o TAD de uma consulta médica.
    """
    def __init__(self, paciente, medico, data_hora, prioridade):
        self.paciente = paciente
        self.medico = medico
        self.data_hora = data_hora
        self.prioridade = prioridade

    def __repr__(self):
        """
        Representação em string do objeto Consulta.
        """
        return (f"Consulta(Paciente: {self.paciente}, Médico: {self.medico}, "
                f"Data: {self.data_hora.strftime('%d/%m/%Y %H:%M')}, "
                f"Prioridade: {self.prioridade})")