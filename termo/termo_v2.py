import random

# Lista de palavras válidas (todas com 5 letras)
palavras_validas = ['canto', 'livro', 'casas', 'fruta', 'verde', 'nuvem']

# Escolher palavra secreta aleatoriamente
palavra_secreta = random.choice(palavras_validas)

# Número máximo de tentativas
max_tentativas = 6

print("🎮 Bem-vindo ao jogo TERMO! Descubra a palavra secreta de 5 letras.")
print("Você tem", max_tentativas, "tentativas.")

# Loop principal do jogo
for tentativa in range(max_tentativas):
    print(f"\nTentativa {tentativa + 1}/{max_tentativas}")

    # Entrada do usuário
    palavra_usuario = input("Digite uma palavra de 5 letras: ").lower()

    # Verificação de validade da palavra
    if len(palavra_usuario) != 5:
        print("❌ A palavra deve ter exatamente 5 letras.")
        continue

    if palavra_usuario not in palavras_validas:
        print("❌ Palavra não está na lista de palavras válidas.")
        continue

    # Verificação da palavra e construção do resultado
    resultado = ""

    for i in range(5):
        letra = palavra_usuario[i]

        if letra == palavra_secreta[i]:
            resultado += "🟩"  # Letra certa no lugar certo
        elif letra in palavra_secreta:
            resultado += "🟨"  # Letra certa no lugar errado
        else:
            resultado += "⬜"  # Letra errada

    print("Resultado:", resultado)

    # Verificar se acertou
    if palavra_usuario == palavra_secreta:
        print("\n🎉 Parabéns! Você acertou a palavra!")
        break
else:
    print("\n😢 Suas tentativas acabaram. A palavra era:", palavra_secreta)
