from Controllers.Agencias import Agencias
from Controllers.Bancos import Bancos
from Controllers.Clientes import Clientes
from Controllers.Contas import Contas
from functions.menus import *

def sistema():
    while True:
        opcao_principal = exibir_menu()

        if opcao_principal == "1":  # Menu de Clientes
            while True:
                opcao_clientes = menu_clientes()
                if opcao_clientes == "5":
                    break
                exibir_mensagem_opcao_escolhida("clientes", opcao_clientes)
                if opcao_clientes == "1":  # Inserir Cliente
                    print("\033[33m\n--- Cadastro de Cliente ---\033[0m")
                    nome = input("\033[36mDigite o nome do cliente: \033[0m")
                    cpf = input("\033[36mDigite o CPF do cliente: \033[0m")
                    idade = input("\033[36mDigite a data de nascimento do cliente (DD/MM/AAAA): \033[0m")
                    cep = input("\033[36mDigite o CEP do cliente: \033[0m")
                    cliente = Clientes(identificador=None, cpf=cpf, nome=nome, dataNasc=idade, cep=cep)
                    cliente.cadastrarCliente()
                    print("\033[34mCliente cadastrado com sucesso!\033[0m")

                elif opcao_clientes == "2":  # Atualizar Cliente
                    print("\033[33m\n--- Atualizar Cliente ---\033[0m")
                    cpf = input("\033[36mDigite o CPF do cliente a ser atualizado: \033[0m")
                    
                    novo_nome = input("\033[36mDigite o novo nome do cliente (ou pressione Enter para manter): \033[0m")
                    novo_cpf = input("\033[36mDigite o novo CPF (ou pressione Enter para manter): \033[0m")
                    nova_data_nasc = input("\033[36mDigite a nova data de nascimento (DD/MM/AAAA) (ou pressione Enter para manter): \033[0m")
                    novo_cep = input("\033[36mDigite o novo CEP (ou pressione Enter para manter): \033[0m")
                    
                    if Clientes.atualizarClientePorCPF(cpf, novo_nome, novo_cpf, nova_data_nasc, novo_cep):
                        print("\033[34mCliente atualizado com sucesso!\033[0m")
                    else:
                        print("\033[31mCliente não encontrado ou erro ao atualizar.\033[0m")

                        
                elif opcao_clientes == "3":  # Consultar Cliente
                    print("\033[33m\n--- Consultar Cliente ---\033[0m")
                    cpf = input("\033[36mDigite o CPF do cliente: \033[0m")
                    cliente_dados = Clientes.consultarClientePorCPF(cpf)  

                    if cliente_dados:
                        print("\033[34mCliente encontrado:\033[0m", cliente_dados)
                    else:
                        print("\033[31mCliente não encontrado!\033[0m")


                elif opcao_clientes == "4":  # Remover Cliente
                    print("\033[33m\n--- Remover Cliente ---\033[0m")
                    cpf = input("\033[36mDigite o CPF do cliente a ser removido: \033[0m")
                    
                    if Clientes.removerClientePorCPF(cpf):
                        print("\033[34mCliente removido com sucesso!\033[0m")
                    else:
                        print("\033[31mCliente não encontrado ou erro ao remover.\033[0m")


        elif opcao_principal == "2":  # Menu de Agências
                    while True:
                        opcao_agencias = menu_agencias()
                        if opcao_agencias == "5":
                            break

                        exibir_mensagem_opcao_escolhida("agências", opcao_agencias)
                        
                        if opcao_agencias == "1":  # Inserir Agência
                            print("\033[33m\n--- Cadastro de Agência ---\033[0m")
                            
                            # Listar os bancos cadastrados
                            bancos_cadastrados = Agencias.listarBancosCadastrados()
                            print("\033[36mBancos cadastrados:\033[0m")
                            for banco in bancos_cadastrados:
                                print(f"{banco['codigo']} - {banco['nome']}")
                            
                            codigo_banco = input("\033[36mDigite o código do banco: \033[0m")
                            
                            banco_valido = next((banco for banco in bancos_cadastrados if banco['codigo'] == codigo_banco), None)
                            if banco_valido:
                                nome = input("\033[36mDigite o nome da agência: \033[0m")
                                codigo = input("\033[36mDigite o código da agência: \033[0m")
                                localidade = input("\033[36mDigite a localidade da agência: \033[0m")
                                
                                agencia = Agencias(identificador=None, nome=nome, banco=codigo_banco, codigo=codigo, localidade=localidade)
                                agencia.cadastrarAgencia()
                                print("\033[34mAgência cadastrada com sucesso!\033[0m")
                            else:
                                print("\033[31mCódigo de banco inválido. Agência não cadastrada.\033[0m")

                        elif opcao_agencias == "2":  # Atualizar Agência
                            print("\033[33m\n--- Atualizar Agência ---\033[0m")
                            codigo = input("\033[36mDigite o código da agência a ser atualizada: \033[0m")
                            novo_nome = input("\033[36mDigite o novo nome da agência (ou pressione Enter para manter): \033[0m") or None
                            novo_banco = input("\033[36mDigite o novo banco (ou pressione Enter para manter): \033[0m") or None
                            nova_localidade = input("\033[36mDigite a nova localidade (ou pressione Enter para manter): \033[0m") or None
                            
                            Agencias.atualizarAgenciaPorCodigo(codigo, novo_nome, novo_banco, nova_localidade)


        elif opcao_principal == "3":  # Menu de Contas
            while True:
                opcao_contas = menu_contas()
                if opcao_contas == "5":  # Voltar ao menu principal
                    break

                exibir_mensagem_opcao_escolhida("Contas", opcao_contas)

                if opcao_contas == "1":  # Criar Conta
                    print("\033[33m\n--- Cadastro de Conta ---\033[0m")
                    cpf = input("\033[36mDigite o CPF do cliente: \033[0m")
                    saldo_corrente = float(input("\033[36mDigite o saldo da conta corrente: R$ \033[0m"))
                    conta = Contas(cpf=cpf, saldoCorrente=saldo_corrente)
                    conta.salvarConta()
                    print("\033[34mConta cadastrada com sucesso!\033[0m")

                elif opcao_contas == "2":  # Consultar Saldo
                    print("\033[33m\n--- Consultar Saldo ---\033[0m")
                    cpf = input("\033[36mDigite o CPF do cliente: \033[0m")
                    saldo_cliente = Contas.consultarSaldoCliente(cpf)
                    if saldo_cliente:
                        print(f"\033[34mSaldo atual do cliente {cpf}:\033[0m")
                        print(f" - Conta Corrente: R${saldo_cliente['Saldo Corrente']:.2f}")
                    else:
                        print("\033[31mCliente não encontrado.\033[0m")

                elif opcao_contas == "3":  # Atualizar Conta
                    print("\033[33m\n--- Atualizar Conta ---\033[0m")
                    cpf = input("\033[36mDigite o CPF da conta a ser atualizada: \033[0m")
                    novo_saldo_corrente = input("\033[36mDigite o novo saldo da conta corrente (ou pressione Enter para manter): \033[0m")

                    # Definindo valores atualizados
                    novo_saldo_corrente = float(novo_saldo_corrente) if novo_saldo_corrente else None

                    if Contas.atualizarConta(cpf, novo_saldo_corrente):
                        print("\033[34mConta atualizada com sucesso!\033[0m")
                    else:
                        print("\033[31mFalha ao atualizar: Conta não encontrada.\033[0m")

                elif opcao_contas == "4":  # Remover Conta
                    print("\033[33m\n--- Remover Conta ---\033[0m")
                    cpf = input("\033[36mDigite o CPF da conta a ser removida: \033[0m")
                    if Contas.removerConta(cpf):
                        print("\033[34mConta removida com sucesso!\033[0m")
                    else:
                        print("\033[31mFalha ao remover: Conta não encontrada.\033[0m")


        elif opcao_principal == "4":  # Menu de Operações
            while True:
                opcao_operacoes = menu_operacoes()
                if opcao_operacoes == "4":  # Voltar ao menu principal
                    break

                exibir_mensagem_opcao_escolhida("Operações", opcao_operacoes)

                if opcao_operacoes == "1":  # Depósito
                    print("\033[33m\n--- Depósito ---\033[0m")
                    cpf = input("\033[36mDigite o CPF do cliente: \033[0m")
                    valor = float(input("\033[36mDigite o valor a ser depositado: R$ "))
                    conta = Contas.consultarSaldoCliente(cpf)
                    if conta:
                        conta_obj = Contas(cpf, saldoCorrente=conta["Saldo Corrente"])
                        conta_obj.depositoCorrente(valor)
                    else:
                        print("\033[31mErro ao realizar o depósito. Conta não encontrada.\033[0m")

                elif opcao_operacoes == "2":  # Saque
                    print("\033[33m\n--- Saque ---\033[0m")
                    cpf = input("\033[36mDigite o CPF do cliente: \033[0m")
                    valor = float(input("\033[36mDigite o valor a ser sacado: R$ "))
                    if Contas.sacar(cpf, valor):
                        print(f"\033[34mSaque de R${valor:.2f} realizado com sucesso!\033[0m")
                    else:
                        print("\033[31mErro ao realizar o saque. Conta não encontrada ou saldo insuficiente.\033[0m")

                elif opcao_operacoes == "3":  # Consultar Saldo da Conta Corrente
                    print("\033[33m\n--- Consultar Saldo da Conta Corrente ---\033[0m")
                    cpf = input("\033[36mDigite o CPF da conta para consultar o saldo: \033[0m")
                    saldo_cliente = Contas.consultarSaldoCliente(cpf)
                    if saldo_cliente:
                        print(f"\033[34mSaldo da conta corrente do cliente {cpf}:\033[0m")
                        print(f" - Conta Corrente: R${saldo_cliente['Saldo Corrente']:.2f}")
                    else:
                        print("\033[31mErro ao consultar o saldo. Conta não encontrada.\033[0m")


        elif opcao_principal == "5":  # Menu de Bancos
            while True:
                opcao_bancos = menu_bancos()
                if opcao_bancos == "5":
                    break
                exibir_mensagem_opcao_escolhida("bancos", opcao_bancos)

                if opcao_bancos == "1":  # Inserir Banco
                    print("\033[33m\n--- Cadastro de Banco ---\033[0m")
                    nome = input("\033[36mDigite o nome do banco: \033[0m")
                    localidade = input("\033[36mDigite a localidade do banco: \033[0m")
                    codigo = input("\033[36mDigite o código do banco: \033[0m")
                    
                    banco = Bancos(identificador=None, nome=nome, localidade=localidade, codigo=codigo)
                    
                    if banco.consultarBancoPorCodigo(codigo):
                        print("\033[31mCódigo já cadastrado. Cadastro não realizado.\033[0m")
                    else:
                        banco.cadastrarBanco()
                        print("\033[34mBanco cadastrado com sucesso!\033[0m")

                elif opcao_bancos == "2":  # Atualizar Banco
                    print("\033[33m\n--- Atualizar Banco ---\033[0m")
                    codigo = input("\033[36mDigite o código do banco a ser atualizado: \033[0m")
                    nome = input("\033[36mDigite o novo nome do banco (ou pressione Enter para manter): \033[0m")
                    localidade = input("\033[36mDigite a nova localidade (ou pressione Enter para manter): \033[0m")
                    novo_codigo = input("\033[36mDigite o novo código (ou pressione Enter para manter): \033[0m")

                    banco = Bancos(identificador=None, nome=nome, localidade=localidade, codigo=novo_codigo)
                    if banco.atualizarBancoPorCodigo(codigo, nome, localidade, novo_codigo):
                        print("\033[34mBanco atualizado com sucesso!\033[0m")
                    else:
                        print("\033[31mErro: Banco não encontrado ou não atualizado.\033[0m")

                elif opcao_bancos == "3":  # Consultar Banco
                    print("\033[33m\n--- Consultar Banco ---\033[0m")
                    codigo = input("\033[36mDigite o código do banco: \033[0m")
                    banco_dados = Bancos.consultarBancoPorCodigo(codigo)
                    
                    if banco_dados:
                        print("\033[34mBanco encontrado:\033[0m", banco_dados)
                    else:
                        print("\033[31mBanco não encontrado!\033[0m")

                elif opcao_bancos == "4":  # Remover Banco
                    print("\033[33m\n--- Remover Banco ---\033[0m")
                    codigo = input("\033[36mDigite o código do banco a ser removido: \033[0m")
                    if Bancos.removerBancoPorCodigo(codigo):
                        print("\033[34mBanco removido com sucesso!\033[0m")
                    else:
                        print("\033[31mErro: Banco não encontrado ou não removido.\033[0m")


        elif opcao_principal == "6":  # Sair
            print("\033[1;31mSaindo do sistema...\033[0m")
            break
        else:
            print("\033[1;31mOpção inválida! Tente novamente.\033[0m")

# Executa o sistema
sistema()
