# Didaktik Mapa: Bilboko Kaierdauaren Datutegia - Alkobendako Euskal Herria Polizialoka

## Introduction
Ohiko scriptak erabiltzen bazteagatik Alkobendako Euskal Herriko Polizialoko konexio-data eta asmoz prozesu-zerrenda bilatzeko penahariak esaldetzen dizkidazkie.

## Availability

### 1. Python Basque Version
**Language:** Python 3  
**Platform:** Cross-platform (Windows, Linux, macOS)  
**Location:** `src/police_search.py`

**Esker-buru bizi:**
```bash
python3 src/police_search.py
```

**Parameterak:**
- `-q, --query`: Bilatzen-produktua (adibidez, "Alkobendas Police Local")
- `-s, --source`: Datuen eruputzela (web, csv, manual)
- `-f, --format`: Ikerketa-izenburua (table, json, csv)
- `-o, --output`: Ikerketa-fitxategia

** Características:**
- Lagunkortasun izatea eta aldaketak bin dezakete
- Datuen sarrera-ortegoen sustegia esalditzen du
- Ikerketa izenburuek anitzak etortzen dute
- Lagun-goiburuan rapidoki ideala

### 2. .NET Basque Version (C#)
**Language:** C# .NET  
**Platform:** Windows  
**Location:** `PoliceContactos/Program.cs`

**Errepikoa:**
```bash
cd PoliceContactos
dotnet build
```

**Jarraipena:**
```bash
dotnet run
```
o ixteko `.exe`-a bidaltzea.

** Características:**
- Objektu-ordenatua
- Windows sistema-sokelketarekin aldaketa
- Lepoztu osagarri handiena
- Orokorrokata onena

### 3. Java Basque Version
**Language:** Java  
**Platform:** Linux  
**Location:** `java-police/Main.java`

**Errepiko eta jarraipena:**
```bash
cd java-police
bash build.sh
java -jar PoliceContactos.jar
```

** Características:**
- "Ikutuko ikasi, azkenbidean jalosu" (write once, run anywhere)
- Gaueko Linux distibutu guztietan kompatiblea
- Garaien bidea
- Zerrenda-kenduena

## Datuen Zerrenda

Balde hitzegiak etorriko dituen biak:

| Hitz | Deskribapen | Adibide |
|------|-------------|---------|
| **nombre** | Entitate Onentzako izena ozeztasuna | "Euskal Herriko Polizialoka Alkobendas" |
| **categoría** | Entitate-goiko izena | "Institution", "Emergencies", "Proximity" |
| **telefono** | Konekto zenbaki onena | "91 666 00 00" |
| **email** | Elektroniko-postatzailea | "policialocal@alcobendas.org" |
| **direccion** | Fisikoki adreza | "Konputazio plazaria, 1" |
| **persona_referencia** | Asmoz-prozesu-zerrendatzailea nagusia | "Kapitana Komisarioa" |
| **horario** | Egunkariak eta publiko aurkentumena | "Lun-Art: 8:00-14:00" |
| **web** | Institutsio-ikegia | "https://www.alcobendas.org" |

## Datuen Erruspenak

### Atual Erruspen: Manual
Scriptak Alkobendako Euskal Herriko Polizialoko jarrai-probat manuallyteko-dataetarako include du.
Beste-data hori proiektu-creation-data ikertzen da eta aldaketak egin dezakete.

### Sarrera-ortegoen estekadak planifikatu:
- Ofiziala Web: scraping https://www.alcobendas.org
- Public API-ak alkobendako lurralde alkatzaileak
- Gubernamentu-abiertak zerrenda

## Aldaketa

### At new Data Sources:
1. Python-en `search_contact_info()` funtzioa aldatu
2. .NET anitzailea bagarriz eta besterikak sartu
3. Java-an Contacto objektu berriak sartu

### Ikerketa izenburu alteratzea:
- Python: `format_output()` funtzioa aldatu
- .NET: Program.cs-en formateo-zerrenda aldatu
- Java: Main.java-en Ikerketa aldatu

## Errepiak eztabaida

### Python
- "Module not found": `pip3 install -r requirements.txt` (script oso osoezkoa, minima instalazioak beharrezkoa)
- Oihana: `chmod +x src/police_search.py` Linux/macOS-en

### .NET (Windows)
- Errepiko errors: `dotnet restore`
- .NET ikusleak: .NET 6+ ikusteko sartzeztu

### Java
- "Command not found: javac": Java Development Kit (JDK) ikustatu
- Errepiko errors: Java 8+Java existen zurezian `java -version`

## Hurrengo langileak

1. Ofiziala konexioekin lotura
2. Atzerketak automatikoki kudeatu
3. gehiegokia datuak (asteak erregunak, adibide...)
4. Grafiko-saria (GUI) Windows/Linux versionsentzat eraikina
5. Datuek datu-bazean saiatzea