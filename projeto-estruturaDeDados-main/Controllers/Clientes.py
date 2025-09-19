from Controllers.Log import Log
from functions.uteis import *
from functions.validadorCPF import validadorCPF
from functions.validadorCEP import validadorCEP
import re

class Clientes:
    def __init__(self, identificador, cpf, nome, dataNasc, cep):
        self.setIdentificador(identificador)
        self.setCPF(cpf)
        self.setNome(nome)
        self.setIdade(dataNasc)
        self.setCEP(cep)

    # Métodos set para definição de atributos
    def setIdentificador(self, identificador):
        self.idendificador = obterIdentificador('clientes')

    def setNome(self, nome):
        nome = validarEntrada("Nome", nome, removerEspacosExtremidades)
        self.nome = nome

    def setCPF(self, cpf):
        cpf = validarEntrada("CPF", cpf, validadorCPF)
        self.cpf = re.sub(r'[.\-]', '', cpf)

    def setIdade(self, dataNasc):
        while True:
            dataNasc = validarEntrada("Data de Nascimento", dataNasc, verificarDataNasc)
            self.dataNasc = dataNasc  
            data_nasc_obj = datetime.strptime(dataNasc, "%d/%m/%Y")
            
            idade = calularIdade(data_nasc_obj)
            
            if idade >= 18:
                self.idade = idade
                break
            else:
                print(f"A idade calculada é {idade}. A idade deve ser maior ou igual a 18. Tente novamente.")
                dataNasc = input("Digite a nova data de nascimento (dd/mm/yyyy): ")

    def setCEP(self, cep):
        cep = validarEntrada("CEP", cep, validadorCEP)
        self.cep = cep

    # Métodos get para recuperar dados
    def getIdentificador(self):
        return self.idendificador
    
    def getCPF(self):
        return self.cpf

    def getNome(self):
        return self.nome   
    
    def getIdade(self):
        return self.idade

    def getDataNasc(self):
        return self.dataNasc

    def getCEP(self):
        return self.cep  

    # Método getObjeto: Retorna todos os dados do objeto em formato de dicionário
    def getObjeto(self):
        return {
            "Identificador": self.getIdentificador(),
            "Nome": self.getNome(),
            "Idade": self.getIdade(),
            "Data de Nascimento": self.getDataNasc(),
            "CEP": self.getCEP(),
        }
    
    def objetoParaCadastro(self):
        return f"{self.getIdentificador()} - {self.getNome()} - {self.getCPF()} - {self.getIdade()} - {self.getDataNasc()} -  {self.getCEP()}"

    # Métodos para cadastrar, atualizar e excluir clientes:
    def cadastrarCliente(self):
        if self.consultarClientePorCPF(self.getCPF()):
            print("\033[31mCPF já cadastrado. Cadastro não realizado.\033[0m")
            return
        
        cadastrarObjeto(self.objetoParaCadastro(), "clientes")
        log = Log(mensagem=f"Cliente {self.getNome()} cadastrado com sucesso.", tipo="INFO")
        log.salvarLog()

    @staticmethod
    def atualizarClientePorCPF(cpf, novo_nome=None, novo_cpf=None, nova_data_nasc=None, novo_cep=None):
        cpf = re.sub(r'[.\-]', '', cpf)

        try:
            with open("./database/clientes.txt", "r") as arquivo:
                linhas = arquivo.readlines()

            with open("./database/clientes.txt", "w") as arquivo:
                cliente_atualizado = False
                for linha in linhas:
                    dados = linha.strip().split(" - ")
                    if dados[2] == cpf:
                        cliente_atualizado = True

                        if novo_nome:
                            novo_nome = validarEntrada("Nome", novo_nome, removerEspacosExtremidades)
                            dados[1] = novo_nome
                        if novo_cpf:
                            novo_cpf = validarEntrada("CPF", novo_cpf, validadorCPF)
                            novo_cpf = re.sub(r'[.\-]', '', novo_cpf)
                            dados[2] = novo_cpf
                        if nova_data_nasc:
                            nova_data_nasc = validarEntrada("Data de Nascimento", nova_data_nasc, verificarDataNasc)
                            dados[4] = nova_data_nasc
                        if novo_cep:
                            novo_cep = validarEntrada("CEP", novo_cep, validadorCEP)
                            dados[5] = novo_cep
                        
                        linha_atualizada = " - ".join(dados) + "\n"
                        arquivo.write(linha_atualizada)
                    else:
                        arquivo.write(linha)

                if cliente_atualizado:
                    log = Log(mensagem=f"Cliente com CPF {cpf} atualizado com sucesso.", tipo="INFO")
                    log.salvarLog()
                    return True
                else:
                    log = Log(mensagem=f"Cliente com CPF {cpf} não encontrado para atualização.", tipo="WARNING")
                    log.salvarLog()
                    return False
        except FileNotFoundError:
            print("\033[31mArquivo de clientes não encontrado. Verifique se há dados cadastrados.\033[0m")
            log = Log(mensagem="Erro: Arquivo de clientes não encontrado para atualização.", tipo="ERROR")
            log.salvarLog()
            return False

    
    @staticmethod
    def consultarClientePorCPF(cpf):
        cpf = re.sub(r'[.\-]', '', cpf)
        try:
            with open("./database/clientes.txt", "r") as arquivo:
                for linha in arquivo:
                    dados = linha.strip().split(" - ")
                    if dados[2] == cpf:  
                        log = Log(mensagem=f"Cliente com CPF {cpf} encontrado.", tipo="INFO")
                        log.salvarLog()
                        return dados
            log = Log(mensagem=f"Cliente com CPF {cpf} não encontrado.", tipo="WARNING")
            log.salvarLog()
            return None  
        except FileNotFoundError:
            print("\033[31mArquivo de clientes não encontrado. Verifique se há dados cadastrados.\033[0m")
            log = Log(mensagem="Erro: Arquivo de clientes não encontrado.", tipo="ERROR")
            log.salvarLog()
            return None

    @staticmethod
    def removerClientePorCPF(cpf):
        cpf = re.sub(r'[.\-]', '', cpf) 

        try:
            with open("./database/clientes.txt", "r") as arquivo:
                linhas = arquivo.readlines()

            with open("./database/clientes.txt", "w") as arquivo:
                cliente_removido = False
                for linha in linhas:
                    dados = linha.strip().split(" - ")
                    if dados[2] == cpf:  
                        cliente_removido = True
                    else:
                        arquivo.write(linha)

                if cliente_removido:
                    log = Log(mensagem=f"Cliente com CPF {cpf} removido com sucesso.", tipo="INFO")
                    log.salvarLog()
                    return True
                else:
                    log = Log(mensagem=f"Cliente com CPF {cpf} não encontrado para remoção.", tipo="WARNING")
                    log.salvarLog()
                    return False
        except FileNotFoundError:
            print("\033[31mArquivo de clientes não encontrado. Verifique se há dados cadastrados.\033[0m")
            log = Log(mensagem="Erro: Arquivo de clientes não encontrado para remoção.", tipo="ERROR")
            log.salvarLog()
            return False
        