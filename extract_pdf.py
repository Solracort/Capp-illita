#!/usr/bin/env python3
import pdfplumber
import json
import re
from datetime import datetime, timedelta

pdf_path = '/Users/cortiz-s/capp-illita/Horarios_ACC_SS_2026.pdf'

def extract_cofradias_data():
    """Extrae datos de cofradías del PDF y devuelve estructura JSON"""
    
    # Estructura inicial
    days_data = {
        "year": 2026,
        "city": "Málaga",
        "days": []
    }
    
    # Definir días de Semana Santa 2026
    holy_week_days = [
        {"day": 1, "date": "Domingo de Ramos", "date_full": "Domingo, 29 de Marzo"},
        {"day": 2, "date": "Lunes de Pasión", "date_full": "Lunes, 30 de Marzo"},
        {"day": 3, "date": "Martes de Pasión", "date_full": "Martes, 31 de Marzo"},
        {"day": 4, "date": "Miércoles de Pasión", "date_full": "Miércoles, 1 de Abril"},
        {"day": 5, "date": "Jueves Santo", "date_full": "Jueves, 2 de Abril"},
        {"day": 6, "date": "Viernes Santo", "date_full": "Viernes, 3 de Abril"},
        {"day": 7, "date": "Sábado Santo", "date_full": "Sábado, 4 de Abril"},
        {"day": 8, "date": "Domingo de Resurrección", "date_full": "Domingo, 5 de Abril"},
    ]
    
    with pdfplumber.open(pdf_path) as pdf:
        full_text = ""
        
        # Extraer todo el texto
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                full_text += "\n" + text
        
        # Dividir por días
        day_patterns = [
            "Domingo de Ramos",
            "Lunes de Pasión",
            "Martes de Pasión",
            "Miércoles de Pasión",
            "Jueves Santo",
            "Viernes Santo",
            "Sábado Santo",
            "Domingo de Resurrección"
        ]
        
        # Extraer secciones por día
        for i, day_info in enumerate(holy_week_days):
            day_dict = {
                "day": day_info["day"],
                "date": day_info["date_full"],
                "cofradia": []
            }
            
            # Buscar la sección del día en el PDF
            pattern = day_info["date"]
            if pattern in full_text:
                start_idx = full_text.find(pattern)
                # Buscar el siguiente día
                if i < len(holy_week_days) - 1:
                    next_pattern = holy_week_days[i + 1]["date"]
                    end_idx = full_text.find(next_pattern, start_idx)
                    if end_idx == -1:
                        end_idx = len(full_text)
                else:
                    end_idx = len(full_text)
                
                day_section = full_text[start_idx:end_idx]
                
                # Extraer cofradías de esta sección
                # Patrón general: NOMBRE DE COFRADÍA seguido de horarios
                cofradias = extract_cofradias_from_section(day_section)
                day_dict["cofradia"] = cofradias
            
            days_data["days"].append(day_dict)
    
    return days_data

def extract_cofradias_from_section(text):
    """Extrae cofradías de una sección de texto"""
    cofradias = []
    
    # Dividir por cofradías (detectar líneas que son mayúsculas principalmente)
    lines = text.split('\n')
    
    current_cofradia = None
    current_times = []
    current_route = []
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
        
        # Detectar si es un nombre de cofradía (línea todo mayúsculas principalmente)
        if line.isupper() and len(line) > 20 and "COFRADÍA" in line or "HERMANDAD" in line:
            # Guardar cofradía anterior
            if current_cofradia:
                cofradia_obj = {
                    "name": current_cofradia,
                    "route": " ".join(current_route).strip() or "Consultar itinerario oficial",
                    "times": current_times
                }
                cofradias.append(cofradia_obj)
            
            current_cofradia = line
            current_times = []
            current_route = []
        
        # Detectar horarios (patrón: ##:##h)
        times_in_line = re.findall(r'(\d{2}:\d{2}h)', line)
        if times_in_line:
            current_times.extend(times_in_line)
        
        # Si no es un horario y hay cofradía actual, añadir a ruta
        if current_cofradia and not times_in_line and not line.isupper():
            current_route.append(line)
    
    # Guardar última cofradía
    if current_cofradia:
        cofradia_obj = {
            "name": current_cofradia,
            "route": " ".join(current_route).strip() or "Consultar itinerario oficial",
            "times": current_times if current_times else ["Consultar horario"]
        }
        cofradias.append(cofradia_obj)
    
    return cofradias

if __name__ == "__main__":
    data = extract_cofradias_data()
    
    # Guardar JSON
    output_path = '/Users/cortiz-s/capp-illita/public/data/2026/malaga/semana-santa.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"✅ Datos extraídos y guardados en: {output_path}")
    print(f"\nResumen:")
    print(f"- Año: {data['year']}")
    print(f"- Ciudad: {data['city']}")
    print(f"- Días: {len(data['days'])}")
    for day in data['days']:
        print(f"  • {day['date']}: {len(day['cofradia'])} cofradías")
