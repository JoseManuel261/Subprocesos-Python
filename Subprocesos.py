import subprocess
import sys

def abrir_con_programa(archivo, programa):
    try:
        if sys.platform.startswith('win32'):
            subprocess.Popen([programa, archivo], shell=True)
        else:
            print("Sistema operativo no compatible.")
    except Exception as e:
        print(f"No se pudo abrir {archivo} con {programa}: {e}")

archivos_programas_a_abrir = [
    {"archivo": "", "programa": "calc.exe"},         # Calculadora
    {"archivo": "", "programa": "explorer.exe"},     # Explorador de archivos
    {"archivo": "", "programa": "taskmgr.exe"},      # Administrador de tareas
    {"archivo": "documento.txt", "programa": "notepad.exe"},  # Bloc de notas
    {"archivo": "", "programa": "cmd.exe"},          # Símbolo del sistema
    {"archivo": "", "programa": "powershell.exe"},   # PowerShell
    {"archivo": "", "programa": "control.exe"},      # Panel de control
    {"archivo": "", "programa": "regedit.exe"},      # Editor de registro
    {"archivo": "", "programa": "dxdiag.exe"},       # Diagnóstico DirectX
    {"archivo": "", "programa": "msinfo32.exe"},     # Información del sistema
    {"archivo": "", "programa": "write.exe"},        # WordPad
    {"archivo": "", "programa": "magnify.exe"},      # Lupa
    {"archivo": "", "programa": "osk.exe"},          # Teclado en pantalla
    {"archivo": "", "programa": "mstsc.exe"},        # Escritorio remoto
    {"archivo": "", "programa": "cleanmgr.exe"},     # Liberador de espacio en disco
    {"archivo": "", "programa": "eventvwr.exe"},     # Visor de eventos
    {"archivo": "", "programa": "services.msc"},     # Servicios
    {"archivo": "", "programa": "compmgmt.msc"},     # Administración de equipos
    {"archivo": "", "programa": "perfmon.exe"},      # Monitor de rendimiento
    {"archivo": "", "programa": "SnippingTool.exe"}  # Herramienta de recortes
]

for item in archivos_programas_a_abrir:
    abrir_con_programa(item["archivo"], item["programa"])

