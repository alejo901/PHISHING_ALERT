
from phishing import analizar_url


# PRUEBA 1: Enlace HTTPS valido
def test_enlace_https_valido():
    resultado = analizar_url("https://www.google.com")
    assert resultado["valido"] is True


# PRUEBA 2: Identificacion del dominio
def test_identificar_dominio():
    resultado = analizar_url("https://www.google.com")
    assert resultado["dominio"] == "www.google.com"


# PRUEBA 3: Enlace vacio
def test_enlace_vacio():
    resultado = analizar_url("")
    assert resultado["valido"] is False


# PRUEBA 4: Enlace con espacios
def test_enlace_con_espacios():
    resultado = analizar_url("   ")
    assert resultado["valido"] is False


# PRUEBA 5: Valor None
def test_valor_none():
    resultado = analizar_url(None)
    assert resultado["valido"] is False


# PRUEBA 6: Valor numerico
def test_valor_numerico():
    resultado = analizar_url(12345)
    assert resultado["valido"] is False


# PRUEBA 7: Enlace sin protocolo
def test_enlace_sin_protocolo():
    resultado = analizar_url("www.google.com")
    assert resultado["valido"] is False


# PRUEBA 8: Protocolo FTP
def test_protocolo_ftp():
    resultado = analizar_url("ftp://google.com")
    assert resultado["valido"] is False


# PRUEBA 9: Deteccion de HTTP
def test_detectar_http():
    resultado = analizar_url("http://www.google.com")
    assert any("HTTP" in alerta for alerta in resultado["alertas"])


# PRUEBA 10: HTTPS sin alerta HTTP
def test_https_sin_alerta_http():
    resultado = analizar_url("https://www.google.com")
    assert not any("HTTP" in alerta for alerta in resultado["alertas"])


# PRUEBA 11: Deteccion de direccion IP
def test_detectar_direccion_ip():
    resultado = analizar_url("http://192.168.1.1")
    assert any("direccion IP" in alerta for alerta in resultado["alertas"])


# PRUEBA 12: Deteccion de login
def test_detectar_login():
    resultado = analizar_url("https://example.com/login")
    assert any("login" in alerta for alerta in resultado["alertas"])


# PRUEBA 13: Deteccion de verify
def test_detectar_verify():
    resultado = analizar_url("https://example.com/verify")
    assert any("verify" in alerta for alerta in resultado["alertas"])


# PRUEBA 14: Deteccion de account
def test_detectar_account():
    resultado = analizar_url("https://example.com/account")
    assert any("account" in alerta for alerta in resultado["alertas"])


# PRUEBA 15: Deteccion de secure
def test_detectar_secure():
    resultado = analizar_url("https://example.com/secure")
    assert any("secure" in alerta for alerta in resultado["alertas"])


# PRUEBA 16: Deteccion de password
def test_detectar_password():
    resultado = analizar_url("https://example.com/password")
    assert any("password" in alerta for alerta in resultado["alertas"])


# PRUEBA 17: Deteccion de bank
def test_detectar_bank():
    resultado = analizar_url("https://example.com/bank")
    assert any("bank" in alerta for alerta in resultado["alertas"])


# PRUEBA 18: Deteccion del caracter @
def test_detectar_caracter_arroba():
    resultado = analizar_url("https://usuario@example.com")
    assert any("caracter @" in alerta for alerta in resultado["alertas"])


# PRUEBA 19: Deteccion de varias alertas
def test_detectar_varias_alertas():
    resultado = analizar_url("http://192.168.1.1/login")
    assert len(resultado["alertas"]) >= 3


# PRUEBA 20: Enlace sin señales de alerta
def test_enlace_sin_alertas():
    resultado = analizar_url("https://www.wikipedia.org")
    assert resultado["valido"] is True
    assert resultado["alertas"] == []


# PRUEBA 21: Enlace sin dominio
def test_enlace_sin_dominio():
    resultado = analizar_url("http://")
    assert resultado["valido"] is False
    assert resultado["error"] is not None


# PRUEBA 22: Dominio con ruta
def test_dominio_con_ruta():
    resultado = analizar_url("https://www.google.com/search")
    assert resultado["dominio"] == "www.google.com"
