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

---

## Aviso legal

- **Carácter no oficial:** Este proyecto es una iniciativa ciudadana e informativa, sin vinculación con la administración, organismo o empresa cuyos datos se recopilan. No es un canal oficial de atención ni de tramitación.
- **Veracidad y actualización:** Los datos proceden de fuentes públicas y oficiales cuando así se indica, pero pueden contener errores o quedar desactualizados sin previo aviso. Verifica siempre la información en la fuente oficial antes de cualquier uso oficial o relevante.
- **Datos personales:** Solo se incluyen datos de contacto públicos (cargos, teléfonos de centralita/servicios y webs institucionales). Si eres una persona afectada y quieres solicitar la corrección, actualización o eliminación de tus datos, abre un *issue* en este repositorio o contacta con la persona titular del proyecto. El tratamiento se realiza conforme al Reglamento (UE) 2016/679 (RGPD) y la Ley Orgánica 3/2018 (LOPDGDD).
- **Propiedad intelectual y reutilización:** El código se distribuye bajo la licencia indicada en `LICENSE`, si existe. Los datos y contenidos de terceros pertenecen a sus respectivos titulares y deben reutilizarse respetando las condiciones publicadas por cada fuente (por ejemplo, términos de *open data* o licencia ODbL cuando proceda).
- **Responsabilidad:** La persona autora no responde del uso que se haga de la información ni de los daños derivados de decisiones tomadas basándose en ella, ni de los contenidos de los sitios enlazados. El uso de este proyecto implica aceptar este aviso.
- **Emergencias y envío de currículums:** No utilices los teléfonos, correos electrónicos ni direcciones de este directorio para casos de emergencia ni para enviar tu currículum al departamento de recursos humanos de ningún organismo o empresa. En caso de emergencia llama al 112 o contacta directamente con el servicio oficial correspondiente, y para enviar tu currículum utiliza únicamente los canales oficiales de empleo de cada organismo o empresa. Este proyecto es solo un directorio informativo y no es un canal oficial de atención, tramitación ni selección de personal.

<!-- email-linkedin-v1.1.0 -->
## Búsqueda por correo y LinkedIn (v1.1.0, 2026-12-13)

Todas las bases de datos de esta serie aceptan búsqueda por correo electrónico y por cuenta de LinkedIn. Herramienta común sin dependencias:

```bash
python3 buscar_contactos.py --email texto
python3 buscar_contactos.py --linkedin empresa
python3 buscar_contactos.py --con-email
python3 buscar_contactos.py --con-linkedin
```

La columna `email_verificacion` indica el estado de cada correo (`ok_mx`, `sintaxis_ok_sin_mx`, `sintaxis_invalida`, `sin_correo_publicado`) y la columna `linkedin` contiene la página corporativa verificada cuando existe. Detalle por repositorio: `VERIFICACION_EMAIL_LINKEDIN_2026-12-13.md`.

---

## Versión para Linux de bajos recursos / equipos antiguos (release aparte)

Se publica una release separada **`v2026.12.20-lowres`** pensada para equipos con pocos recursos o hardware antiguo.

### Artefactos (según el proyecto)
- `*-linux-portable.zip` / `.tar.gz`: paquete portable para Linux (scripts/JAR/binarios incluidos cuando aplica).
- `*_all.deb` / `*_amd64.deb`: paquete Debian/Ubuntu.
- `*-windows-x64.zip`: ejecutable/paquete para Windows x64 (cuando aplica).
- `*-linux-x64.zip`, `*-linux-arm64.zip`, `*-linux-armhf.zip`: binarios Linux (cuando aplica).
- `*.jar`: ejecutable Java (requiere JRE 8+), opción ligera para equipos antiguos.

### Recomendaciones para equipos antiguos / bajos recursos
- Preferir el binario/script/ JAR más simple (menor RAM/CPU).
- En Linux usar `.deb` o el paquete portable `.tar.gz`.
- Evitar modos con historial completo o ejecución paralela masiva; usar opciones de límite cuando existan.
- No requiere GPU ni servicios en segundo plano.
