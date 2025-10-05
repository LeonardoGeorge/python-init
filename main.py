"""
🎯 JOGO DE ADIVINHAÇÃO - PYTHON INIT 🎯
Desenvolvido por: [Leonardo](https://leonardo.com)]
GitHub: [https://github.com/LeonardoGeorge]
"""

import random
import time


def jogar_adivinhacao():
    print("=" * 50)
    print("🎮 BEM-VINDO AO JOGO DE ADIVINHAÇÃO! 🎮")
    print("=" * 50)

    # Configurações do jogo
    numero_secreto = random.randint(1, 100)
    tentativas = 0
    max_tentativas = 7
    pontuacao = 1000

    print(f"\n🔮 Eu pensei em um número entre 1 e 100...")
    print(f"💡 Você tem {max_tentativas} tentativas para adivinhar!")
    print("🎯 Boa sorte!\n")

    # Loop principal do jogo
    while tentativas < max_tentativas:
        tentativas += 1
        tentativas_restantes = max_tentativas - tentativas

        try:
            print(f"--- Tentativa {tentativas}/{max_tentativas} ---")
            palpite = int(input("📝 Digite seu palpite: "))

            # Verifica o palpite
            if palpite < 1 or palpite > 100:
                print("❌ Por favor, digite um número entre 1 e 100!")
                tentativas -= 1  # Não conta tentativa inválida
                continue

            # Dicas inteligentes
            if palpite == numero_secreto:
                print(f"\n🎉 PARABÉNS! Você acertou em {tentativas} tentativas!")
                print(f"🏆 Sua pontuação: {pontuacao} pontos!")
                break
            elif palpite < numero_secreto:
                print("📈 Dica: Tente um número MAIOR!")
                if numero_secreto - palpite <= 10:
                    print("💡 Está QUENTE! Quase lá!")
            else:
                print("📉 Dica: Tente um número MENOR!")
                if palpite - numero_secreto <= 10:
                    print("💡 Está QUENTE! Quase lá!")

            # Cálculo da pontuação
            pontuacao -= abs(numero_secreto - palpite) * 10

            # Tentativas restantes
            if tentativas_restantes > 0:
                print(f"🔄 Tentativas restantes: {tentativas_restantes}")
            else:
                print(f"\n💀 FIM DE JOGO! O número era: {numero_secreto}")
                print("😭 Não desista! Tente novamente!")

            print()  # Linha em branco para organização

        except ValueError:
            print("❌ Erro: Digite apenas números!")
            tentativas -= 1

    # Fim do jogo
    print("\n" + "=" * 50)
    print("👏 Obrigado por jogar!")


def menu_principal():
    while True:
        print("\n" + "=" * 40)
        print("          🐍 PYTHON INIT GAMES 🐍")
        print("=" * 40)
        print("1. 🎯 Jogar Adivinhação")
        print("2. 📊 Ver Estatísticas")
        print("3. ℹ️  Sobre o Projeto")
        print("4. 🚪 Sair")

        opcao = input("\n👉 Escolha uma opção (1-4): ")

        if opcao == "1":
            jogar_adivinhacao()
        elif opcao == "2":
            print("\n📊 ESTATÍSTICAS:")
            print("⭐ Projeto: Jogo de Adivinhação")
            print("👨‍💻 Desenvolvedor: Você mesmo!")
            print("🐍 Linguagem: Python")
            print("🎯 Dificuldade: Iniciante")
        elif opcao == "3":
            print("\nℹ️  SOBRE ESTE PROJETO:")
            print("Este é um projeto educativo para aprender Python!")
            print("Inclui: loops, condicionais, funções e tratamento de erros!")
            print("GitHub: github.com/seu-usuario/python-init")
        elif opcao == "4":
            print("\n👋 Até logo, Chefinho! Volte sempre! 🐍")
            break
        else:
            print("❌ Opção inválida! Tente 1, 2, 3 ou 4.")


# Iniciar o programa
if __name__ == "__main__":
    print("🐍 Iniciando Python INIT Games...")
    time.sleep(1)
    menu_principal()