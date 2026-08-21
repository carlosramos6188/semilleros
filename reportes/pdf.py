from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph,
)
from reportlab.lib.styles import getSampleStyleSheet
from io import BytesIO


def generar_pdf_estudiantes(datos):

    buffer = BytesIO()
    documento = SimpleDocTemplate(buffer, pagesize=letter)
    estilos = getSampleStyleSheet()
    elementos = []

    titulo = Paragraph("Reporte de Estudiantes por Semillero", estilos["Heading1"])
    elementos.append(titulo)

    tabla = [["Semillero", "Facultad", "Programa", "Docente", "Aprobados"]]

    for s in datos:
        tabla.append([
            s.nombre,
            s.programa.facultad.nombre,
            s.programa.nombre,
            s.docente_principal_nombre,
            s.total_estudiantes
        ])

    tabla_pdf = Table(tabla)
    tabla_pdf.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 1, colors.grey),
            ("BACKGROUND", (0, 1), (-1, -1), colors.beige),
            ("BOTTOMPADDING", (0, 0), (-1, 0), 12),
        ])
    )

    elementos.append(tabla_pdf)
    documento.build(elementos)

    pdf = buffer.getvalue()
    buffer.close()
    return pdf