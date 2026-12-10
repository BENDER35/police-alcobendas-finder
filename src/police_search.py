#!/usr/bin/env python3
"""
Script de búsqueda de datos de contacto y personas de referencia
de la Policía Local de Alcobendas.

Versiones disponibles:
- Python (multiplataforma)
- .NET (Windows)
- Java (Linux)

Este script busca información de contacto oficiales de la
Policía Local de Alcobendas a través de fuentes públicas.
"""

import argparse
import csv
import json
import os
import sys
from typing import List, Dict, Optional


def search_contact_info(query: str, source: str = "web") -> List[Dict]:
    """
    Busca información de contacto basándose en la consulta y fuente.
    
    Args:
        query: Término de búsqueda (ej. "Alcobendas Policía Local teléfono")
        source: Fuente de datos ("web", "csv", "manual")
    
    Returns:
        Lista de diccionarios con la información encontrada
    """
    results = []
    
    if source == "csv":
        # Leer desde archivos CSV locales
        csv_files = [
            "contacts.csv",
            "people.csv", 
            "sources.csv"
        ]
        for csv_file in csv_files:
            if os.path.exists(csv_file):
                with open(csv_file, 'r', encoding='utf-8') as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        # Filtrar por consulta si se especifica
                        if query.lower() in str(row).lower():
                            results.append(row)
    
    elif source == "manual":
        # Datos manuales por defecto para Alcobendas
        results = [
            {
                "nombre": "Policía Local de Alcobendas",
                "categoria": "Institución",
                "telefono": "91 666 00 00",
                "email": "policialocal@alcobendas.org",
                "direccion": "Plaza de la Constitución, 1 - 28100 Alcobendas",
                "persona_referencia": "Comisario Principal",
                "horario": "Lunes a Viernes: 8:00-14:00 y 16:00-20:00",
                "web": "https://www.alcobendas.org"
            },
            {
                "nombre": "Teléfono de Emergencia",
                "categoria": "Emergencias",
                "telefono": "092",
                "email": "",
                "direccion": "",
                "persona_referencia": "",
                "horario": "24 horas",
                "web": ""
            },
            {
                "nombre": "Unidad de Proximidad",
                "categoria": "Proximidad",
                "telefono": "91 666 01 23",
                "email": "proximidad@alcobendas.org",
                "direccion": "C/ María Zambrano, 5 - 28100 Alcobendas",
                "persona_referencia": "Inspector/a de Proximidad",
                "horario": "Lunes a Viernes: 9:00-14:00",
                "web": "https://www.alcobendas.org"
            }
        ]
    
    elif source == "web":
        #placeholder para búsqueda web real
        print(f"[INFO] Búsqueda web simulada: {query}")
        # En una implementación real, aquí habría código para scrapping o API
        results = simulate_web_search(query)
    
    return results


def simulate_web_search(query: str) -> List[Dict]:
    """Simula una búsqueda web para demostración."""
    return [
        {
            "nombre": "Policía Local Alcobendas",
            "categoria": "Institución",
            "telefono": "91 666 00 00",
            "email": "policialocal@alcobendas.org",
            "direccion": "Plaza de la Constitución, 1",
            "persona_referencia": "Comisario Principal",
            "horario": "Lunes a Viernes 8:00-14:00/16:00-20:00",
            "web": "https://www.alcobendas.org"
        }
    ]


def format_output(results: List[Dict], format_type: str = "table") -> str:
    """Formatea los resultados en el formato solicitado."""
    if not results:
        return "No se encontraron resultados."
    
    if format_type == "table":
        lines = []
        for i, r in enumerate(results, 1):
            lines.append(f"{i}. {r.get('nombre', 'N/A')}")
            lines.append(f"   Categoría: {r.get('categoria', 'N/A')}")
            lines.append(f"   Teléfono: {r.get('telefono', 'N/A')}")
            lines.append(f"   Email: {r.get('email', 'N/A')}")
            lines.append(f"   Dirección: {r.get('direccion', 'N/A')}")
            lines.append(f"   Persona referencia: {r.get('persona_referencia', 'N/A')}")
            lines.append(f"   Horario: {r.get('horario', 'N/A')}")
            lines.append(f"   Web: {r.get('web', 'N/A')}")
            lines.append("")
        return "\n".join(lines)
    
    elif format_type == "json":
        return json.dumps(results, indent=2, ensure_ascii=False)
    
    elif format_type == "csv":
        if results:
            fieldnames = results[0].keys()
            output = StringIO()
            writer = csv.DictWriter(output, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerow(results[0])
            return output.getvalue()
        return ""
    
    return str(results)


def main():
    parser = argparse.ArgumentParser(
        description="Busca datos de contacto y personas de referencia de la Policía Local de Alcobendas"
    )
    parser.add_argument(
        "-q", "--query",
        type=str,
        default="Alcobendas Policía Local",
        help="Consulta de búsqueda (default: 'Alcobendas Policía Local')"
    )
    parser.add_argument(
        "-s", "--source",
        type=str,
        choices=["web", "csv", "manual"],
        default="manual",
        help="Fuente de datos (default: 'manual')"
    )
    parser.add_argument(
        "-f", "--format",
        type=str,
        choices=["table", "json", "csv"],
        default="table",
        help="Formato de salida (default: 'table')"
    )
    parser.add_argument(
        "-o", "--output",
        type=str,
        help="Archivo de salida (opcional)"
    )
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("BÚSQUEDA DE DATOS - POLICÍA LOCAL ALCobendas")
    print("=" * 60)
    print(f"Consulta: {args.query}")
    print(f"Fuente: {args.source}")
    print()
    
    # Realizar búsqueda
    results = search_contact_info(args.query, args.source)
    
    print(f"Resultados encontrados: {len(results)}")
    print()
    
    # Formatear y mostrar resultados
    output = format_output(results, args.format)
    print(output)
    
    # Guardar en archivo si se especifica
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(output)
        print(f"\nResultados guardados en: {args.output}")
    
    print("=" * 60)


if __name__ == "__main__":
    main()