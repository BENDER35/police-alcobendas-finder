#!/bin/bash
# Script de compilación para la versión Java de PoliceContactos (Linux)

echo "Compilando código Java..."
javac Main.java

if [ $? -eq 0 ]; then
    echo "✓ Compilación exitosa"
    echo "Generando archivo Main.class..."
    
    # Crear manifiesto y jar
    echo "Main" > Manifest.txt
    jar cfm PoliceContactos.jar Manifest.txt Main.class
    rm Manifest.txt
    
    echo "✓ JAR creado: java-police/PoliceContactos.jar"
    echo ""
    echo "Para ejecutar en Linux:"
    echo "  java -jar PoliceContactos.jar"
    echo "  O: java Main"
else
    echo "✗ Error en la compilación"
    exit 1
fi