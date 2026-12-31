import json
import re
import sys
from pathlib import Path

MAXIMO_LINEAS = 30


def revisar(nombre, codigo):
    errores = []
    # Quitar comentarios para no confundirlos con código
    codigo = re.sub(r"/\*.*?\*/|//[^\n]*", "", codigo, flags=re.DOTALL)
    lineas = codigo.splitlines()

    # Detectar catch vacíos o genéricos
    if re.search(r"catch\s*\([^)]*\)\s*\{\s*\}", codigo):
        errores.append("catch vacío.")

    if re.search(r"catch\s*\([^)]*\b(Exception|Throwable)\b", codigo):
        errores.append("captura genérica de excepciones.")

    # Detectar variables de una sola letra
    for linea in lineas:
        if re.search(r"\b(?:int|long|double|float|boolean|char|var|[A-Z]\w*)(?:<[^;(){}]*>)?(?:\[\])*\s+[a-zA-Z]\s*[=;:,)]", linea):
            errores.append(f"variable de una sola letra en: {linea.strip()}")

    # Detectar métodos extensos
    for coincidencia in re.finditer(
        r"\b(?:public|private|protected)\s+[\w<>?,\[\] ]+\s+(\w+)\s*\([^)]*\)\s*(?:throws\s+[\w,\s]+)?\{",
        codigo
    ):
        inicio = coincidencia.end()
        nivel = 1
        posicion = inicio

        while posicion < len(codigo) and nivel > 0:
            if codigo[posicion] == "{":
                nivel += 1
            elif codigo[posicion] == "}":
                nivel -= 1
            posicion += 1

        if codigo[inicio:posicion].count("\n") > MAXIMO_LINEAS:
            errores.append(f"método demasiado extenso: {coincidencia.group(1)}.")

    # Revisar DIP en ServicioRecepcionMp
    if nombre == "ServicioRecepcionMp.java":
        if re.search(r"new\s+(?![A-Z]\w*Exception\b)[A-Z]\w+\s*\(", codigo):
            errores.append("incumplimiento de DIP por instanciar dependencias concretas.")

    # Detectar marcos decorativos en consola
    if re.search(r'System\.out\.print(?:ln)?\s*\([^;]*(?:={4,}|\*{4,}|#{4,}|-{4,})', codigo):
        errores.append("marco decorativo en consola.")

    return errores


def obtener_codigo(argumentos, ruta):
    # write_file trae el archivo completo; edit_file trae solo el cambio
    if "Content" in argumentos:
        return argumentos["Content"]
    actual = ruta.read_text(encoding="utf-8")
    objetivo = argumentos["Target"].replace("\r\n", "\n")
    if objetivo not in actual:
        return argumentos["Replacement"]
    return actual.replace(objetivo, argumentos["Replacement"], 1)


def main():
    respuesta = {"decision": "allow"}
    try:
        evento = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))
        argumentos = evento["toolCall"]["args"]
        ruta = Path(argumentos["Path"])
        if ruta.suffix == ".java":
            if evento.get("workspacePaths"):
                ruta = Path(evento["workspacePaths"][0]) / ruta
            errores = revisar(ruta.name, obtener_codigo(argumentos, ruta))
            if errores:
                motivo = f"HOOK bloqueó {ruta.name}: " + " | ".join(errores)
                respuesta = {"decision": "deny", "reason": motivo}
    except (KeyError, ValueError, OSError) as error:
        respuesta = {"decision": "deny", "reason": f"HOOK no pudo revisar: {error}"}
    print(json.dumps(respuesta))


main()