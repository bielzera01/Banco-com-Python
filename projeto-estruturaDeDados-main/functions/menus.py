def exibir_menu():
    print("\033[1;34m\n=== Sistema de Gestão Bancária ===\033[0m")
    print("\033[1;36m1.\033[0m Gerenciar \033[1mClientes\033[0m")
    print("\033[1;36m2.\033[0m Gerenciar \033[1mAgências\033[0m")
    print("\033[1;36m3.\033[0m Gerenciar \033[1mContas Correntes\033[0m")
    print("\033[1;36m4.\033[0m Gerenciar \033[1moperacoes\033[0m")
    print("\033[1;36m5.\033[0m Gerenciar \033[1mBancos\033[0m")
    print("\033[1;36m6.\033[0m \033[91mSair\033[0m")
    return input("\033[1;32mEscolha uma opção: \033[0m")

def menu_clientes():
    print("\033[1;33m\n--- Menu de Clientes ---\033[0m")
    print("\033[1;36m1.\033[0m Inserir Cliente")
    print("\033[1;36m2.\033[0m Atualizar Cliente")
    print("\033[1;36m3.\033[0m Consultar Cliente")
    print("\033[1;36m4.\033[0m Remover Cliente")
    print("\033[1;36m5.\033[0m \033[91mVoltar ao Menu Principal\033[0m")
    return input("\033[1;32mEscolha uma opção: \033[0m")

def menu_agencias():
    print("\033[1;33m\n--- Menu de Agências ---\033[0m")
    print("\033[1;36m1.\033[0m Inserir Agência")
    print("\033[1;36m2.\033[0m Atualizar Agência")
    print("\033[1;36m3.\033[0m Consultar Agência")
    print("\033[1;36m4.\033[0m Remover Agência")
    print("\033[1;36m5.\033[0m \033[91mVoltar ao Menu Principal\033[0m")
    return input("\033[1;32mEscolha uma opção: \033[0m")

def menu_contas():
    print("\033[1;33m\n--- Menu de Contas ---\033[0m")
    print("\033[1;36m1.\033[0m Criar Conta")
    print("\033[1;36m2.\033[0m Consultar Saldo")
    print("\033[1;36m3.\033[0m Atualizar Conta")
    print("\033[1;36m4.\033[0m Remover Conta")
    print("\033[1;36m5.\033[0m \033[91mVoltar ao Menu Principal\033[0m")
    return input("\033[1;32mEscolha uma opção: \033[0m")

def menu_operacoes():
    print("\033[1;33m\n--- Menu de Operações ---\033[0m")
    print("\033[1;36m1.\033[0m Entrada")
    print("\033[1;36m2.\033[0m Saída")
    print("\033[1;36m3.\033[0m Consultar Saldo Atual")
    print("\033[1;36m4.\033[0m \033[91mVoltar ao Menu Principal\033[0m")
    return input("\033[1;32mEscolha uma opção: \033[0m")

def menu_bancos():
    print("\033[1;33m\n--- Menu de Bancos ---\033[0m")
    print("\033[1;36m1.\033[0m Inserir Banco")
    print("\033[1;36m2.\033[0m Atualizar Banco")
    print("\033[1;36m3.\033[0m Consultar Banco")
    print("\033[1;36m4.\033[0m Remover Banco")
    print("\033[1;36m5.\033[0m \033[91mVoltar ao Menu Principal\033[0m")
    return input("\033[1;32mEscolha uma opção: \033[0m")


def exibir_mensagem_opcao_escolhida(menu, opcao):
    print("\033[1;33m\n -------------------------------------------------- \033[0m")
    print(f"\033[1;34m Você escolheu a opção {opcao} no menu de {menu}.\033[0m")
    print("\033[1;33m -------------------------------------------------- \033[0m")