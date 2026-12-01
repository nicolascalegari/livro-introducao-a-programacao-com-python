import random

print("🎮 Jogo Caça ao Alien! 👽")
print("\nEscolha o nível de dificuldade:")
print("1 - Fácil   (❤️ 100 HP | 💥 Dano: 5 - 20)")
print("2 - Médio   (❤️ 80 HP  | 💥 Dano: 10 - 25)")
print("3 - Difícil (❤️ 75 HP  | 💥 Dano: 20 - 30)")

while True:
    nivel = input("\nDigite o número do nível (1-3): ")
    if nivel in ["1", "2", "3"]:
        break
    print("❌ Opção inválida! Escolha 1, 2 ou 3.")

if nivel == "1":
    vida_jogador = 100
    dano_min, dano_max = 5, 20
elif nivel == "2":
    vida_jogador = 80
    dano_min, dano_max = 10, 25
else:
    vida_jogador = 75
    dano_min, dano_max = 20, 30

arvore = random.randint(1, 100)
print("\n🌳 Um Alien está escondido atrás de uma árvore!")
print("🔢 Cada árvore foi numerada de 1 a 100.")
print("❗ Você tem que adivinhar em que árvore o alienígena se esconde.")
print("⚠️  O Alien vai te atacar a cada tentativa errada!\n")

while vida_jogador > 0:
    print(f"❤️  Pontos de vida: {vida_jogador}")
    palpite = int(input("🎯 Escolha uma árvore [1-100]: "))
    if palpite == arvore:
        print("\n🎉 PARABÉNS! Você acertou! O alienígena foi encontrado! 🎊")
        break
    elif palpite > arvore:
        print("⬇️  Muito alto!")
    else:
        print("⬆️  Muito baixo!")
    dano = random.randint(dano_min, dano_max)
    vida_jogador -= dano
    print(f"💥 O Alien te atacou! Dano: {dano}\n")

if vida_jogador <= 0:
    print("\n💀 Fim do jogo! Você MORREU!")
    print(f"👽 O Alien estava na árvore {arvore}.")