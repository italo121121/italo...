import os

restaurantes = [
    {"nome": "praça", "categoria": "japonesa", "ativo": False},
    {"nome": "pizza suprema", "categoria": "pizza", "ativo": True},
    {"nome": "cantina", "categoria": "italiano", "ativo": False},
]


def exibir_nome_do_programa():
    print("𝚜𝚊𝚋𝚘𝚛 𝚎𝚡𝚙𝚛𝚎𝚜𝚜\n")


def exibir_opcoes():
    print("1. cadastrar restaurante")
    print("2. listar restaurante")
    print("3. alternar estado do restaurante")
    print("4. sair\n")


def exibir_subtitulo(texto):
    os.system("cls")
    linha = "*" * (len(texto))
    print(linha)
    print(texto)
    print(linha)
    print()


def finalizar_app():
    exibir_subtitulo("Finalizando o app")
    exit()


def voltar_ao_menu_principal():
    input("\ndigite uma tecla para voltar ao menu")
    main()


def opcao_invalida():
    print("Opção inválida!\n")
    voltar_ao_menu_principal()


def cadastrar_novo_restaurante():
    """Essa funçao e responsavel por cadastrar um novo restaurante"""
    exibir_subtitulo("Cadastro de novos restaurantes")
    nome_do_restaurante = input("Digite o nome do restaurante que deseja cadastrar: ")
    categoria = input(
        f"digite o nome da categoria do restaurante {nome_do_restaurante}: "
    )

    dados_do_restaurante = {
        "nome": nome_do_restaurante,
        "categoria": categoria,
        "ativo": False,
    }

    restaurantes.append(dados_do_restaurante)
    print(f"O restaurante {nome_do_restaurante} foi cadastrado com sucesso!")

    voltar_ao_menu_principal()


def listar_restaurantes():
    exibir_subtitulo("Listando restaurantes")

    print(f"{'nome do restaurante'.ljust(22)} | {'categoria'.ljust(20)} status")

    for restaurante in restaurantes:
        nome_restaurante = restaurante["nome"]
        categoria = restaurante["categoria"]
        ativo = "ativado" if restaurante["ativo"] else "desativado"

        print(f". {nome_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo}")

    voltar_ao_menu_principal()


def alternar_estado_restaurante():
    exibir_subtitulo("Alternando estado do restaurante")

    nome_restaurante = input("digite o nome do restaurante que deseja alterar estado: ")
    restaurante_encontrado = False

    for restaurante in restaurantes:
        if nome_restaurante == restaurante["nome"]:
            restaurante_encontrado = True
            restaurante["ativo"] = not restaurante["ativo"]

            mensagem = (
                f"O restaurante {nome_restaurante} foi ativado com sucesso"
                if restaurante["ativo"]
                else f"O restaurante {nome_restaurante} foi desativado com sucesso"
            )

            print(mensagem)

    if not restaurante_encontrado:
        print("O restaurante nao foi encontrado")

    voltar_ao_menu_principal()


def escolher_opcao():
    try:
        opcao_escolhida = int(input("Escolha uma opção: "))
    except ValueError:
        opcao_invalida()
        return

    if opcao_escolhida == 1:
        cadastrar_novo_restaurante()
    elif opcao_escolhida == 2:
        listar_restaurantes()
    elif opcao_escolhida == 3:
        alternar_estado_restaurante()
    elif opcao_escolhida == 4:
        finalizar_app()
    else:
        opcao_invalida()


def main():
    os.system("cls")
    exibir_nome_do_programa()
    exibir_opcoes()
    escolher_opcao()


if __name__ == "__main__":
    main()
