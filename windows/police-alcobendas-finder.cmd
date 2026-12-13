@echo off
rem Lanzador Windows para Script de Búsqueda de Datos - Policía Local de Alcobendas (delega en el .ps1 de esta carpeta)
setlocal
powershell -ExecutionPolicy Bypass -File "%~dp0police-alcobendas-finder.ps1" %*
exit /b %ERRORLEVEL%
