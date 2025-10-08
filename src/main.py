import datetime
from gerenciador import GerenciadorConsultas 

def main_menu():
    """
    Função principal que executa o menu interativo do sistema.
    """
    meu_consultorio = GerenciadorConsultas()
    
    # Adicionando dados iniciais para demonstração
    meu_consultorio.adicionar_consulta("Mozart Mendes", "Dr. João", datetime.datetime(2025, 10, 9, 11, 0), 1)
    meu_consultorio.adicionar_consulta("Alex Poatan", "Dra. Maria", datetime.datetime(2025, 10, 9, 9, 30), 2)

    # Menu interativo
    while True:
        print("\n" + "="*30)
        print("  Sistema de Gestão de Consultas")
        print("="*30)
        print("1. Agendar nova consulta")
        print("2. Mostrar agenda de consultas (ordenada)")
        print("3. Adicionar paciente à fila de espera")
        print("4. Mostrar fila de espera")
        print("5. Chamar próximo paciente da fila")
        print("0. Sair do sistema")
        print("="*30)

        escolha = input("Digite a sua escolha: ")

        if escolha == '1':
            paciente = input("Nome do paciente: ")
            medico = input("Nome do médico: ")
            while True:
                try:
                    data_str = input("Data e hora (DD/MM/AAAA HH:MM): ")
                    data_hora = datetime.datetime.strptime(data_str, "%d/%m/%Y %H:%M")
                    break
                except ValueError:
                    print("Formato de data inválido! Use DD/MM/AAAA HH:MM.")
            while True:
                try:
                    prioridade = int(input("Prioridade (1-Normal, 2-Urgente): "))
                    break
                except ValueError:
                    print("Prioridade inválida! Digite um número.")
            
            meu_consultorio.adicionar_consulta(paciente, medico, data_hora, prioridade)

        elif escolha == '2':
            meu_consultorio.ordenar_consultas_por_data()
            meu_consultorio.mostrar_consultas()

        elif escolha == '3':
            paciente = input("Nome do paciente para a fila de espera: ")
            meu_consultorio.adicionar_paciente_fila_espera(paciente)

        elif escolha == '4':
            meu_consultorio.mostrar_fila_espera()
        
        elif escolha == '5':
            meu_consultorio.chamar_proximo_da_fila()

        elif escolha == '0':
            print("\nSaindo do sistema. Até logo!")
            break
        
        else:
            print("\nOpção inválida. Por favor, tente novamente.")
        
        input("\nPressione Enter para continuar...")


# Ponto de Entrada da Aplicação
if __name__ == "__main__":
    main_menu()