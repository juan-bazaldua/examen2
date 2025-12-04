from app import create_app, db
from app.models import Docente, Materia, Grupo, PlanEstudio, Disponibilidad

app = create_app()

# ----------------------------------------------------------------------
# CARGA DE DATOS FASE 1 – ISC
# ----------------------------------------------------------------------

docentes_fase1 = [
    {"nombre": "Juan Pérez", "horas": 20},
    {"nombre": "María López", "horas": 25},
    {"nombre": "Carlos Hernández", "horas": 30},
    {"nombre": "Ana Torres", "horas": 18},
]

materias_fase1 = [
    {"nombre": "Programación I", "semestre": 1, "horas": 5},
    {"nombre": "Matemáticas I", "semestre": 1, "horas": 4},
    {"nombre": "Fundamentos de Redes", "semestre": 2, "horas": 4},
    {"nombre": "Estructura de Datos", "semestre": 3, "horas": 5},
    {"nombre": "Bases de Datos", "semestre": 3, "horas": 4},
    {"nombre": "Arquitectura de Computadoras", "semestre": 2, "horas": 4},
]

grupos_fase1 = [
    {"nombre": "1A", "semestre": 1, "alumnos": 30},
    {"nombre": "1B", "semestre": 1, "alumnos": 32},
    {"nombre": "2A", "semestre": 2, "alumnos": 29},
    {"nombre": "3A", "semestre": 3, "alumnos": 31},
]

planes_fase1 = [
    {"carrera": "Ingeniería en Sistemas Computacionales", "clave": "ISC-2024"},
]

disponibilidades_fase1 = [
    {"docente": "Juan Pérez", "dia": "Lunes", "hora": "7-9"},
    {"docente": "Juan Pérez", "dia": "Martes", "hora": "11-13"},
    {"docente": "María López", "dia": "Miércoles", "hora": "9-11"},
    {"docente": "Carlos Hernández", "dia": "Jueves", "hora": "8-10"},
    {"docente": "Ana Torres", "dia": "Viernes", "hora": "10-12"},
]


# ----------------------------------------------------------------------
# PROCESO DE INSERCIÓN
# ----------------------------------------------------------------------
with app.app_context():

    print("===== Eliminando datos anteriores =====")
    db.drop_all()
    db.create_all()

    print("===== Insertando planes de estudio =====")
    for p in planes_fase1:
        plan = PlanEstudio(**p)
        db.session.add(plan)

    print("===== Insertando docentes =====")
    for d in docentes_fase1:
        doc = Docente(**d)
        db.session.add(doc)

    print("===== Insertando materias =====")
    for m in materias_fase1:
        mat = Materia(**m)
        db.session.add(mat)

    print("===== Insertando grupos =====")
    for g in grupos_fase1:
        grupo = Grupo(**g)
        db.session.add(grupo)

    print("===== Insertando disponibilidades =====")
    for disp in disponibilidades_fase1:
        docente = Docente.query.filter_by(nombre=disp["docente"]).first()
        if docente:
            nueva = Disponibilidad(
                docente_id=docente.id,
                dia=disp["dia"],
                hora=disp["hora"]
            )
            db.session.add(nueva)

    db.session.commit()

    print("===== DATOS CARGADOS CORRECTAMENTE =====")
