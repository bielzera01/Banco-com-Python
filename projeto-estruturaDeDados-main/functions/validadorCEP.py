import re

def validadorCEP(cep):
    cep = cep.strip()

    # Verifica se o CEP tem o formato válido com ou sem hífen
    if re.fullmatch(r"\d{5}-?\d{3}", cep):
        return True
    else:
        return False