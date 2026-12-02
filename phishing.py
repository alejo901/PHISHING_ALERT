
import re
from urllib.parse import urlparse


def analizar_url(enlace):
    """
    Analiza un enlace e identifica posibles señales de phishing.
    """

    if not isinstance(enlace, str) or not enlace.strip():
        return {
            "valido": False,
            "dominio": None,
            "alertas": [],
            "error": "No introdujiste ningun enlace."
        }

    enlace = enlace.strip()

    if not re.match(r"^https?://", enlace, re.IGNORECASE):
        return {
            "valido": False,
            "dominio": None,
            "alertas": [],
            "error": "El enlace no tiene un formato valido."
        }

    datos = urlparse(enlace)
    dominio = datos.hostname

    if not dominio:
        return {
            "valido": False,
            "dominio": None,
            "alertas": [],
            "error": "No se pudo identificar el dominio."
        }

    alertas = []

    if datos.scheme.lower() == "http":
        alertas.append(
            "El enlace utiliza HTTP y no HTTPS."
        )

    if re.fullmatch(r"\d{1,3}(?:\.\d{1,3}){3}", dominio):
        alertas.append(
            "El enlace utiliza una direccion IP en lugar de un dominio."
        )

    palabras_sospechosas = [
        "login", "verify", "account",
        "secure", "password", "bank"
    ]

    for palabra in palabras_sospechosas:
        if palabra in enlace.lower():
            alertas.append(
                f"Se encontro una palabra que requiere atencion: {palabra}"
            )

    if "@" in enlace:
        alertas.append(
            "El enlace contiene el caracter @, que puede ocultar el destino real."
        )

    return {
        "valido": True,
        "dominio": dominio,
        "alertas": alertas,
        "error": None
    }
