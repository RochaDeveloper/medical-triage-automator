# 1. Tu Base de Datos de entrada (Lista de Diccionarios)
pacientes_llegando = [
    {"nombre": "Ana", "edad": 72, "sintoma_grave": False},
    {"nombre": "Luis", "edad": 45, "sintoma_grave": True},
    {"nombre": "Carmen", "edad": 28, "sintoma_grave": False},
    {"nombre": "Jorge", "edad": 80, "sintoma_grave": True}
]

# 2. Archiveros vacíos para clasificar
sala_choque = []
sala_espera = []

def clasificar_paciente (paciente):
    if paciente["sintoma_grave"] or paciente["edad"] >= 65:
        return "Prioridad Alta"
    else:
        return "Prioridad Baja"
    
for paciente in pacientes_llegando:
    if clasificar_paciente(paciente) == "Prioridad Alta":
        sala_choque.append(paciente["nombre"])
    else: 
        sala_espera.append(paciente["nombre"])

print(f"Pacientes en sala de choque: {sala_choque}")
print(f"Pacientes en sala de espera: {sala_espera}")