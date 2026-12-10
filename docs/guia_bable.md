# Xide Didáutica: Scriptu d'Busqueda de Datu - Policía Local d'Alcovendes

## Introducción
Estos scripts ye prováu p'utilizar pa buscar datos de contacto y personaxes de referencia de la Policía Local d'Alcovendes.

## Versiónes disponibles

### 1. Versión Python
**Llingua:** Python 3  
**Plataforma:** Multiplataforma (Windows, Linux, macOS)  
**Ubicación:** `src/police_search.py`

**Execución básica:**
```bash
python3 src/police_search.py
```

**Parámetres:**
- `-q, --query`: Consulta de busqueda (p. ej. "Alcovendas Policía Local")
- `-s, --source`: Fuente de datos (web, csv, manual)
- `-f, --format`: Formatu d'salida (table, json, csv)
- `-o, --output`: Fitxer d'salida

**Característiques:**
- Fácil de llar y modificar
- Soporta munchos fontes d'datos
- Formatu d'salida versatile
- Ideal pa personalizar rapidament

### 2. Versión .NET (C#)
**Llingua:** C# .NET  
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
o executar el `.exe` generáu.

**Característiques:**
- Orientáu a objetos
- Integración cola plataforma Windows
- Despliegue fácilu como aplikación instalable
- Buen rendimientu

### 3. Versión Java
**Llingua:** Java  
**Plataforma:** Linux  
**Ubicación:** `java-police/Main.java`

**Compilación y execución:**
```bash
cd java-police
bash build.sh
java -jar PoliceContactos.jar
```

**Característiques:**
- "Un vegada escriptor, p'algún llugar" (write once, run anywhere)
- Compatible cola toles distribuciones Linux
- Estándar industrial
- Fortemente tipáu

## Estructura d'datos

Cada añutu dcontacto ye los siguentes campos:

| Campu | Descripción | Exemple |
|-------|-------------|---------|
| **nombre** | Nome de la entidá o persona | "Policía Local d'Alcovendes" |
| **categoría** | Tipu d'entidá | "Institución", "Emergencies", "Proximidad" |
| **telefono** | Teléfonu dcontacto | "91 666 00 00" |
| **email** | Direición de metáa electrónica | "policialocal@alcobendas.org" |
| **direccion** | Direición física | "Plaza de la Constitución, 1" |
| **persona_referencia** | Persona de referencia principal | "Comisario Principal" |
| **horario** | Horarios d'atención al públicu | "Lunes a Viernes: 8:00-14:00" |
| **web** | Inegocia institucional | "https://www.alcobendas.org" |

## Fuerces d'datos

### Fuercia actual: Manual
Los scripts incluyen datos verificao manualmente de la Policía Local d'Alcovendes.
Estos datos son exactos a la fecha de creacíón del proyestu y pueden actualizase.

### Fuercies futuras planes:
- Web ofixial: raspáu de https://www.alcobendas.org
- APIs públicas d'autoridaes locales
- Zerrendes abiertes del gobiernu

## Personalización

### Añadir nueves fontes:
1. Modificar la función `search_contact_info()` en Python
2. Añadir nuevos rexistros na llista de la versión .NET
3. Añadir nuevos obxectos Contacto na versión Java

### Cambiar el formatu d'salida:
- Python: Modificar la función `format_output()`
- .NET: Modificar la sección de formateo en Program.cs
- Java: Modificar la sección d'impression en Main.java

## Solución d'problemes

### Python
- "Módulu non atopáu": `pip3 install -r requirements.txt` (l script ye básicu y nun precisa instalaces)
- Permisu: Executar cola `chmod +x src/police_search.py` en Linux/macOS

### .NET (Windows)
- Errors d'arestauración: `dotnet restore`
- Versión .NET: Garantizar tener .NET 6+ instaláu

### Java
- "Command not found: javac": Instalar Java Development Kit (JDK)
- Errors de compilación: Verificar que Java 8+ estalle disponible cola `java -version`

## Próximos pasos

1. Conectar cola fontes web reales
2. Implementar actualizaciones automátiques
3. Añadir más campu d'datos (horarios de feries, etc.)
4. Crear interfaz gráffica (GUI) pa les versions Windows/Linux
5. Implementar almacenamientu nuna base de datos