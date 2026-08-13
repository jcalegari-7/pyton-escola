personagens = []

def criar_personagem():
    nome = input("nome do personagem: ")
    classe = input("classe do personagem: ")
    nivel = ("nivel do personagem: ")

    personagem = {
        'nome': nome,
        "classe": classe,
        "nivel": nivel,   
    }
    personagens.append(personagem)
    print("nome: ", personagem["nome"])
    print("classe: ", personagem["classe"])
    print("nivel: ", personagem["nivel"])

criar_personagem()