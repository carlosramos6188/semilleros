from io import BytesIO
from openpyxl import Workbook
from openpyxl.styles import Font


def generar_excel_estudiantes(semilleros):

    libro = Workbook()
    hoja = libro.active
    hoja.title = "Estudiantes por Semillero"

    encabezados = [
        "Semillero",
        "Facultad",
        "Programa",
        "Docente",
        "Estudiantes Aprobados"
    ]

    for columna, encabezado in enumerate(encabezados, start=1):
        celda = hoja.cell(row=1, column=columna)
        celda.value = encabezado
        celda.font = Font(bold=True)

    fila = 2

    for semillero in semilleros:
        hoja.cell(row=fila, column=1).value = semillero.nombre
        hoja.cell(row=fila, column=2).value = semillero.programa.facultad.nombre
        hoja.cell(row=fila, column=3).value = semillero.programa.nombre
        hoja.cell(row=fila, column=4).value = semillero.docente_principal_nombre
        hoja.cell(row=fila, column=5).value = semillero.total_estudiantes
        fila += 1

    buffer = BytesIO()
    libro.save(buffer)
    buffer.seek(0)
    return buffer.getvalue()