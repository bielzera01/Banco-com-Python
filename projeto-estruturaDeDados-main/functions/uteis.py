from datetime import datetime

def removerEspacosExtremidades(palavra):
    if palavra.strip() == "":
        return False
    else:
        return palavra.strip()

def obterIdentificador(caminho):
    with open(f'database/{caminho}.txt', "r") as arquivo:
        linhas = [linha.strip() for linha in arquivo]
        if len(linhas) == 0:
            return 1
        else:
            ultimaLinha = linhas.pop(-1)
            partes = ultimaLinha.split()
            numero = partes[0]
        return int(numero) + 1
    
def cadastrarObjeto(objeto, caminho):
    with open(f'database/{caminho}.txt', 'a') as arquivo:
        arquivo.write(f"{objeto}\n")

def validarEntrada(tipo, valor, funcao_validacao):
    while not funcao_validacao(valor):
        print(f"{tipo} inválido. Tente novamente.")
        valor = input(f"Digite o {tipo.lower()}: ")
    return valor

def verificarDataNasc(data_nas):
    try:
        datetime.strptime(data_nas, "%d/%m/%Y")
    except ValueError:
        return False
    return True

def calularIdade(data_nasc):
    hoje = datetime.today()
    idade_valida = hoje.year - data_nasc.year

    if (hoje.month, hoje.day) < (data_nasc.month, data_nasc.day):
        idade_valida -= 1

    return idade_valida


def verificarIdade(idade):
    if int(idade) < 18:
        return False
    return True