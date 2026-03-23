from funcoes import calcular_total, validar_pedido


def test_calcular_total():
    assert calcular_total(2, 5) == 10
    print("Teste calcular_total: Passou!")

def test_validar_pedido():
    assert  validar_pedido("Salgado", 2, 5.0 ) == "Pedido inválido"
def test_validar_pedido_quantidade():
    assert  validar_pedido("", 1, 3.5) == "Pedido inválido"
def test_validar_pedido_valorunitario():
    assert validar_pedido("Suco", 0, 4.0) == "Pedido inválido"

def test_calcular():
    assert calcular_total(2, 10) == 20