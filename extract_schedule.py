#!/usr/bin/env python3
import pdfplumber
import json
import re

pdf_path = '/Users/cortiz-s/capp-illita/Horarios_ACC_SS_2026.pdf'

def extract_with_schedule_pattern():
    """Extrae cofradías con estructura de horarios correcta"""
    
    days_data = {
        "year": 2026,
        "city": "Málaga",
        "days": []
    }
    
    # Mapeo de días
    day_mapping = {
        "Domingo de Ramos": {"day": 1, "date_full": "Domingo, 29 de Marzo"},
        "Lunes de Pasión": {"day": 2, "date_full": "Lunes, 30 de Marzo"},
        "Martes de Pasión": {"day": 3, "date_full": "Martes, 31 de Marzo"},
        "Miércoles de Pasión": {"day": 4, "date_full": "Miércoles, 1 de Abril"},
        "Jueves Santo": {"day": 5, "date_full": "Jueves, 2 de Abril"},
        "Viernes Santo": {"day": 6, "date_full": "Viernes, 3 de Abril"},
        "Sábado Santo": {"day": 7, "date_full": "Sábado, 4 de Abril"},
        "Domingo de Resurrección": {"day": 8, "date_full": "Domingo, 5 de Abril"},
    }
    
    with pdfplumber.open(pdf_path) as pdf:
        full_text = ""
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                full_text += "\n" + text
    
    # Patrón para detectar días
    day_pattern = r'(Domingo de Ramos|Lunes de Pasión|Martes de Pasión|Miércoles de Pasión|Jueves Santo|Viernes Santo|Sábado Santo|Domingo de Resurrección)'
    day_matches = list(re.finditer(day_pattern, full_text))
    
    for idx, match in enumerate(day_matches):
        day_name = match.group(1)
        
        # Obtener el texto de este día
        start_pos = match.start()
        if idx < len(day_matches) - 1:
            end_pos = day_matches[idx + 1].start()
        else:
            end_pos = len(full_text)
        
        day_text = full_text[start_pos:end_pos]
        
        # Crear estructura del día
        day_info = day_mapping.get(day_name, {})
        day_dict = {
            "day": day_info.get("day", idx + 1),
            "date": day_info.get("date_full", day_name),
            "cofradia": []
        }
        
        # Extraer cofradías con estructura de horarios
        cofradias = extract_cofradias_with_hours(day_text)
        day_dict["cofradia"] = cofradias
        
        days_data["days"].append(day_dict)
    
    return days_data

def extract_cofradias_with_hours(day_text):
    """Extrae cofradías y organiza los horarios en el orden correcto"""
    cofradias = []
    
    # Dividir por líneas que contengan COFRADÍA o HERMANDAD
    lines = day_text.split('\n')
    
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        
        # Buscar línea con COFRADÍA o HERMANDAD
        if ('COFRADÍA' in line or 'HERMANDAD' in line) and len(line) > 20:
            # Extraer todos los horarios de esta línea (en orden de aparición)
            times_raw = re.findall(r'(\d{2}:\d{2}h)', line)
            
            # Limpiar nombre removiendo horarios
            cofradia_name = re.sub(r'\d{2}:\d{2}h', '', line).strip()
            cofradia_name = re.sub(r'\s+', ' ', cofradia_name)
            
            # Obtener texto de ruta (siguientes líneas)
            route_lines = []
            i += 1
            additional_times = []
            
            while i < len(lines):
                next_line = lines[i].strip()
                if not next_line:
                    i += 1
                    continue
                
                # Parar si encontramos otra cofradía o día
                if ('COFRADÍA' in next_line or 'HERMANDAD' in next_line) and len(next_line) > 20:
                    break
                if any(day in next_line for day in ['Domingo de Ramos', 'Lunes de Pasión', 'Martes de Pasión', 
                                                      'Miércoles de Pasión', 'Jueves Santo', 'Viernes Santo',
                                                      'Sábado Santo', 'Domingo de Resurrección']):
                    break
                
                # Extraer horarios adicionales
                times_in_line = re.findall(r'(\d{2}:\d{2}h)', next_line)
                additional_times.extend(times_in_line)
                
                # Si la línea tiene contenido (no solo horarios), añadir a ruta
                if next_line and not all(c.isdigit() or c in ':h ' for c in next_line):
                    route_lines.append(next_line)
                
                i += 1
            
            # Combinar todos los horarios en orden
            all_times = times_raw + additional_times
            
            # Solo añadir si cumple requisitos
            if cofradia_name and len(cofradia_name) > 10 and all_times:
                route = ' '.join(route_lines).strip() or "Consultar itinerario oficial"
                
                cofradia_obj = {
                    "name": cofradia_name,
                    "route": clean_text(route),
                    "times": list(dict.fromkeys(all_times))  # Remover duplicados manteniendo orden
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
    data = extract_with_schedule_pattern()
    
    # Guardar JSON
    output_path = '/Users/cortiz-s/capp-illita/public/data/2026/malaga/semana-santa.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print("✅ Datos extraídos con estructura de horarios")
    print(f"\nResumen:")
    for day in data['days']:
        cofradias_with_times = [c for c in day['cofradia'] if c['times']]
        print(f"  • {day['date']}: {len(cofradias_with_times)} cofradías con horarios")
        if day['cofradia']:
            # Mostrar primera cofradía como ejemplo
            first = day['cofradia'][0]
            print(f"    Ej: {first['name'][:50]}... ({len(first['times'])} horarios)")
