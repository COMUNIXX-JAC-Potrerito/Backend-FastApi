"""Pruebas de la plantilla HTML base de los correos."""

from app.services.notificaciones.plantillas import render_base


def test_render_base_incluye_contenido_y_boton():
    html = render_base("Hola", ["Línea uno"], cta_texto="Abrir", cta_url="https://x.test")
    assert "Hola" in html
    assert "Línea uno" in html
    assert "https://x.test" in html
    assert "Abrir" in html


def test_render_base_escapa_html():
    html = render_base("<script>x</script>", ["a & b"])
    assert "<script>" not in html
    assert "&amp; b" in html


def test_render_base_sin_boton_no_incluye_cta():
    html = render_base("Solo texto", ["Cuerpo"])
    assert "Cuerpo" in html
    # Sin cta_url no debe haber un enlace de acción.
    assert "href" not in html


def test_render_base_incluye_subtitulo_y_aviso_no_responder():
    html = render_base("Hola", ["Cuerpo"])
    # Encabezado con subtítulo de la JAC.
    assert "Junta de Acción Comunal · Vereda Potrerito" in html
    # Pie con el aviso de correo automático.
    assert "no respondas" in html.lower()


def test_render_base_detalles_resalta_codigo():
    html = render_base(
        "Hola",
        ["Cuerpo"],
        detalles=[("Tipo", "Petición"), ("Código de seguimiento", "ABC123DEF0")],
    )
    assert "Tipo" in html
    assert "Petición" in html
    assert "ABC123DEF0" in html
    # El código va resaltado como "chip" monoespaciado.
    assert "monospace" in html


def test_render_base_detalles_escapa_html():
    html = render_base("Hola", ["Cuerpo"], detalles=[("Dato", "<b>x</b>")])
    assert "<b>x</b>" not in html
    assert "&lt;b&gt;x&lt;/b&gt;" in html


def test_render_base_sin_detalles_no_incluye_caja():
    html = render_base("Hola", ["Cuerpo"])
    # Sin detalles no debe aparecer la etiqueta de la caja.
    assert "Código de seguimiento" not in html
