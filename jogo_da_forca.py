import random
from arte import stages
import os

VIDAS_INICIAIS = 6
NOME_ARQUIVO_PALAVRAS = "palavras.txt"

def limpar_tela():
    """Limpa o console para melhorar a legibilidade."""
    os.system('cls' if os.name == 'nt' else 'clear')

def carregar_palavras(nome_arquivo: str) -> list:
    """Carrega a lista de palavras de um arquivo de texto."""
    try:
        with open(nome_arquivo, "r", encoding="utf-8") as f:
            palavras = [linha.strip().lower() for linha in f]
        return palavras
    except FileNotFoundError:
        print(f"Erro: O arquivo '{nome_arquivo}' não foi encontrado.")
        print("Por favor, crie o arquivo com uma palavra por linha.")
        exit()

def jogar(palavras: list):
    """Executa uma única partida do Jogo da Forca."""
    palavra_aleatoria = random.choice(palavras)
    # Revela caracteres que não são letras (ex: espaço, hífen)
    display_atual = [letra if not letra.isalpha() else "_" for letra in palavra_aleatoria]
    vidas = VIDAS_INICIAIS
    letras_tentadas = set()
    game_over = False

    limpar_tela()
    print("=== Bem vindo ao jogo da Forca! ===")
    print(stages[vidas])
    print(" ".join(display_atual))
    print(f"Letras já tentadas: {' '.join(sorted(letras_tentadas))}")

    while not game_over:
        chute = input("Digite uma letra: ").lower()
        
        limpar_tela()

        if not chute.isalpha() or len(chute) != 1:
            print("Por favor, digite apenas uma letra válida.")
        elif chute in letras_tentadas:
            print(f"Você já tentou a letra '{chute}'. Tente outra.")
        else:
            letras_tentadas.add(chute)
            if chute in palavra_aleatoria:
                print(f"Boa! A letra '{chute}' está na palavra.")
                for i, letra_da_palavra in enumerate(palavra_aleatoria):
                    if letra_da_palavra == chute:
                        display_atual[i] = chute
            else:
                vidas -= 1
                print(f"Você errou! A letra '{chute}' não está na palavra.")

        # Exibe o estado atual do jogo
        print(stages[vidas])
        print(" ".join(display_atual))
        print(f"Letras já tentadas: {' '.join(sorted(letras_tentadas))}")
        print("-" * 30)
        
        if "_" not in display_atual:
            game_over = True
            print("\n🎉 Parabéns, você ganhou! 🎉")
        elif vidas == 0:
            game_over = True
            print("\n☠️ Game Over! Você ficou sem vidas. ☠️")
            print(f"A palavra era: {palavra_aleatoria.capitalize()}")

def main():
    """Função principal que gerencia o loop do jogo."""
    lista_de_palavras = carregar_palavras(NOME_ARQUIVO_PALAVRAS)
    
    while True:
        jogar(lista_de_palavras)
        
        while True:
            jogar_novamente = input("\nDeseja jogar novamente? (s/n): ").lower()
            if jogar_novamente in ["s", "sim"]:
                break 
            elif jogar_novamente in ["n", "nao", "não"]:
                print("\nObrigado por jogar! Até a próxima.")
                return # Encerra a função main e o programa
            else:
                print("Opção inválida. Por favor, digite 's' ou 'n'.")

if __name__ == "__main__":
    main()
        
