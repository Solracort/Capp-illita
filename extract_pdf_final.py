#!/usr/bin/env python3
import pdfplumber
import json
import re

pdf_path = '/Users/cortiz-s/capp-illita/Horarios_ACC_SS_2026.pdf'

def extract_correct_days():
    """Extrae datos using los títulos correctos de los 7 días de Semana Santa"""
    
    # Mapeo correcto de días (como aparecen en el PDF)
    day_mapping = {
        "Domingo de Ramos": {"day": 1, "date_full": "Domingo, 29 de Marzo"},
        "Lunes Santo": {"day": 2, "date_full": "Lunes, 30 de Marzo"},
        "Martes Santo": {"day": 3, "date_full": "Martes, 31 de Marzo"},
        "Miércoles Santo": {"day": 4, "date_full": "Miércoles, 1 de Abril"},
        "Jueves Santo": {"day": 5, "date_full": "Jueves, 2 de Abril"},
        "Viernes Santo": {"day": 6, "date_full": "Viernes, 3 de Abril"},
        "Domingo de Resurrección": {"day": 7, "date_full": "Domingo, 5 de Abril"},
    }
    
    with pdfplumber.open(pdf_path) as pdf:
        full_text = ""
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                full_text += "\n" + text
    
    days_data = {
        "year": 2026,
        "city": "Málaga",
        "days": []
    }
    
    # Patrón para detectar días (sin acento en algunos casos del PDF)
    day_pattern = r'(Domingo de Ramos|Lunes Santo|Martes Santo|Miércoles Santo|Jueves Santo|Viernes Santo|Domingo de Resurrección)'
    day_matches = list(re.finditer(day_pattern, full_text, re.IGNORECASE))
    
    print(f"Encontrados {len(day_matches)} días en el PDF")
    
    for idx, match in enumerate(day_matches):
        day_name = match.group(1)
        
        # Obtener el texto de este día
        start_pos = match.start()
        if idx < len(day_matches) - 1:
            end_pos = day_matches[idx + 1].start()
        else:
            end_pos = len(full_text)
        
        day_text = full_text[start_pos:end_pos]
        
        # Información del día
        day_info = day_mapping.get(day_name, {})
        if not day_info:
            print(f"⚠️ Día no reconocido: {day_name}")
            continue
        
        day_dict = {
            "day": day_info.get("day"),
            "date": day_info.get("date_full"),
            "cofradia": []
        }
        
        # Extraer cofradías
        cofradias = extract_cofradias_from_section(day_text)
        day_dict["cofradia"] = cofradias
        
        days_data["days"].append(day_dict)
        print(f"✅ {day_name}: {len(cofradias)} cofradías")
    
    return days_data

def extract_cofradias_from_section(day_text):
    """Extrae cofradías de una sección de texto"""
    cofradias = []
    lines = day_text.split('\n')
    
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        
        # Buscar línea con COFRADÍA o HERMANDAD
        if ('COFRADÍA' in line or 'HERMANDAD' in line) and len(line) > 20:
            # Extraer horarios de esta línea
            times_raw = re.findall(r'(\d{2}:\d{2}h)', line)
            
            # Limpiar nombre
            cofradia_name = re.sub(r'\d{2}:\d{2}h', '', line).strip()
            cofradia_name = re.sub(r'\s+', ' ', cofradia_name)
            
            # Obtener texto de ruta
            route_lines = []
            i += 1
            additional_times = []
            
            while i < len(lines):
                next_line = lines[i].strip()
                if not next_line:
                    i += 1
                    continue
                
                # Parar si encontramos otra cofradía o un día
                if ('COFRADÍA' in next_line or 'HERMANDAD' in next_line) and len(next_line) > 20:
                    break
                if any(day in next_line for day in ['Domingo de Ramos', 'Lunes Santo', 'Martes Santo', 
                                                      'Miércoles Santo', 'Jueves Santo', 'Viernes Santo',
                                                      'Domingo de Resurrección']):
                    break
                
                # Extraer horarios adicionales
                times_in_line = re.findall(r'(\d{2}:\d{2}h)', next_line)
                additional_times.extend(times_in_line)
                
                # Texto que no es solo números/horarios
                if next_line and not all(c.isdigit() or c in ':h ' for c in next_line):
                    route_lines.append(next_line)
                
                i += 1
            
            # Combinar horarios manteniendo orden
            all_times = times_raw + additional_times
            
            # Limitar a 5 horarios (patrón SALIDA, TRIBUNA, TORRE SUR, CATEDRAL, ENCIERRO)
            all_times = all_times[:5]
            
            # Solo agregar si tiene datos válidos
            if cofradia_name and len(cofradia_name) > 10 and all_times:
                route = ' '.join(route_lines).strip() or "Consultar itinerario oficial"
                
                # Crear estructura con labels
                hour_labels = ["SALIDA", "TRIBUNA", "TORRE SUR", "CATEDRAL", "ENCIERRO"]
                hours = []
                for idx, time in enumerate(all_times):
                    hours.append({
                        "label": hour_labels[idx],
                        "time": time
                    })
                
                cofradia_obj = {
                    "name": cofradia_name,
                    "route": clean_text(route),
                    "hours": hours,
                    "times": all_times  # Mantener como backup
                }
                cofradias.append(cofradia_obj)
        else:
            i += 1
    
    return cofradias

def clean_text(text):
    """Limpia el texto"""
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

if __name__ == "__main__":
    data = extract_correct_days()
    
    # Guardar JSON
    output_path = '/Users/cortiz-s/capp-illita/public/data/2026/malaga/semana-santa.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"\n✅ Datos extraídos correctamente")
    print(f"\nResumen final:")
    total = 0
    for day in data['days']:
        total += len(day['cofradia'])
        print(f"  • {day['date']}: {len(day['cofradia'])} cofradías")
    print(f"\nTotal: {total} cofradías")
