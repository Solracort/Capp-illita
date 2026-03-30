#!/usr/bin/env python3
import json

# Cargar datos
with open('/Users/cortiz-s/capp-illita/public/data/2026/malaga/semana-santa.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Labels de horarios
hour_labels = ["SALIDA", "TRIBUNA", "TORRE SUR", "CATEDRAL", "ENCIERRO"]

# Procesar cada cofradía
for day in data['days']:
    for cofradia in day['cofradia']:
        times_list = cofradia.get('times', [])
        
        # Mantener máximo 5 horarios (el patrón especificado)
        times_trimmed = times_list[:5]
        
        if times_trimmed:
            # Crear estructura con labels
            formatted_times = []
            for idx, time in enumerate(times_trimmed):
                label = hour_labels[idx]
                formatted_times.append({
                    "label": label,
                    "time": time
                })
            cofradia['hours'] = formatted_times
        else:
            cofradia['hours'] = []
        
        # Guardar array limpio
        cofradia['times'] = times_trimmed

# Guardar
with open('/Users/cortiz-s/capp-illita/public/data/2026/malaga/semana-santa.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("✅ Horarios limpios y organizados por patrón SALIDA → TRIBUNA → TORRE SUR → CATEDRAL → ENCIERRO")
print("\nMuestra de cofradías por día:")
for day in data['days']:
    print(f"\n{day['date']}:")
    for idx, cofradia in enumerate(day['cofradia'][:2]):  # Mostrar primeras 2
        print(f"\n  {idx+1}. {cofradia['name'][:65]}...")
        if cofradia.get('hours'):
            for hour in cofradia['hours']:
                print(f"     {hour['label']:10s}: {hour['time']}")
        else:
            print(f"     (sin horarios)")
