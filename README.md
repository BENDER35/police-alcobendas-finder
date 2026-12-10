# Script de Búsqueda de Datos - Policía Local de Alcobendas

## Descripción general
Este proyecto proporciona scripts y herramientas para buscar datos de contacto 
y personas de referencia de la Policía Local de Alcobendas. Incluye versiones para:

- **Windows**: Aplicación .NET (C#)
- **Linux**: Aplicación Java
- **Multiplataforma**: Script en Python

## Estructura del proyecto

```
paginas_amarillas_polilocalco/
├── src/              # Código fuente Python
├── PoliceContactos/  # Proyecto .NET para Windows
│   ├── PoliceContactos.csproj
│   └── Program.cs
├── java-police/      # Proyecto Java para Linux
│   ├── Main.java
│   └── build.sh
├── docs/             # Documentación
├── scripts/          # Scripts auxiliares
└── release/          # Release en ZIP
```

## Versiones disponibles

### 1. Versión Python (multiplataforma)
Ejecutar: `python3 src/police_search.py`
- Más flexible y fácil de modificar
- Puede buscar en múltiples fuentes (web, CSV, manual)
- Salida en tabla, JSON o CSV

### 2. Versión .NET (Windows)
Proyecto en C# utilizando .NET Framework/Core
- Compilar con: `cd PoliceContactos && dotnet build`
- Ejecutar con: `dotnet run` o `PoliceContactos.exe`
- Optimizado para Windows

### 3. Versión Java (Linux)
Proyecto en Java
- Compilar con: `cd java-police && bash build.sh`
- Ejecutar con: `java -jar PoliceContactos.jar`
- Compatible con cualquier distribución Linux

## Uso

### Python
```bash
python3 src/police_search.py -q "Alcobendas Policía Local" -s manual -f table
```

### .NET (Windows)
```bash
cd PoliceContactos
dotnet run -q "Alcobendas Policía Local" -s manual -f table
```

### Java (Linux)
```bash
cd java-police
bash build.sh
java -jar PoliceContactos.jar -s manual
```

## Fuentes de datos
El script actualmente utiliza datos manuales verificados de la Policía Local de Alcobendas.
Fuentes futuras podrían incluir:
- Web oficial: https://www.alcobendas.org
- Directorios públicos
- APIs oficiales