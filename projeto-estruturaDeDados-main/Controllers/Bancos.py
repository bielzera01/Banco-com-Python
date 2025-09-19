from Controllers.Log import Log
from functions.uteis import *

class Bancos:
    def __init__(self, identificador, nome, localidade, codigo):
        self.setIdentificador(identificador)
        self.setNome(nome)
        self.setLocalidade(localidade)
        self.setCodigo(codigo)

    # Métodos set para definição de atributos
    def setIdentificador(self, identificador):
        self.identificador = obterIdentificador('bancos')

    def setNome(self, nome):
        nome = validarEntrada("Nome", nome, removerEspacosExtremidades)
        self.nome = nome

    def setLocalidade(self, localidade):
        localidade = validarEntrada("Localidade", localidade, removerEspacosExtremidades)
        self.localidade = localidade

    def setCodigo(self, codigo):
        self.codigo = codigo


    # Métodos get para recuperar dados
    def getIdentificador(self):
        return self.identificador

    def getNome(self):
        return self.nome

    def getLocalidade(self):
        return self.localidade

    def getCodigo(self):
        return self.codigo

    # Método getObjeto: Retorna todos os dados do banco em formato de dicionário
    def getObjeto(self):
        return {
            "Identificador": self.getIdentificador(),
            "Nome": self.getNome(),
            "Localidade": self.getLocalidade(),
            "Código": self.getCodigo()
        }

    def objetoParaCadastro(self):
        return f"{self.getIdentificador()} - {self.getNome()} - {self.getLocalidade()} - {self.getCodigo()}"

    # Métodos para cadastrar, consultar, atualizar e excluir bancos:
    def cadastrarBanco(self):
        if self.consultarBancoPorCodigo(self.getCodigo()):
            print("\033[31mCódigo já cadastrado. Cadastro não realizado.\033[0m")
            return
        
        cadastrarObjeto(self.objetoParaCadastro(), "bancos")
        log = Log(mensagem=f"Banco {self.getNome()} cadastrado com sucesso.", tipo="INFO")
        log.salvarLog()

    def atualizarBancoPorCodigo(self, codigo, novo_nome=None, nova_localidade=None, novo_codigo=None):
        codigo = codigo.strip()

        try:
            with open("./database/bancos.txt", "r") as arquivo:
                linhas = arquivo.readlines()

            with open("./database/bancos.txt", "w") as arquivo:
                banco_atualizado = False
                for linha in linhas:
                    dados = linha.strip().split(" - ")
                    if dados[3] == codigo: 
                        banco_atualizado = True

                        if novo_nome:
                            novo_nome = validarEntrada("Nome", novo_nome, removerEspacosExtremidades)
                            dados[1] = novo_nome
                        if nova_localidade:
                            nova_localidade = validarEntrada("Localidade", nova_localidade, removerEspacosExtremidades)
                            dados[2] = nova_localidade
                        if novo_codigo:
                            novo_codigo = validarEntrada("Código", novo_codigo, removerEspacosExtremidades)
                            dados[3] = novo_codigo

                        linha_atualizada = " - ".join(dados) + "\n"
                        arquivo.write(linha_atualizada)
                    else:
                        arquivo.write(linha)

                if banco_atualizado:
                    log = Log(mensagem=f"Banco com código {codigo} atualizado com sucesso.", tipo="INFO")
                    log.salvarLog()
                    return True
                else:
                    log = Log(mensagem=f"Banco com código {codigo} não encontrado para atualização.", tipo="WARNING")
                    log.salvarLog()
                    return False
        except FileNotFoundError:
            print("\033[31mArquivo de bancos não encontrado. Verifique se há dados cadastrados.\033[0m")
            log = Log(mensagem="Erro: Arquivo de bancos não encontrado para atualização.", tipo="ERROR")
            log.salvarLog()
            return False

    @staticmethod
    def consultarBancoPorCodigo(codigo):
        codigo = codigo.strip()
        try:
            with open("./database/bancos.txt", "r") as arquivo:
                for linha in arquivo:
                    dados = linha.strip().split(" - ")
                    if dados[3] == codigo: 
                        log = Log(mensagem=f"Banco com código {codigo} encontrado.", tipo="INFO")
                        log.salvarLog()
                        return dados
            log = Log(mensagem=f"Banco com código {codigo} não encontrado.", tipo="WARNING")
            log.salvarLog()
            return None
        except FileNotFoundError:
            print("\033[31mArquivo de bancos não encontrado. Verifique se há dados cadastrados.\033[0m")
            log = Log(mensagem="Erro: Arquivo de bancos não encontrado.", tipo="ERROR")
            log.salvarLog()
            return None

    @staticmethod
    def removerBancoPorCodigo(codigo):
        codigo = codigo.strip()

        try:
            with open("./database/bancos.txt", "r") as arquivo:
                linhas = arquivo.readlines()

            with open("./database/bancos.txt", "w") as arquivo:
                banco_removido = False
                for linha in linhas:
                    dados = linha.strip().split(" - ")
                    if dados[3] == codigo: 
                        banco_removido = True
                    else:
                        arquivo.write(linha)

                if banco_removido:
                    log = Log(mensagem=f"Banco com código {codigo} removido com sucesso.", tipo="INFO")
                    log.salvarLog()
                    return True
                else:
                    log = Log(mensagem=f"Banco com código {codigo} não encontrado para remoção.", tipo="WARNING")
                    log.salvarLog()
                    return False
        except FileNotFoundError:
            print("\033[31mArquivo de bancos não encontrado. Verifique se há dados cadastrados.\033[0m")
            log = Log(mensagem="Erro: Arquivo de bancos não encontrado para remoção.", tipo="ERROR")
            log.salvarLog()
            return False
