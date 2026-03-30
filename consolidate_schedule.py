#!/usr/bin/env python3
import json

# Cargar JSON actual
with open('/Users/cortiz-s/capp-illita/public/data/2026/malaga/semana-santa.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Consolidad por día (agrupar duplicados)
consolidated = {}

for day_data in data['days']:
    day_key = day_data['day']
    
    if day_key not in consolidated:
        consolidated[day_key] = {
            "day": day_data['day'],
            "date": day_data['date'],
            "cofradia": []
        }
    
    # Añadir cofradías evitando duplicadas exactas
    for cofradia in day_data['cofradia']:
        # Evitar agregar la línea de encabezado
        if "SALIDA TRIBUNA TORRE SUR CATEDRAL ENCIERRO" in cofradia['name']:
            continue
            
        # Evitar duplicadas por nombre
        is_duplicate = any(
            c['name'].lower() == cofradia['name'].lower() 
            for c in consolidated[day_key]['cofradia']
        )
        if not is_duplicate:
            consolidated[day_key]['cofradia'].append(cofradia)

# Convertir a lista ordenada por día
final_data = {
    "year": 2026,
    "city": "Málaga",
    "days": [consolidated[k] for k in sorted(consolidated.keys())]
}

# Verificar que todas las cofradías tengan horarios
total_without_times = 0
for day in final_data['days']:
    for cofradia in day['cofradia']:
        if not cofradia['times']:
            print(f"⚠️ SIN HORARIO: {cofradia['name'][:60]}...")
            total_without_times += 1

# Guardar
with open('/Users/cortiz-s/capp-illita/public/data/2026/malaga/semana-santa.json', 'w', encoding='utf-8') as f:
    json.dump(final_data, f, ensure_ascii=False, indent=2)

print("\n✅ Datos consolidados")
print(f"\nResumen final:")
total_cofradias = 0
for day in final_data['days']:
    total_cofradias += len(day['cofradia'])
    print(f"  • {day['date']}: {len(day['cofradia'])} cofradías")

print(f"\nTotal: {total_cofradias} cofradías")
if total_without_times > 0:
    print(f"⚠️ {total_without_times} cofradías sin horarios")
