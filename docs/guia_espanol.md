# Guía Didáctica: Script de Búsqueda de Datos - Policía Local de Alcobendas

## Introducción
Esta guía explica cómo utilizar los scripts proporcionados para buscar datos de 
contacto y personas de referencia de la Policía Local de Alcobendas.

## Versiones disponibles

### 1. Versión Python
**Lenguaje:** Python 3  
**Plataforma:** Multiplataforma (Windows, Linux, macOS)  
**Ubicación:** `src/police_search.py`

**Ejecución básica:**
```bash
python3 src/police_search.py
```

**Parámetros:**
- `-q, --query`: Consulta de búsqueda (ej. "Alcobendas Policía Local")
- `-s, --source`: Fuente de datos (web, csv, manual)
- `-f, --format`: Formato de salida (table, json, csv)
- `-o, --output`: Archivo de salida

**Características:**
- Fácil de leer y modificar
- Soporta múltiples fuentes de datos
- Formatos de salida versátiles
- Ideal para personalizar rápidamente

### 2. Versión .NET (C#)
**Lenguaje:** C# .NET  
**Plataforma:** Windows  
**Ubicación:** `PoliceContactos/Program.cs`

**Compilación:**
```bash
cd PoliceContactos
dotnet build
```

**Ejecución:**
```bash
dotnet run
```
o ejecutar el `.exe` generado.

**Características:**
- Orientado a objetos
- Integración con sistema Windows
- Fácil despliegue como aplicación instalable
- Buen rendimiento

### 3. Versión Java
**Lenguaje:** Java  
**Plataforma:** Linux  
**Ubicación:** `java-police/Main.java`

**Compilación y ejecución:**
```bash
cd java-police
bash build.sh
java -jar PoliceContactos.jar
```

**Características:**
- "Write once, run anywhere" (escribe una vez, ejecuta en cualquier lugar)
- Compatible con todas las distribuciones Linux
- Estándar industriale
- Fuertemente tipado

## Estructura de datos

Cada dato de contacto contiene los siguientes campos:

| Campo | Descripción | Ejemplo |
|-------|-------------|---------|
| **nombre** | Nombre de la entidad o persona | "Policía Local de Alcobendas" |
| **categoría** | Tipo de entidad | "Institución", "Emergencias", "Proximidad" |
| **telefono** | Número de teléfono de contacto | "91 666 00 00" |
| **email** | Dirección de correo electrónico | "policialocal@alcobendas.org" |
| **direccion** | Dirección física | "Plaza de la Constitución, 1" |
| **persona_referencia** | Persona de contacto principal | "Comisario Principal" |
| **horario** | Horarios de atención al público | "Lunes a Viernes: 8:00-14:00" |
| **web** | Página web institucional | "https://www.alcobendas.org" |

## Fuentes de datos

### Fuente actual: Manual
Los scripts incluyen datos verificados manualmente de la Policía Local de Alcobendas.
Estos datos son exactos a fecha de creación del proyecto y pueden actualizarse.

### Fuentes futuras planificadas:
- Web oficial: raspado de https://www.alcobendas.org
- APIs públicas de autoridades locales
- Directorios gubernamentales abiertos

## Personalización

### Añadir nuevas fuentes:
1. Modificar la función `search_contact_info()` en Python
2. Añadir nuevos registros en la lista de la versión .NET
3. Añadir nuevos objetos Contacto en la versión Java

### Cambiar el formato de salida:
- Python: Modificar la función `format_output()`
- .NET: Modificar la sección de formateo en Program.cs
- Java: Modificar la sección de impresión en Main.java

## Solución de problemas

### Python
- "Módulo no encontrado": `pip3 install -r requirements.txt` (aunque el script es básico y no requiere instalaciones)
- Permisos: Ejecutar con `chmod +x src/police_search.py` en Linux/macOS

### .NET (Windows)
- Errores de restauración: `dotnet restore`
- Version de .NET: Asegurarse de tener .NET 6+ instalado

### Java
- "Command not found: javac": Instalar JDK (Java Development Kit)
- Errores de compilación: Verificar que Java 8+ esté disponible con `java -version`

## Próximos pasos

1. Conectar con fuentes web reales
2. Implementar actualizaciones automáticas
3. Añadir más campos de datos (horarios festivos, etc.)
4. Crear interfaz gráfica (GUI) para versiones Windows/Linux
5. Implementar almacenamiento en base de datos