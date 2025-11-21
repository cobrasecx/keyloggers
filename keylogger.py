import sys
import time

log_file = "input_log.txt"

def log_input():
    print(f"[*] Iniciando el logger de entrada. Escribe algo y presiona Enter (Ctrl+C para salir).")
    try:
        while True:
            # Lee una línea completa de la entrada estándar (stdin)
            line = sys.stdin.readline()
            if not line:
                break

            # Formatea la entrada con fecha y hora
            timestamp = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())
            log_entry = f"[{timestamp}] {line}"

            # Escribe en el archivo de log
            with open(log_file, "a") as f:
                f.write(log_entry)

            # (Opcional) Imprime la entrada en la consola para saber que funciona
            # print(f"[+] Logged: {line.strip()}") 

    except KeyboardInterrupt:
        print("[*] Logger detenido por el usuario.")
    except Exception as e:
        print(f"[!] Ocurrió un error: {e}")

if __name__ == "__main__":
    log_input()
