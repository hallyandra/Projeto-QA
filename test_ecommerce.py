# simulação de testes

usuarios = {}
carrinho = []

def cadastrar(email, senha):
    if email == "" or senha == "":
        return "erro"
    if email in usuarios:
        return "existe"
    usuarios[email] = senha
    return "ok"

def login(email, senha):
    if email in usuarios and usuarios[email] == senha:
        return "ok"
    return "erro"

def adicionar_carrinho(produto):
    carrinho.append(produto)
    return "ok"

def remover_carrinho(produto):
    if produto in carrinho:
        carrinho.remove(produto)
        return "ok"
    return "erro"

def pagamento():
    if not carrinho:
        return "vazio"
    carrinho.clear()
    return "ok"


# ---------------- TESTES ----------------

def test_cadastro_sucesso():
    assert cadastrar("teste@email.com", "123") == "ok"

def test_cadastro_erro():
    assert cadastrar("", "") == "erro"

def test_login_valido():
    cadastrar("user@email.com", "123")
    assert login("user@email.com", "123") == "ok"

def test_login_invalido():
    assert login("errado@email.com", "123") == "erro"

def test_carrinho():
    adicionar_carrinho("Mouse")
    assert "Mouse" in carrinho

def test_remover_carrinho():
    adicionar_carrinho("Teclado")
    remover_carrinho("Teclado")
    assert "Teclado" not in carrinho

def test_pagamento():
    adicionar_carrinho("Headset")
    assert pagamento() == "ok"
    assert carrinho == []