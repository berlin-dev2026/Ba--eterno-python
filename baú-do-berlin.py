# BAÚ DO BERLIN - CRUD ETERNO v1.0
# Salva os itens em arquivo txt e nunca mais perde

bau = []

# CARREGA O BAÚ DO TXT QUANDO LIGA
try:
    with open("inventario.txt", "r") as arquivo:
        bau = [linha.strip() for linha in arquivo.readlines()]
except FileNotFoundError:
    bau = []

# FUNÇÃO PRA SALVAR O BAÚ NO TXT
def salvar_bau():
    with open("inventario.txt", "w") as arquivo:
        for item in bau:
            arquivo.write(item + "\n")

print("=== BAÚ ETERNO DO BERLIN ===")

while True:
    print("\n[1] Ver baú")
    print("[2] Guardar item")
    print("[3] Usar item")
    print("[4] Atualizar item")
    print("[0] Sair do jogo")

    opcao = input("Escolha sua ação: ")

    if opcao == "1":
        print("\n--- ITENS NO BAÚ ---")
        if len(bau) == 0:
            print("Baú vazio...")
        else:
            for i in range(len(bau)):
                print(f"{i}: {bau[i]}")

    elif opcao == "2":
        item = input("O que quer guardar? ")
        bau.append(item)
        salvar_bau() # SALVA NA HORA
        print(f"{item} guardado! Baú salvo.")

    elif opcao == "3":
        if len(bau) == 0:
            print("Baú vazio, nada pra usar")
        else:
            for i in range(len(bau)):
                print(f"{i}: {bau[i]}")
            indice = int(input("Qual item usar? Digite o número: "))
            item_usado = bau.pop(indice)
            salvar_bau() # SALVA NA HORA
            print(f"Você usou {item_usado}! Baú salvo.")

    elif opcao == "4":
        if len(bau) == 0:
            print("Baú vazio, nada pra atualizar")
        else:
            for i in range(len(bau)):
                print(f"{i}: {bau[i]}")
            indice = int(input("Qual item atualizar? Digite o número: "))
            novo_item = input("Digite o novo nome do item: ")
            bau[indice] = novo_item
            salvar_bau() # SALVA NA HORA
            print("Item atualizado! Baú salvo.")