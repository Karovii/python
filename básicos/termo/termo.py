import random
import re

palavras = [
    "casar", "amigo", "carro", "festa", "livro",
    "prato", "terra", "verde", "piano", "roupa",
    "tarde", "vento", "peixe", "folha", "mundo",
    "linha", "campo", "pedra", "plano", "bravo",
    "areia", "certo", "cinto", "nuvem", "troca",
    "porta", "serra", "luzir", "velho", "banho",
    "moeda", "copos", "corpo", "folga", "firme",
    "sorte", "canto", "raiva", "passe", "noite"]

jogar = True
palavra_acertada = False
palavra_escolhida = random.choice(palavras)
pontos = 0
tentativas = 6
print("=== Jogo estilo Termo ===")
print("Digite uma palavra de 5 letras. Use apenas letras sem acento.\n")

while(jogar):
    if palavra_acertada:
        palavra_escolhida = random.choice(palavras)
        print("Nova palavra escolhida")
        palavra_acertada = False
        tentativas = 6
    if tentativas != 0:
        print(f"\n  {tentativas} tentativas")
        jogada = input().lower()
        if re.fullmatch(r"[a-zA-Z]{5}", jogada):
            tentativas -= 1
            for i, letra in enumerate(jogada):
                if letra == palavra_escolhida[i]:
                    print(f"\033[92m{letra}\033[0m", end=" ")
                elif letra in palavra_escolhida:
                    print(f"\033[93m{letra}\033[0m", end=" ")
                else:
                    print(f"\033[90m{letra}\033[0m", end=" ")
            print()
        
        else:
            print("São permitidos, apenas palavras de cinco letras\n")
            continue

        if jogada == palavra_escolhida:
            print("\nParabens! Voce acertou a palavra!\n")
            pontos += 1
            jogar_dnv = input("Jogar novamente?\n").lower()
            if jogar_dnv.startswith("s"):
                palavra_acertada = True
            else:
                print(f"\nVocê acertou {pontos} palavras")
                break
    
    else:
        print("\nVocê perdeu")
        jogar_dnv = input("Jogar novamente?\n").lower()
        if jogar_dnv.startswith("s"):
            palavra_acertada = True
        else:
            print(f"\nVocê acertou {pontos} palavras")
            break