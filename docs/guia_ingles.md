# Didactic Guide: Data Search Script - Local Police of Alcobendas

## Introduction
This guide explains how to use the provided scripts to search for contact data 
and reference persons from the Local Police of Alcobendas.

## Available Versions

### 1. Python Version
**Language:** Python 3  
**Platform:** Cross-platform (Windows, Linux, macOS)  
**Location:** `src/police_search.py`

**Basic Execution:**
```bash
python3 src/police_search.py
```

**Parameters:**
- `-q, --query`: Search query (e.g., "Alcobendas Police Local")
- `-s, --source`: Data source (web, csv, manual)
- `-f, --format`: Output format (table, json, csv)
- `-o, --output`: Output file

**Features:**
- Easy to read and modify
- Supports multiple data sources
- Versatile output formats
- Ideal for quick customization

### 2. .NET Version (C#)
**Language:** C# .NET  
**Platform:** Windows  
**Location:** `PoliceContactos/Program.cs`

**Compilation:**
```bash
cd PoliceContactos
dotnet build
```

**Execution:**
```bash
dotnet run
```
or run the generated `.exe`.

**Features:**
- Object-oriented
- Windows system integration
- Easy deployment as installable application
- Good performance

### 3. Java Version
**Language:** Java  
**Platform:** Linux  
**Location:** `java-police/Main.java`

**Compilation and Execution:**
```bash
cd java-police
bash build.sh
java -jar PoliceContactos.jar
```

**Features:**
- "Write once, run anywhere" (write once, run anywhere)
- Compatible with all Linux distributions
- Industry standard
- Strongly typed

## Data Structure

Each contact data contains the following fields:

| Field | Description | Example |
|-------|-------------|---------|
| **nombre** | Name of the entity or person | "Local Police of Alcobendas" |
| **categoría** | Entity type | "Institution", "Emergencies", "Proximity" |
| **telefono** | Contact phone number | "91 666 00 00" |
| **email** | Email address | "policialocal@alcobendas.org" |
| **direccion** | Physical address | "Constitution Square, 1" |
| **persona_referencia** | Main reference person | "Chief Commissioner" |
| **horario** | Public attention hours | "Mon-Fri: 8:00-14:00" |
| **web** | Institutional website | "https://www.alcobendas.org" |

## Data Sources

### Current Source: Manual
The scripts include manually verified data from the Local Police of Alcobendas.
This data is accurate as of the project creation date and can be updated.

### Planned Future Sources:
- Official Web: scraping from https://www.alcobendas.org
- Public APIs of local authorities
- Government open directories

## Customization

### Adding new data sources:
1. Modify the `search_contact_info()` function in Python
2. Add new records in the .NET version list
3. Add new Contacto objects in the Java version

### Changing output format:
- Python: Modify the `format_output()` function
- .NET: Modify the formatting section in Program.cs
- Java: Modify the printing section in Main.java

## Troubleshooting

### Python
- "Module not found": `pip3 install -r requirements.txt` (script is basic, minimal installations needed)
- Permissions: Run with `chmod +x src/police_search.py` on Linux/macOS

### .NET (Windows)
- Restoration errors: `dotnet restore`
- .NET version: Ensure .NET 6+ is installed

### Java
- "Command not found: javac": Install Java Development Kit (JDK)
- Compilation errors: Verify Java 8+ is available with `java -version`

## Next Steps

1. Connect with real web sources
2. Implement automatic updates
3. Add more data fields (holiday schedules, etc.)
4. Create graphical interface (GUI) for Windows/Linux versions
5. Implement database storage