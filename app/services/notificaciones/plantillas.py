"""Plantilla HTML base para los correos de COMUNIX.

Usa inline CSS (los clientes de correo ignoran las hojas de estilo externas) y
tablas de maquetación para que se vea bien en la mayoría de los clientes.
"""

from html import escape

VERDE = "#2E7D4F"
VERDE_OSCURO = "#1B5E3A"
SUBTITULO = "Junta de Acción Comunal · Vereda Potrerito"
PIE = "COMUNIX · Junta de Acción Comunal de la Vereda Potrerito"
AVISO = "Este es un mensaje automático de COMUNIX; por favor no respondas a este correo."


def _fila_detalle(etiqueta: str, valor: str, ultima: bool) -> str:
    """Una fila etiqueta/valor de la caja de detalles.

    El código de seguimiento se resalta como "chip" monoespaciado; el resto va
    como texto normal. Escapa etiqueta y valor.
    """
    margen = "0" if ultima else "0 0 14px"
    etq = escape(etiqueta)
    val = escape(valor)
    if "codig" in etiqueta.lower().replace("ó", "o"):
        valor_html = (
            "<span style=\"display:inline-block;font-family:'Courier New',monospace;"
            "font-size:16px;font-weight:bold;color:#1B5E3A;background:#E2EFE7;"
            f'border-radius:6px;padding:6px 12px;letter-spacing:2px;">{val}</span>'
        )
    else:
        valor_html = f'<span style="font-size:15px;color:#374151;">{val}</span>'
    return (
        f'<div style="margin:{margen};">'
        '<div style="font-size:12px;color:#6b7b70;text-transform:uppercase;'
        f'letter-spacing:0.5px;margin-bottom:5px;">{etq}</div>'
        f"<div>{valor_html}</div>"
        "</div>"
    )


def render_base(
    titulo: str,
    parrafos: list[str],
    cta_texto: str | None = None,
    cta_url: str | None = None,
    detalles: list[tuple[str, str]] | None = None,
) -> str:
    """HTML de un correo: encabezado con monograma, título, párrafos, caja de
    detalles opcional (con el código resaltado) y botón opcional.

    Escapa `titulo`, `parrafos`, `detalles`, `cta_texto` y `cta_url` para evitar
    inyección.
    """
    titulo_esc = escape(titulo)
    cuerpo = "".join(
        f'<p style="margin:0 0 18px;font-size:15px;line-height:1.6;color:#374151;">{escape(p)}</p>'
        for p in parrafos
    )

    caja = ""
    if detalles:
        filas = "".join(
            _fila_detalle(etq, val, ultima=(i == len(detalles) - 1))
            for i, (etq, val) in enumerate(detalles)
        )
        caja = (
            '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" '
            'style="background:#F4F8F5;border:1px solid #DCE7E0;border-radius:10px;'
            'margin:0 0 24px;">'
            f'<tr><td style="padding:16px 18px;">{filas}</td></tr></table>'
        )

    boton = ""
    if cta_texto and cta_url:
        boton = (
            '<table role="presentation" cellpadding="0" cellspacing="0"><tr>'
            f'<td align="center" style="border-radius:8px;background:{VERDE};">'
            f'<a href="{escape(cta_url)}" style="display:inline-block;padding:13px 30px;'
            'font-size:15px;font-weight:bold;color:#ffffff;text-decoration:none;'
            f'border-radius:8px;">{escape(cta_texto)}&nbsp;&rarr;</a>'
            "</td></tr></table>"
        )

    return f"""\
<!doctype html>
<html lang="es">
<body style="margin:0;padding:0;background:#eef3ef;font-family:Arial,Helvetica,sans-serif;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0"
style="background:#eef3ef;padding:28px 0;">
<tr><td align="center">
<table role="presentation" width="600" cellpadding="0" cellspacing="0"
style="background:#FFFFFF;border-radius:14px;overflow:hidden;max-width:600px;width:100%;\
border:1px solid #dde7e0;box-shadow:0 6px 20px rgba(27,94,58,0.08);">
<tr><td style="background:{VERDE};padding:24px 32px;">
<table role="presentation" cellpadding="0" cellspacing="0"><tr>
<td style="padding-right:14px;" valign="middle">
<table role="presentation" cellpadding="0" cellspacing="0"><tr>
<td align="center" valign="middle" width="44" height="44"
style="width:44px;height:44px;background:#ffffff;border-radius:50%;color:{VERDE};\
font-size:22px;font-weight:bold;font-family:Georgia,'Times New Roman',serif;">C</td>
</tr></table>
</td>
<td valign="middle">
<div style="color:#FFFFFF;font-size:22px;font-weight:bold;letter-spacing:1px;line-height:1.1;">COMUNIX</div>
<div style="color:#CDE6D6;font-size:12px;letter-spacing:0.3px;margin-top:3px;">{SUBTITULO}</div>
</td>
</tr></table>
</td></tr>
<tr><td style="height:4px;background:{VERDE_OSCURO};line-height:4px;font-size:0;">&nbsp;</td></tr>
<tr><td style="padding:32px 32px 8px;">
<h1 style="margin:0 0 16px;font-size:21px;line-height:1.3;\
color:{VERDE_OSCURO};font-weight:700;">{titulo_esc}</h1>
{cuerpo}{caja}{boton}
</td></tr>
<tr><td style="padding:22px 32px 26px;">
<div style="border-top:1px solid #E7EDE9;padding-top:16px;">
<p style="margin:0 0 6px;font-size:12px;line-height:1.5;color:#9aa5a0;">{AVISO}</p>
<p style="margin:0;font-size:12px;line-height:1.5;color:{VERDE};font-weight:bold;">{PIE}</p>
</div>
</td></tr>
</table>
</td></tr>
</table>
</body>
</html>"""
