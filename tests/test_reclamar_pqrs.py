"""Reclamar PQRS: vincular a la cuenta las radicadas sin sesión cuyo correo coincide."""

from tests.conftest import cabecera_de


def _radicar_sin_sesion(client, email, *, anonima=False, asunto="Vía dañada"):
    """Radica una PQRS sin sesión iniciada con un correo de contacto dado."""
    datos = {
        "tipo": "Queja",
        "asunto": asunto,
        "descripcion": "Hueco grande en la vía principal",
        "es_anonima": anonima,
        "nombre_contacto": "Vecino",
        "email_contacto": email,
    }
    respuesta = client.post("/api/pqrs", json=datos)
    assert respuesta.status_code == 201, respuesta.text
    return respuesta.json()


def test_reclamables_lista_las_que_coinciden_por_correo(client, ciudadano):
    _radicar_sin_sesion(client, ciudadano.email, asunto="Mía sin sesión")
    reclamables = client.get("/api/pqrs/reclamables", headers=cabecera_de(ciudadano))
    assert reclamables.status_code == 200
    datos = reclamables.json()
    assert len(datos) == 1
    assert datos[0]["asunto"] == "Mía sin sesión"


def test_reclamables_ignora_mayusculas_del_correo(client, ciudadano):
    _radicar_sin_sesion(client, ciudadano.email.upper())
    reclamables = client.get("/api/pqrs/reclamables", headers=cabecera_de(ciudadano)).json()
    assert len(reclamables) == 1


def test_reclamar_vincula_las_pqrs_a_la_cuenta(client, ciudadano):
    _radicar_sin_sesion(client, ciudadano.email)

    resultado = client.post("/api/pqrs/reclamar", headers=cabecera_de(ciudadano))
    assert resultado.status_code == 200
    assert resultado.json()["reclamadas"] == 1

    # Ahora aparece en "Mis PQRS" y ya no queda como reclamable.
    mias = client.get("/api/pqrs/mias", headers=cabecera_de(ciudadano)).json()
    assert len(mias) == 1
    assert client.get("/api/pqrs/reclamables", headers=cabecera_de(ciudadano)).json() == []


def test_no_reclama_las_de_otro_correo(client, ciudadano):
    _radicar_sin_sesion(client, "otra.persona@test.com")

    assert client.get("/api/pqrs/reclamables", headers=cabecera_de(ciudadano)).json() == []
    assert client.post("/api/pqrs/reclamar", headers=cabecera_de(ciudadano)).json()["reclamadas"] == 0
    assert client.get("/api/pqrs/mias", headers=cabecera_de(ciudadano)).json() == []


def test_no_reclama_anonimas_aunque_traigan_correo(client, ciudadano):
    _radicar_sin_sesion(client, ciudadano.email, anonima=True)
    assert client.get("/api/pqrs/reclamables", headers=cabecera_de(ciudadano)).json() == []


def test_reclamables_requiere_sesion(client):
    assert client.get("/api/pqrs/reclamables").status_code == 401
    assert client.post("/api/pqrs/reclamar").status_code == 401
