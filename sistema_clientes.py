import json
import os

ARQUIVO = 'clientes.json'


def carregar_clientes():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, 'r', encoding='utf-8') as ficheiro:
            return json.load(ficheiro)
    return []


def guardar_clientes(clientes):
    with open(ARQUIVO, 'w', encoding='utf-8') as ficheiro:
        json.dump(clientes, ficheiro, indent=4, ensure_ascii=False)


def ler_opcao(msg):
    while True:
        opcao = input(msg).strip().upper()

        if opcao != '':
            return opcao

        print('Opção inválida. Tente novamente.')


def ler_idade():
    while True:
        try:
            idade = int(input('Informe a idade do cliente: '))

            if idade >= 0:
                return idade
            else:
                print('A idade não pode ser negativa.')

        except ValueError:
            print('Digite apenas números inteiros.')


def validar_sexo():
    while True:
        sexo = input('Informe o sexo do cliente [M/F]: ').strip().upper()

        if sexo != '':
            sexo = sexo[0]

            if sexo in 'MF':
                return sexo

        print('Sexo inválido. Digite M ou F.')


def adicionar_cliente(clientes):
    print('-' * 30)
    print('   ADICIONAR CLIENTE')
    print('-' * 30)

    cliente = dict()

    cliente['nome'] = input('Informe o nome do cliente: ').strip()
    cliente['idade'] = ler_idade()
    cliente['sexo'] = validar_sexo()

    clientes.append(cliente.copy())
    guardar_clientes(clientes)

    print('Cliente adicionado com sucesso!')


def editar_cliente(clientes):
    print('-' * 30)
    print('   EDITAR CLIENTE')
    print('-' * 30)

    if len(clientes) == 0:
        print('Nenhum cliente cadastrado.')
        return

    busca = input('Digite o nome do cliente que deseja editar: ').strip()

    for cliente in clientes:
        if busca.upper() == cliente['nome'].upper():
            print('-' * 30)
            print('CLIENTE ENCONTRADO')
            print(f"Nome: {cliente['nome']}")
            print(f"Idade: {cliente['idade']}")
            print(f"Sexo: {cliente['sexo']}")
            print('-' * 30)

            print('[ 1 ] Editar nome')
            print('[ 2 ] Editar idade')
            print('[ 3 ] Editar sexo')
            print('[ 4 ] Editar tudo')
            print('-' * 30)

            opcao = ler_opcao('Escolha uma opção: ')

            if opcao == '1':
                cliente['nome'] = input('Novo nome: ').strip()

            elif opcao == '2':
                cliente['idade'] = ler_idade()

            elif opcao == '3':
                cliente['sexo'] = validar_sexo()

            elif opcao == '4':
                cliente['nome'] = input('Novo nome: ').strip()
                cliente['idade'] = ler_idade()
                cliente['sexo'] = validar_sexo()

            else:
                print('Opção inválida.')
                return

            guardar_clientes(clientes)
            print('Cliente atualizado com sucesso!')
            return

    print('Cliente não encontrado.')


def listar_clientes(clientes):
    print('-' * 30)
    print('   CLIENTES CADASTRADOS')
    print('-' * 30)

    if len(clientes) == 0:
        print('Nenhum cliente cadastrado.')
    else:
        for posicao, cliente in enumerate(clientes, start=1):
            print(
                f"{posicao} - {cliente['nome']} tem "
                f"{cliente['idade']} anos e é do sexo {cliente['sexo']}"
            )


def buscar_cliente(clientes):
    print('-' * 30)
    print('   BUSCAR CLIENTE')
    print('-' * 30)

    if len(clientes) == 0:
        print('Nenhum cliente cadastrado.')
        return

    busca = input('Digite o nome do cliente: ').strip()

    encontrado = False

    for cliente in clientes:
        if busca.upper() == cliente['nome'].upper():
            print('-' * 30)
            print('CLIENTE ENCONTRADO')
            print(f"Nome: {cliente['nome']}")
            print(f"Idade: {cliente['idade']}")
            print(f"Sexo: {cliente['sexo']}")
            print('-' * 30)

            encontrado = True

    if not encontrado:
        print('Cliente não encontrado.')


def apagar_cliente(clientes):
    print('-' * 30)
    print('   APAGAR CLIENTE')
    print('-' * 30)

    if len(clientes) == 0:
        print('Nenhum cliente cadastrado.')
        return

    busca = input('Digite o nome do cliente que deseja apagar: ').strip()

    for cliente in clientes:
        if busca.upper() == cliente['nome'].upper():
            print('-' * 30)
            print('CLIENTE ENCONTRADO')
            print(f"Nome: {cliente['nome']}")
            print(f"Idade: {cliente['idade']}")
            print(f"Sexo: {cliente['sexo']}")
            print('-' * 30)

            confirmar = ler_opcao('Tem certeza que deseja apagar? [S/N]: ')

            while confirmar not in 'SN':
                confirmar = ler_opcao('Opção inválida. Tem certeza? [S/N]: ')

            if confirmar == 'S':
                clientes.remove(cliente)
                guardar_clientes(clientes)
                print('Cliente apagado com sucesso!')
            else:
                print('Operação cancelada.')

            return

    print('Cliente não encontrado.')


def sistema_clientes(clientes):
    while True:
        print('-' * 30)
        print('   SISTEMA DE CLIENTES')
        print('-' * 30)
        print('[ 1 ] Adicionar cliente')
        print('[ 2 ] Editar cliente')
        print('[ 3 ] Listar todos os clientes')
        print('[ 4 ] Buscar cliente')
        print('[ 5 ] Apagar cliente')
        print('[ 999 ] Sair')
        print('-' * 30)

        opcao = ler_opcao('Escolha uma opção: ')

        if opcao == '1':
            adicionar_cliente(clientes)

        elif opcao == '2':
            editar_cliente(clientes)

        elif opcao == '3':
            listar_clientes(clientes)

        elif opcao == '4':
            buscar_cliente(clientes)

        elif opcao == '5':
            apagar_cliente(clientes)

        elif opcao == '999':
            print('Sistema finalizado.')
            break

        else:
            print('Opção inválida. Tente novamente.')