#!/usr/bin/env python3
import json

# Cargar JSON actual
with open('/Users/cortiz-s/capp-illita/public/data/2026/malaga/semana-santa.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Consolidar: agrupar cofradías por día, eliminando duplicados
consolidated = {
    "year": 2026,
    "city": "Málaga",
    "days": {}
}

for day_data in data['days']:
    day_key = f"{day_data['day']}"
    
    if day_key not in consolidated['days']:
        consolidated['days'][day_key] = {
            "day": day_data['day'],
            "date": day_data['date'],
            "cofradia": []
        }
    
    # Añadir cofradías evitando exactas duplicadas
    for cofradia in day_data['cofradia']:
        is_duplicate = any(
            c['name'] == cofradia['name'] 
            for c in consolidated['days'][day_key]['cofradia']
        )
        if not is_duplicate and cofradia['name'] != "COFRADÍAS Y HERMANDADES SALIDA TRIBUNA TORRE SUR CATEDRAL ENCIERRO":
            consolidated['days'][day_key]['cofradia'].append(cofradia)

# Convertir de vuelta a lista ordenada
final_data = consolidated.copy()
final_data['days'] = [consolidated['days'][k] for k in sorted(consolidated['days'].keys(), key=int)]

# Guardar
with open('/Users/cortiz-s/capp-illita/public/data/2026/malaga/semana-santa.json', 'w', encoding='utf-8') as f:
    json.dump(final_data, f, ensure_ascii=False, indent=2)

print("✅ Datos consolidados")
for day in final_data['days']:
    print(f"  • {day['date']}: {len(day['cofradia'])} cofradías")
