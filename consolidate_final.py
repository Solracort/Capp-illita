#!/usr/bin/env python3
import json

# Cargar JSON actual
with open('/Users/cortiz-s/capp-illita/public/data/2026/malaga/semana-santa.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Consolidar por número de día
consolidated = {}

for day_data in data['days']:
    day_num = day_data['day']
    
    if day_num not in consolidated:
        consolidated[day_num] = day_data
    else:
        # Agregar cofradías evitando duplicadas
        for cofradia in day_data['cofradia']:
            is_duplicate = any(
                c['name'].lower() == cofradia['name'].lower()
                for c in consolidated[day_num]['cofradia']
            )
            if not is_duplicate:
                consolidated[day_num]['cofradia'].append(cofradia)

# Crear estructura final con 7 días
final_data = {
    "year": 2026,
    "city": "Málaga",
    "days": []
}

# Días en orden
day_mapping = {
    1: {"date": "Domingo, 29 de Marzo"},
    2: {"date": "Lunes, 30 de Marzo"},
    3: {"date": "Martes, 31 de Marzo"},
    4: {"date": "Miércoles, 1 de Abril"},
    5: {"date": "Jueves, 2 de Abril"},
    6: {"date": "Viernes, 3 de Abril"},
    7: {"date": "Domingo, 5 de Abril"},
}

# Agregar todos los días en orden
for day_num in range(1, 8):
    if day_num in consolidated:
        final_data['days'].append(consolidated[day_num])
    else:
        # Agregar día vacío
        final_data['days'].append({
            "day": day_num,
            "date": day_mapping[day_num]["date"],
            "cofradia": []
        })

# Guardar
with open('/Users/cortiz-s/capp-illita/public/data/2026/malaga/semana-santa.json', 'w', encoding='utf-8') as f:
    json.dump(final_data, f, ensure_ascii=False, indent=2)

print("✅ Datos consolidados - 7 días de Semana Santa")
print("\nResumen final:")
total = 0
for day in final_data['days']:
    total += len(day['cofradia'])
    print(f"  • Día {day['day']}: {day['date']} - {len(day['cofradia'])} cofradías")

print(f"\nTotal: {total} cofradías")
