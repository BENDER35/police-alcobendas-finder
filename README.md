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

<!-- PLATAFORMAS:INICIO -->
## Plataformas: Windows · Android (APK) · Termux y espejo GitHub <-> GitLab

| Plataforma | Versión en este repo | Uso |
|---|---|---|
| Linux | Programa principal del repo (`PoliceContactos/PoliceContactos.csproj`) | Ejecuta el programa como indica el README principal |
| Windows | `windows/police-alcobendas-finder.cmd` / `windows/police-alcobendas-finder.ps1`, o el proyecto .NET: `PoliceContactos/PoliceContactos.csproj` | `powershell -ExecutionPolicy Bypass -File windows\police-alcobendas-finder.ps1 --list` · `windows\police-alcobendas-finder.cmd` |
| Android (APK) | `android/police-alcobendas-finder.apk` (WebView + puente a Termux) | Instala el APK y pulsa «Ejecutar en Termux» (requiere Termux de F-Droid) |
| Termux | `termux/police-alcobendas-finder.sh` | `bash termux/police-alcobendas-finder.sh --install` · `bash termux/police-alcobendas-finder.sh --list` · `bash termux/police-alcobendas-finder.sh --run 1` |

- **Espejo bidireccional automático:** GitHub: https://github.com/BENDER35/police-alcobendas-finder · GitLab: https://gitlab.com/BENDER_5000/police-alcobendas-finder
- GitLab → GitHub: *push mirror* nativo de GitLab (Settings → Repository → Mirroring) + respaldo `mirror-pull-gitlab.yml`.
- GitHub → GitLab: workflow `mirror-to-gitlab.yml` + `scripts/mirror.sh --to gitlab` (sin `--force`; si diverge, avisa).
- Verificar sin escribir: `bash scripts/mirror.sh --to gitlab --verify` y `bash scripts/mirror.sh --to github --verify`.
- Detalle completo y comandos de compilación: [`PLATAFORMAS.md`](PLATAFORMAS.md).
<!-- PLATAFORMAS:FIN -->
