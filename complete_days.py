#!/usr/bin/env python3
import json

# Cargar datos
with open('/Users/cortiz-s/capp-illita/public/data/2026/malaga/semana-santa.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Mapeo de todos los días
all_days = {
    1: {"date": "Domingo, 29 de Marzo", "day": 1},
    2: {"date": "Lunes, 30 de Marzo", "day": 2},
    3: {"date": "Martes, 31 de Marzo", "day": 3},
    4: {"date": "Miércoles, 1 de Abril", "day": 4},
    5: {"date": "Jueves, 2 de Abril", "day": 5},
    6: {"date": "Viernes, 3 de Abril", "day": 6},
    7: {"date": "Sábado, 4 de Abril", "day": 7},
    8: {"date": "Domingo, 5 de Abril", "day": 8},
}

# Crear diccionario de días actuales
existing_days = {d['day']: d for d in data['days']}

# Crear estructura completa
complete_days = []
for day_num in range(1, 9):
    if day_num in existing_days:
        complete_days.append(existing_days[day_num])
    else:
        # Agregar día vacío
        complete_days.append({
            "day": day_num,
            "date": all_days[day_num]["date"],
            "cofradia": []
        })

# Actualizar datos
data['days'] = complete_days

# Guardar
with open('/Users/cortiz-s/capp-illita/public/data/2026/malaga/semana-santa.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("✅ Estructura de 8 días completada")
print("\nDías en JSON:")
for day in data['days']:
    cofradias_count = len(day['cofradia'])
    print(f"  Día {day['day']}: {day['date']} - {cofradias_count} cofradías")
