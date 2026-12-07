import random
import time
import os

# Lista inicial de frases
frases = [
    "O desenvolvimento constante de novas tecnologias transforma profundamente a maneira como as pessoas trabalham e se comunicam todos os dias.",
    "Manter uma postura correta diante do computador evita dores nas costas e aumenta bastante a sua produtividade durante longas jornadas.",
    "A leitura diária de bons livros estimula a criatividade, amplia o vocabulário e melhora significativamente a nossa capacidade de concentração.",
    "Viajar para lugares desconhecidos permite conhecer culturas diferentes, experimentar pratos típicos e criar memórias inesquecíveis ao lado de grandes amigos.",
    "Praticar exercícios físicos regularmente fortalece o sistema imunológico, reduz o estresse acumulado e garante muito mais energia para enfrentar desafios."
]

def limpar_tela():
    """Limpa a tela do terminal (funciona no Windows, Mac e Linux)"""
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_menu():
    """Exibe o menu inicial e retorna a escolha do usuário"""
    print("=" * 60)
    print("          TESTE DE VELOCIDADE DE DIGITAÇÃO - PYTHON          ")
    print("=" * 60)
    print("1 - INICIAR")
    print("2 - COMO JOGAR")
    print("3 - ADICIONAR FRASES")
    print("4 - SAIR")
    print("=" * 60)
    return input("Escolha uma opção (1-4): ")

def como_jogar():
    """Exibe as instruções e a tabela de níveis"""
    limpar_tela()
    print("--- COMO JOGAR ---")
    print("1. O jogo sorteará uma frase aleatória.")
    print("2. Uma contagem regressiva de 5 segundos começará.")
    print("3. Quando a frase aparecer, digite-a exatamente como está na tela.")
    print("4. O tempo começará a contar assim que a frase for exibida.")
    print("5. Ao terminar, pressione ENTER para ver seu resultado.")
    print("6. A comparação diferencia maiúsculas, minúsculas e espaços.\n")
    
    print("--- TABELA DE COMPARAÇÃO POR NÍVEL DE EXPERIÊNCIA ---")
    print(f"{'Nível do Usuário':<20} | {'Velocidade (PPM)':<15} | {'Características Principais'}")
    print("-" * 80)
    print(f"{'Iniciante':<20} | {'20 a 30 PPM':<15} | Usa poucos dedos, olha com frequência para o teclado.")
    print(f"{'Médio':<20} | {'40 a 50 PPM':<15} | Média global de adultos. Olha pouco para o teclado.")
    print(f"{'Avançado':<20} | {'70 a 100+ PPM':<15} | Domina a digitação, precisão acima de 95%.\n")
    
    input("Pressione ENTER para voltar ao menu principal...")

def adicionar_frase():
    """Permite ao usuário adicionar uma nova frase à lista"""
    limpar_tela()
    print("--- ADICIONAR NOVA FRASE ---")
    print("A frase deve ter pelo menos 20 palavras para ser válida.\n")
    
    nova_frase = input("Digite a nova frase:\n").strip()
    qtd_palavras = len(nova_frase.split())
    
    if qtd_palavras >= 20:
        frases.append(nova_frase)
        print(f"\nSucesso! Frase adicionada. (Total de {qtd_palavras} palavras).")
    else:
        print(f"\nErro: A frase possui apenas {qtd_palavras} palavras. O mínimo é 20.")
        
    input("\nPressione ENTER para voltar ao menu principal...")

def iniciar_teste():
    """Executa a lógica principal do jogo"""
    limpar_tela()
    print("Preparando o teste...\n")
    
    # Escolhe uma frase aleatória
    frase_original = random.choice(frases)
    
    # Contagem regressiva de 5 segundos
    for i in range(5, 0, -1):
        print(f"Começando em {i}...")
        time.sleep(1)
    
    limpar_tela()
    print("--- DIGITE A FRASE ABAIXO ---")
    print(f"\n{frase_original}\n")
    print("-" * 60)
    
    # Inicia o cronômetro
    tempo_inicio = time.time()
    
    # Captura a digitação do usuário (o input encerra quando aperta ENTER)
    frase_digitada = input("Sua vez (pressione ENTER ao terminar):\n")
    
    # Para o cronômetro
    tempo_fim = time.time()
    tempo_total_segundos = tempo_fim - tempo_inicio
    tempo_total_ms = int(tempo_total_segundos * 1000)
    
    # Evita divisão por zero se o usuário der enter instantaneamente
    if tempo_total_segundos <= 0.1:
        tempo_total_segundos = 0.1 

    # Cálculo de Precisão (comparação letra por letra)
    acertos = 0
    # Compara apenas até o tamanho da menor string para evitar erros de índice
    for i in range(min(len(frase_original), len(frase_digitada))):
        if frase_original[i] == frase_digitada[i]:
            acertos += 1
            
    # A precisão é baseada no total de caracteres da frase original
    precisao = (acertos / len(frase_original)) * 100

    # Cálculo de PPM (Palavras Por Minuto)
    # Fórmula padrão: (Total de caracteres digitados / 5) / (tempo em minutos)
    # 5 é a média de caracteres por palavra na língua portuguesa
    tempo_minutos = tempo_total_segundos / 60
    ppm = (len(frase_digitada) / 5) / tempo_minutos
    
    # Definição do Nível com base na tabela
    if ppm >= 70:
        nivel = "Avançado"
    elif ppm >= 40:
        nivel = "Médio (Intermediário)"
    elif ppm >= 20:
        nivel = "Iniciante"
    else:
        nivel = "Abaixo do Iniciante (Muito Lento)"

    # Exibição dos resultados
    print("\n" + "=" * 60)
    print("                  RESULTADO DO TESTE                  ")
    print("=" * 60)
    print(f"Precisão:          {precisao:.2f}%")
    print(f"Tempo total:       {tempo_total_ms} ms")
    print(f"Velocidade (PPM):  {ppm:.1f} PPM (Palavras por Minuto)")
    print(f"Nível:             {nivel}")
    print("=" * 60)
    
    input("\nPressione ENTER para voltar ao menu principal...")

def main():
    """Função principal que mantém o jogo rodando"""
    while True:
        limpar_tela()
        opcao = mostrar_menu()
        
        if opcao == '1':
            iniciar_teste()
        elif opcao == '2':
            como_jogar()
        elif opcao == '3':
            adicionar_frase()
        elif opcao == '4':
            print("\nObrigado por jogar! Até a próxima.")
            break
        else:
            print("\nOpção inválida. Tente novamente.")
            time.sleep(1.5)

# Ponto de entrada do programa
if __name__ == "__main__":
    main()