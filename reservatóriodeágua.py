from colorama import Fore, Style, init

# Inicializa o colorama para garantir compatibilidade com diferentes SOs
init(autoreset=True)

def monitorar_reservatorio():
    # Lista contendo as situações do reservatório
    niveis_situacao = [
        "Nível 1: Muito baixo (crítico)",
        "Nível 2: Baixo",
        "Nível 3: Médio",
        "Nível 4: Alto",
        "Nível 5: Muito alto (alerta)"
    ]

    def obter_cor(nivel_index):
        """Retorna a cor do Colorama baseada no índice do nível (0 a 4)."""
        cores = {
            0: Fore.RED,      # Nível 1
            1: Fore.YELLOW,   # Nível 2
            2: Fore.GREEN,    # Nível 3
            3: Fore.CYAN,     # Nível 4
            4: Fore.BLUE      # Nível 5
        }
        return cores.get(nivel_index, Fore.WHITE)

    print("=== SISTEMA DE MONITORAMENTO DE RESERVATÓRIO ===\n")

    # Simulação da leitura de cada nível
    for i, mensagem in enumerate(niveis_situacao):
        cor = obter_cor(i)
        print(f"{cor}{mensagem}")

    print(f"\n{Style.BRIGHT}Monitoramento finalizado. Estilos resetados.")

if __name__ == "__main__":
    monitorar_reservatorio()
