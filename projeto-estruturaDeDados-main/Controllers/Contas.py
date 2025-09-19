from Controllers.Clientes import Clientes
from Controllers.Log import Log
from functions.uteis import *

class Contas:
    def __init__(self, cpf, saldoCorrente=0.0):
        while not Clientes.consultarClientePorCPF(cpf):
            log = Log(mensagem=f"Tentativa de criar conta com CPF {cpf} que não está cadastrado.", tipo="WARNING")
            log.salvarLog()
            print(f"\033[31mCPF {cpf} não está cadastrado. Criação de conta não permitida.\033[0m")
            cpf = input("\033[36mDigite um CPF válido para criar a conta: \033[0m")  
        self.cpf = cpf
        self.saldoCorrente = saldoCorrente

    @staticmethod
    def consultarSaldoCliente(cpf):
        try:
            with open("./database/contas.txt", "r") as contasFile:
                for linha in contasFile:
                    dados = linha.strip().split(" - ")
                    if dados[0] == cpf:
                        return {
                            "CPF": dados[0],
                            "Saldo Corrente": float(dados[1]),
                        }
            return None
        except FileNotFoundError:
            print("\033[31mArquivo contas.txt não encontrado. Verifique se há dados cadastrados.\033[0m")
            return None

    @staticmethod
    def atualizarSaldoCliente(cpf, novoSaldoCorrente):
        try:
            with open("./database/contas.txt", "r") as arquivo:
                linhas = arquivo.readlines()

            with open("./database/contas.txt", "w") as arquivo:
                for linha in linhas:
                    dados = linha.strip().split(" - ")
                    if dados[0] == cpf:
                        arquivo.write(f"{cpf} - {novoSaldoCorrente:.2f}\n")
                    else:
                        arquivo.write(linha)
        except FileNotFoundError:
            print("\033[31mArquivo contas.txt não encontrado.\033[0m")

    @staticmethod
    def sacar(cpf, valor):
        saldoCliente = Contas.consultarSaldoCliente(cpf)
        if saldoCliente and valor > 0 and saldoCliente["Saldo Corrente"] >= valor:
            novoSaldoCorrente = saldoCliente["Saldo Corrente"] - valor
            Contas.atualizarSaldoCliente(cpf, novoSaldoCorrente)
            print(f"\033[32mSaque de R${valor:.2f} realizado com sucesso. Saldo atualizado.\033[0m")
            return True
        else:
            print("\033[31mSaldo insuficiente ou valor inválido.\033[0m")
            return False

    @staticmethod
    def transferir(cpf_origem, cpf_destino, valor):
        saldoOrigem = Contas.consultarSaldoCliente(cpf_origem)
        saldoDestino = Contas.consultarSaldoCliente(cpf_destino)

        if saldoOrigem and saldoDestino and valor > 0 and saldoOrigem["Saldo Corrente"] >= valor:
            novoSaldoOrigem = saldoOrigem["Saldo Corrente"] - valor
            novoSaldoDestino = saldoDestino["Saldo Corrente"] + valor

            Contas.atualizarSaldoCliente(cpf_origem, novoSaldoOrigem)
            Contas.atualizarSaldoCliente(cpf_destino, novoSaldoDestino)
            print(f"\033[32mTransferência de R${valor:.2f} realizada com sucesso de {cpf_origem} para {cpf_destino}.\033[0m")
            return True
        else:
            print("\033[31mErro na transferência: saldo insuficiente ou dados inválidos.\033[0m")
            return False

    def depositoCorrente(self, valor):
        if valor > 0:
            self.saldoCorrente += valor
            Contas.atualizarSaldoCliente(self.cpf, self.saldoCorrente)  
            print(f"\033[32mDepósito de R${valor:.2f} realizado na conta corrente.\033[0m")
        else:
            print("\033[31mValor de depósito deve ser positivo.\033[0m")

    def associar_agencia(self, codigo, agencias_class):

        if agencias_class.consultarAgenciaPorCodigo(codigo):
            self.agencia = codigo
            print(f"Agência associada: {codigo}")
        else:
            print("\033[31mCódigo de agência inválido. Associação não realizada.\033[0m")

    def getObjeto(self):
        return {
            'Conta Corrente': self.saldo_corrente,
            'Conta Poupança': self.saldo_poupanca,
            'Agência': self.agencia
        }

    def salvarConta(self):
        try:
            with open("./database/contas.txt", "a") as arquivo:
                arquivo.write(f"{self.cpf} - {self.saldoCorrente:.2f}\n")
            print("\033[32mConta salva com sucesso.\033[0m")
        except FileNotFoundError:
            print("\033[31mErro: Arquivo contas.txt não encontrado.\033[0m")

    def criarConta(cls, cpf, saldoCorrente=0.0):
        if cls.consultarSaldoCliente(cpf):
            print(f"\033[31mJá existe uma conta para o CPF {cpf}. Não é possível criar uma nova conta.\033[0m")
            return None

        if not Clientes.consultarClientePorCPF(cpf):
            print(f"\033[31mCPF {cpf} não está cadastrado. Criação de conta não permitida.\033[0m")
            return None

        try:
            with open(cls.caminhoContas, "a") as arquivo:
                arquivo.write(f"{cpf} - {saldoCorrente:.2f}\n")
            print(f"\033[32mConta para o CPF {cpf} criada com sucesso.\033[0m")
            return cls(cpf, saldoCorrente)
        except FileNotFoundError:
            print("\033[31mErro: Arquivo contas.txt não encontrado.\033[0m")
            return None
        

    @staticmethod
    def removerConta(cpf):
        try:
            with open("./database/contas.txt", "r") as arquivo:
                linhas = arquivo.readlines()

            with open("./database/contas.txt", "w") as arquivo:
                conta_removida = False
                for linha in linhas:
                    dados = linha.strip().split(" - ")
                    if dados[0] == cpf:
                        conta_removida = True
                    else:
                        arquivo.write(linha)

                if conta_removida:
                    print(f"\033[32mConta com CPF {cpf} removida com sucesso.\033[0m")
                    return True
                else:
                    print("\033[31mConta não encontrada.\033[0m")
                    return False
        except FileNotFoundError:
            print("\033[31mArquivo contas.txt não encontrado.\033[0m")
            return False

    @staticmethod
    def atualizarConta(cpf, novoSaldoCorrente):
        try:
            with open("./database/contas.txt", "r") as arquivo:
                linhas = arquivo.readlines()

            with open("./database/contas.txt", "w") as arquivo:
                conta_atualizada = False
                for linha in linhas:
                    dados = linha.strip().split(" - ")
                    if dados[0] == cpf:
                        arquivo.write(f"{cpf} - {novoSaldoCorrente:.2f}\n")
                        conta_atualizada = True
                    else:
                        arquivo.write(linha)

                if conta_atualizada:
                    print(f"\033[32mConta com CPF {cpf} atualizada com sucesso.\033[0m")
                    return True
                else:
                    print("\033[31mConta não encontrada.\033[0m")
                    return False
        except FileNotFoundError:
            print("\033[31mArquivo contas.txt não encontrado.\033[0m")
            return False

    def obterSaldo():
        while True:
            try:
                saldo_corrente = float(input("\033[36mDigite o saldo da conta corrente: R$ \033[0m"))
                return saldo_corrente
            except ValueError:
                print("\033[31mPor favor, insira um valor numérico válido para o saldo.\033[0m")
