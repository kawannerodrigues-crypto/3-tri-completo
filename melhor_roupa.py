# 1. Abre o arquivo roupas.txt para leitura
arquivo = open("roupas.txt", "r", encoding="utf-8")
linhas = arquivo.readlines()
arquivo.close()

# 2. Inicializa as variáveis para a busca
maior_preco = 0
roupa_mais_cara = ""

# 3. Percorre todas as linhas do arquivo
for linha in linhas:
    if linha.strip() == "":
        continue # pula linha em branco para não dar erro
    
    # Separa o nome e o preço
    nome, pts = linha.strip().split(",")

    # Remove espaços extras
    nome = nome.strip()
    pts = pts.strip()

    # 4. Compara os preços
    if int(pts) > maior_preco:
        maior_preco = int(pts)
        roupa_mais_cara = nome

# 5. Exibe o resultado final no terminal
print(f"Roupa mais cara: {roupa_mais_cara} com {maior_preco} reais")