from Controllers.Log import Log
from functions.uteis import *

class Agencias:
    def __init__(self, identificador, nome, banco, codigo, localidade, codigo_banco=None):
        self.setIdentificador(identificador)
        self.setNome(nome)
        self.setBanco(banco)
        self.setCodigo(codigo)
        self.setLocalidade(localidade)
        self.setCodigoBanco(codigo_banco)  

    # Métodos set para definição de atributos
    def setIdentificador(self, identificador):
        self.idendificador = obterIdentificador('agencias')

    def setNome(self, nome):
        nome = validarEntrada("Nome", nome, removerEspacosExtremidades)
        self.nome = nome

    def setCodigo(self, codigo):
        codigo = validarEntrada("Codigo", codigo, removerEspacosExtremidades)
        self.codigo = codigo

    def setBanco(self, banco):
        bancos = self.listarBancosCadastrados()  
        nome_banco = None
        for b in bancos:
            if b["codigo"] == banco:
                nome_banco = b["nome"]
                break

        if nome_banco:
            self.banco = nome_banco
        else:
            banco = validarEntrada("Banco", banco, removerEspacosExtremidades)
            self.banco = banco

    def setLocalidade(self, localidade):
        localidade = validarEntrada("Localidade", localidade, removerEspacosExtremidades)
        self.localidade = localidade

    def setCodigoBanco(self, codigo_banco):
        self.codigo_banco = codigo_banco

    # Métodos get para recuperar dados
    def getIdentificador(self):
        return self.idendificador

    def getNome(self):
        return self.nome

    def getCodigo(self):
        return self.codigo

    def getBanco(self):
        return self.banco

    def getLocalidade(self):
        return self.localidade

    def getCodigoBanco(self):
        return self.codigo_banco  # Retorna o código do banco

    # Método getObjeto: Retorna todos os dados do objeto em formato de dicionário
    def getObjeto(self):
        return {
            "Identificador": self.getIdentificador(),
            "Nome": self.getNome(),
            "Codigo da agência": self.getCodigo(),
            "Banco": self.getBanco(),
            "Codigo Banco": self.getCodigoBanco(), 
            "Localidade": self.getLocalidade()
        }

    def objetoParaCadastro(self):
        return f"{self.getIdentificador()} - {self.getNome()} - {self.getCodigo()} - {self.getBanco()} - {self.getCodigoBanco()} - {self.getLocalidade()}"

    # Métodos para cadastrar, consultar, atualizar e excluir agências:
    def cadastrarAgencia(self):
        if self.consultarAgenciaPorCodigo(self.getCodigo()):
            print("\033[31mCódigo já cadastrado. Cadastro não realizado.\033[0m")
            return

        cadastrarObjeto(self.objetoParaCadastro(), "agencias")
        log = Log(mensagem=f"Agência {self.getNome()} cadastrada com sucesso.", tipo="INFO")
        log.salvarLog()

    @staticmethod
    def atualizarAgenciaPorCodigo(codigo, novo_nome=None, novo_banco=None, nova_localidade=None):
        codigo = codigo.strip()

        try:
            with open("./database/agencias.txt", "r") as arquivo:
                linhas = arquivo.readlines()

            with open("./database/agencias.txt", "w") as arquivo:
                agencia_atualizada = False
                for linha in linhas:
                    dados = linha.strip().split(" - ")
                    if dados[2] == codigo:
                        agencia_atualizada = True

                        if novo_nome:
                            novo_nome = validarEntrada("Nome", novo_nome, removerEspacosExtremidades)
                            dados[1] = novo_nome
                        if novo_banco:
                            novo_banco = validarEntrada("Banco", novo_banco, removerEspacosExtremidades)
                            dados[3] = novo_banco
                        if nova_localidade:
                            nova_localidade = validarEntrada("Localidade", nova_localidade, removerEspacosExtremidades)
                            dados[4] = nova_localidade
                        
                        linha_atualizada = " - ".join(dados) + "\n"
                        arquivo.write(linha_atualizada)
                    else:
                        arquivo.write(linha)

                if agencia_atualizada:
                    log = Log(mensagem=f"Agência com código {codigo} atualizada com sucesso.", tipo="INFO")
                    log.salvarLog()
                    return True
                else:
                    log = Log(mensagem=f"Agência com código {codigo} não encontrada para atualização.", tipo="WARNING")
                    log.salvarLog()
                    return False
        except FileNotFoundError:
            print("\033[31mArquivo de agências não encontrado. Verifique se há dados cadastrados.\033[0m")
            log = Log(mensagem="Erro: Arquivo de agências não encontrado para atualização.", tipo="ERROR")
            log.salvarLog()
            return False

    @staticmethod
    def consultarAgenciaPorCodigo(codigo):
        codigo = codigo.strip()
        try:
            with open("./database/agencias.txt", "r") as arquivo:
                for linha in arquivo:
                    dados = linha.strip().split(" - ")
                    if dados[2] == codigo:
                        log = Log(mensagem=f"Agência com código {codigo} encontrada.", tipo="INFO")
                        log.salvarLog()
                        return dados
            log = Log(mensagem=f"Agência com código {codigo} não encontrada.", tipo="WARNING")
            log.salvarLog()
            return None
        except FileNotFoundError:
            print("\033[31mArquivo de agências não encontrado. Verifique se há dados cadastrados.\033[0m")
            log = Log(mensagem="Erro: Arquivo de agências não encontrado.", tipo="ERROR")
            log.salvarLog()
            return None

    @staticmethod
    def removerAgenciaPorCodigo(codigo):
        codigo = codigo.strip()

        try:
            with open("./database/agencias.txt", "r") as arquivo:
                linhas = arquivo.readlines()

            with open("./database/agencias.txt", "w") as arquivo:
                agencia_removida = False
                for linha in linhas:
                    dados = linha.strip().split(" - ")
                    if dados[2] == codigo:
                        agencia_removida = True
                    else:
                        arquivo.write(linha)

                if agencia_removida:
                    log = Log(mensagem=f"Agência com código {codigo} removida com sucesso.", tipo="INFO")
                    log.salvarLog()
                    return True
                else:
                    log = Log(mensagem=f"Agência com código {codigo} não encontrada para remoção.", tipo="WARNING")
                    log.salvarLog()
                    return False
        except FileNotFoundError:
            print("\033[31mArquivo de agências não encontrado. Verifique se há dados cadastrados.\033[0m")
            log = Log(mensagem="Erro: Arquivo de agências não encontrado para remoção.", tipo="ERROR")
            log.salvarLog()
            return False
        
    @staticmethod
    def listarBancosCadastrados():
        bancos = []
        try:
            with open("./database/bancos.txt", "r") as arquivo:
                for linha in arquivo:
                    dados = linha.strip().split(" - ")
                    if len(dados) >= 2: 
                        codigo_banco = dados[-1].strip()
                        nome_banco = dados[1].strip()
                        bancos.append({"codigo": codigo_banco, "nome": nome_banco})
            if bancos:
                return bancos
            else:
                print("\033[33mNenhum banco encontrado no arquivo.\033[0m")
                return []
        except FileNotFoundError:
            print("\033[31mArquivo de bancos não encontrado. Verifique se há dados cadastrados.\033[0m")
            return []
