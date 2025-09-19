from functions.uteis import *
from datetime import datetime

class Log:
    def __init__(self, mensagem, tipo="INFO"):
        self.setIdentificador()
        self.setMensagem(mensagem)
        self.setTipo(tipo)
        self.setDataHora()

    def setIdentificador(self):
        self.identificador = obterIdentificador("logs")

    def setMensagem(self, mensagem):
        mensagem = validarEntrada("Mensagem", mensagem, lambda x: len(x.strip()) > 0)
        self.mensagem = mensagem

    def setTipo(self, tipo):
        tipos_validos = ["INFO", "WARNING", "ERROR", "DEBUG"]
        if tipo not in tipos_validos:
            raise ValueError(f"Tipo inválido! Escolha entre: {', '.join(tipos_validos)}")
        self.tipo = tipo

    def setDataHora(self):
        self.data_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    def getObjeto(self):
        return {
            "Identificador": self.identificador,
            "Mensagem": self.mensagem,
            "Tipo": self.tipo,
            "DataHora": self.data_hora,
        }

    def objetoParaCadastro(self):
        return f"{self.identificador} - {self.tipo} - {self.data_hora} - {self.mensagem}"

    def salvarLog(self):
        cadastrarObjeto(self.objetoParaCadastro(), "logs")
        print(f"Log salvo: {self.objetoParaCadastro()}")
