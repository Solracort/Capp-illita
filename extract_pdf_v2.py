#!/usr/bin/env python3
import pdfplumber
import json
import re

pdf_path = '/Users/cortiz-s/capp-illita/Horarios_ACC_SS_2026.pdf'

def clean_text(text):
    """Limpia el texto extraído del PDF"""
    # Remover espacios múltiples
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def extract_better():
    """Extrae datos con una mejor lógica de parsing"""
    
    days_data = {
        "year": 2026,
        "city": "Málaga",
        "days": []
    }
    
    with pdfplumber.open(pdf_path) as pdf:
        # Extraer todo el texto con tablas si las hay
        full_text = ""
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                full_text += "\n" + text
    
    # Patrón para detectar días
    day_pattern = r'(Domingo de Ramos|Lunes de Pasión|Martes de Pasión|Miércoles de Pasión|Jueves Santo|Viernes Santo|Sábado Santo|Domingo de Resurrección)'
    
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
    
    # Dividir por días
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
        
        # Extraer cofradías con mejor lógica
        cofradias = extract_cofradias_improved(day_text)
        day_dict["cofradia"] = cofradias
        
        days_data["days"].append(day_dict)
    
    return days_data

def extract_cofradias_improved(day_text):
    """Extrae cofradías con mejor precisión"""
    cofradias = []
    
    # Patrón para detectar nombres de cofradía (líneas en mayúsculas con COFRADÍA o HERMANDAD)
    # Estas líneas suelen tener horarios al final
    cofradia_pattern = r'([A-Z][\w\s,-.\'()]+(?:COFRADÍA|HERMANDAD)[A-Z\w\s,-.\'()]*)'
    
    lines = day_text.split('\n')
    
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        
        # Búsqueda de línea que contiene COFRADÍA o HERMANDAD
        if ('COFRADÍA' in line or 'HERMANDAD' in line) and len(line) > 20:
            # Extraer nombre de la cofradía (hasta encontrar horarios)
            cofradia_name = re.sub(r'\s+', ' ', line)
            
            # Extraer horarios (patrón ##:##h)
            times = re.findall(r'(\d{2}:\d{2}h)', cofradia_name)
            
            # Limpiar nombre removiendo horarios
            cofradia_name = re.sub(r'\d{2}:\d{2}h', '', cofradia_name).strip()
            
            # Obtener itinerario (las siguientes líneas hasta la siguiente cofradía)
            route_lines = []
            i += 1
            while i < len(lines):
                next_line = lines[i].strip()
                if not next_line:
                    i += 1
                    continue
                # Si encontramos otra cofradía o un patrón de día, paramos
                if ('COFRADÍA' in next_line or 'HERMANDAD' in next_line) and len(next_line) > 20:
                    break
                if any(day in next_line for day in ['Domingo de Ramos', 'Lunes de Pasión', 'Martes de Pasión', 
                                                      'Miércoles de Pasión', 'Jueves Santo', 'Viernes Santo',
                                                      'Sábado Santo', 'Domingo de Resurrección']):
                    break
                route_lines.append(next_line)
                i += 1
            
            route = ' '.join(route_lines).strip() or "Consultar itinerario oficial"
            
            # Solo añadir si tenemos un nombre válido
            if cofradia_name and len(cofradia_name) > 10:
                cofradia_obj = {
                    "name": cofradia_name,
                    "route": clean_text(route),
                    "times": times if times else []
                }
                cofradias.append(cofradia_obj)
        else:
            i += 1
    
    return cofradias

def clean_text(text):
    """Limpia el texto extraído del PDF"""
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

if __name__ == "__main__":
    data = extract_better()
    
    # Guardar JSON
    output_path = '/Users/cortiz-s/capp-illita/public/data/2026/malaga/semana-santa.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"✅ Datos extraídos y guardados")
    print(f"\nResumen:")
    for day in data['days']:
        print(f"  • {day['date']}: {len(day['cofradia'])} cofradías")
