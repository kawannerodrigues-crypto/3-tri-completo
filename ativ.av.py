# lista do desafio
itens = ["pizza", "suco", "bolo", "refrigerante"]
precos = [10, 5, 7, 8]

# 1. mostrar os itens do cardápio e seus preços
print("--- CARDÁPIO DA CANTINA ---")
for i in range(4):
    print(f"{i} - {itens[i]} - R${precos[i]}")

print("---------------------------")
print("Digite -1 para encerrar")

# 2. permitir escolher com while pelo número
total = 0
escolha = 0

while escolha != -1:
    escolha = int(input("Escolha o número do item: "))

    if escolha == -1:
        break
    elif escolha >= 0 and escolha <= 3:
        # 3. somar o valor de cada item escolhido
        total = total + precos[escolha]
        print(f"Você adicionou {itens[escolha]}. Total até agora: R${total}")
    else:
        print("Número inválido! Escolha de 0 a 3 ou -1 para sair.")

# 5. mostrar o valor total da compra
print(f"\nValor total da compra: R${total}")