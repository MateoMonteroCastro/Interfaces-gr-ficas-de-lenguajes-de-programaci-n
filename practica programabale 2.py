
import dns.resolver
import whois
import os
import platform
import subprocess


def resolve_domain(dominio):
    respuesta = dns.resolver.resolve(dominio, 'A')
    print("\n---------------------------------------------------------------")
    print(f"IP address de {dominio}: {[ip.address for ip in respuesta]}")
    print("---------------------------------------------------------------")


def obtener_whois(dominio):
    info = whois.whois(dominio)
    print(f"\nInformación WhoIs para {dominio}:\n")
    print(info)


def sistema_operativo():
    print("\n---------------------------------------------------------------")
    print("                      INFORMACIÓN OBTENIDA                       ")
    print(f"\n- Nombre del sistema operativo: {os.name}")
    print(f"- Plataforma: {platform.system()}")
    print(f"- Versión del sistema operativo: {platform.version()}")
    print(f"- Arquitectura: {platform.architecture()[0]}")


def ejecutar_comando(comando):
    print(f"**Ejecutando comando**: {comando}")
    resultado = subprocess.run(comando, shell=True, text=True, capture_output=True)
    print("**Salida del comando**:")
    print(resultado.stdout)


def main():
    dominio_ejemplo = "ethicalhacking.com"
    resolve_domain(dominio_ejemplo)
    obtener_whois(dominio_ejemplo)
    sistema_operativo()
    ejecutar_comando("ping -c 4 ethicalhacking.com")


main()
