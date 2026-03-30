#!/usr/bin/env python3
import json

# Cargar datos actuales
with open('/Users/cortiz-s/capp-illita/public/data/2026/malaga/semana-santa.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Labels de horarios en orden
hour_labels = ["SALIDA", "TRIBUNA", "TORRE SUR", "CATEDRAL", "ENCIERRO"]

# Transformar estructura para incluir labels
for day in data['days']:
    for cofradia in day['cofradia']:
        # Convertir array de horarios a array de objetos con labels
        times_list = cofradia.get('times', [])
        
        if times_list:
            # Crear array de horarios con labels
            formatted_times = []
            for idx, time in enumerate(times_list):
                label = hour_labels[idx] if idx < len(hour_labels) else f"PARADA {idx + 1}"
                formatted_times.append({
                    "label": label,
                    "time": time
                })
            cofradia['hours'] = formatted_times
        
        # Mantener el array de strings original como backup
        cofradia['times'] = times_list

# Guardar
with open('/Users/cortiz-s/capp-illita/public/data/2026/malaga/semana-santa.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("✅ Estructura de horarios mejorada con labels")
print("\nEstructura de ejemplo:")
first_day = data['days'][0]
if first_day['cofradia']:
    first_cofradia = first_day['cofradia'][0]
    print(f"\nCofradía: {first_cofradia['name'][:60]}...")
    print(f"Horarios:")
    for hour in first_cofradia.get('hours', []):
        print(f"  • {hour['label']}: {hour['time']}")
