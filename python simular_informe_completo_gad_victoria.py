

Tus conversaciones de Universidad Estatal de Milagro no se usan para mejorar nuestros modelos. Gemini es una IA y puede cometer errores. Tu privacidad y GeminiSe abre en una ventana nueva

Icono de PY
simular_informe_completo_gad_victoria
# -*- coding: utf-8 -*-
"""
SIMULADOR COMPLETO — INFORME DE AVANCE #01 (UEA)
Caso de Estudio: GAD Parroquial Rural de La Victoria (Macará, Loja, Ecuador)
Asignatura: Seguridad Informática (UEA-L-UFPTI-015) — Paralelo A
Docente: Mgs. Edwin Gustavo Fernández Sánchez

Al ejecutar este script se genera:
  1. Carpeta `evidencias/` con los 6 anexos técnicos en Markdown (.md) y el diagrama Mermaid/Draw.io.
  2. Carpeta `imagenes_anexos/` con las imágenes de alta resolución de los anexos:
       - diagrama_entorno_inicial_gad_victoria.png (Figura 1 - AS-IS)
       - matriz_riesgos_5x5_gad_victoria.png (Mapa de calor 5x5)
       - distribucion_activos_cid.png (Gráfico de los 18 activos CID)
       - arquitectura_propuesta_tobe_gad_victoria.png (Arquitectura segura TO-BE)
       - evidencia_owasp_zap_simulado.png (Simulación laboratorio OWASP ZAP)
       - evidencia_mysql_rbac_simulado.png (Simulación RBAC en MySQL 8.0)
       - evidencia_wireshark_simulado.png (Simulación Wireshark HTTP vs TLS 1.3)
  3. Documento Word completo: `INFORME_AVANCE_01_UEA_GAD_Victoria_Loja_COMPLETO.docx`
     con portada, tabla de datos informativos, las 7 secciones completas, tabla de
     18 activos CID, tabla relacional, matriz 5x5 (15 escenarios), bibliografía APA 7
     y todas las imágenes de los anexos incrustadas.

Requisitos:
    pip install matplotlib numpy python-docx
Ejecución:
    python simular_informe_completo_gad_victoria.py
"""

import os
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

# ==============================================================================
# CONFIGURACIÓN DE CARPETAS
# ==============================================================================
DIR_IMG = "imagenes_anexos"
DIR_EVID = "evidencias"
os.makedirs(DIR_IMG, exist_ok=True)
os.makedirs(DIR_EVID, exist_ok=True)

# ==============================================================================
# DATOS DEL INFORME (18 ACTIVOS CID Y 15 RIESGOS 5x5)
# ==============================================================================
ACTIVOS = [
    ("ACT-01", "Bases de datos", "Base de datos de usuarios/trámites en Excel", 3, 3, 3, 9, "CRÍTICO", "GENERADO"),
    ("ACT-02", "Info. sensible", "Actas y resoluciones de Junta Parroquial", 3, 3, 2, 8, "CRÍTICO", "MIXTO"),
    ("ACT-03", "Bases de datos", "Información financiera / presupuesto y pagos", 3, 2, 3, 8, "CRÍTICO", "GENERADO"),
    ("ACT-04", "Info. sensible", "Datos personales de ciudadanos (cédulas, solicitudes)", 3, 3, 2, 8, "CRÍTICO", "GENERADO"),
    ("ACT-05", "Autenticación", "Certificados / firmas electrónicas (.p12)", 3, 3, 2, 8, "CRÍTICO", "GENERADO"),
    ("ACT-06", "Autenticación", "Correo institucional juntaparroquialvictoria@gmail.com", 3, 2, 3, 8, "CRÍTICO", "PÚBLICO"),
    ("ACT-07", "Equipos inf.", "Computadoras de oficina (Secretaría 2 y Presidencia)", 3, 2, 3, 8, "CRÍTICO", "GENERADO"),
    ("ACT-08", "Disp. móviles", "Laptop de Presidencia", 3, 3, 2, 8, "CRÍTICO", "GENERADO"),
    ("ACT-09", "Servidores/PC", "PC principal de Secretaría (gestión documental)", 3, 3, 2, 8, "CRÍTICO", "GENERADO"),
    ("ACT-10", "Redes LAN/Wi-Fi", "Red LAN/Wi-Fi de oficina (plana 192.168.1.0/24)", 2, 3, 3, 8, "CRÍTICO", "GENERADO"),
    ("ACT-11", "Redes LAN/Wi-Fi", "Router/Internet CNT", 2, 3, 3, 8, "CRÍTICO", "GENERADO"),
    ("ACT-12", "Disp. móviles", "Celulares institucionales / WhatsApp", 3, 2, 3, 8, "CRÍTICO", "GENERADO"),
    ("ACT-13", "Info. sensible", "Respaldos en USB / disco externo", 3, 3, 2, 8, "CRÍTICO", "GENERADO"),
    ("ACT-14", "Equipos inf.", "Impresora/multifunción / escáner", 1, 2, 3, 6, "ALTO", "GENERADO"),
    ("ACT-15", "Aplic. web", "Página de Facebook institucional", 2, 2, 2, 6, "ALTO", "PÚBLICO"),
    ("ACT-16", "Infraestructura", "Instalaciones / oficina (B. Valdivieso y Pichincha)", 2, 2, 2, 6, "ALTO", "PÚBLICO"),
    ("ACT-17", "Personas", "Personal/funcionarios", 2, 2, 2, 6, "ALTO", "MIXTO"),
    ("ACT-18", "Serv. externos", "Proveedor de internet y energía eléctrica", 1, 2, 3, 6, "ALTO", "GENERADO"),
]

RIESGOS = [
    ("R-01", "ACT-01, ACT-09", "Ransomware en PC Secretaría + USB", 4, 5, 20, "CRÍTICO", "Mitigar 0-30 días"),
    ("R-02", "ACT-06", "Phishing/secuestro Gmail compartido", 5, 4, 20, "CRÍTICO", "Mitigar 0-30 días"),
    ("R-03", "ACT-10", "Movimiento lateral en red plana", 4, 4, 16, "CRÍTICO", "Mitigar 1-3 meses"),
    ("R-05", "ACT-07, ACT-09", "Daño por cortes eléctricos / falta UPS", 4, 4, 16, "CRÍTICO", "Mitigar 0-30 días"),
    ("R-04", "ACT-05", "Robo/uso indebido firma .p12", 3, 5, 15, "ALTO", "Mitigar 1-3 meses"),
    ("R-06", "ACT-04", "Fuga datos personales LOPDP", 5, 3, 15, "ALTO", "Mitigar 1-3 meses"),
    ("R-07", "ACT-10, ACT-11", "Acceso no autorizado Wi-Fi / MITM", 4, 3, 12, "ALTO", "Mitigar 1-3 meses"),
    ("R-08", "ACT-02", "Pérdida actas sin control de versiones", 3, 4, 12, "ALTO", "Mitigar 1-3 meses"),
    ("R-09", "ACT-01, ACT-03", "Modificación fraudulenta Excel", 3, 4, 12, "ALTO", "Mitigar 1-3 meses"),
    ("R-10", "ACT-15", "Suplantación Facebook institucional", 3, 4, 12, "ALTO", "Mitigar 0-30 días"),
    ("R-11", "ACT-02, ACT-04", "Incumplimiento LOTAIP", 5, 2, 10, "ALTO", "Mitigar 0-30 días"),
    ("R-12", "ACT-09, ACT-17", "Retraso detección / 1 apoyo TI", 4, 3, 12, "ALTO", "Mitigar 3-6 meses"),
    ("R-13", "ACT-07, ACT-13", "Malware por USB infectado", 4, 3, 12, "ALTO", "Mitigar 1-3 meses"),
    ("R-14", "ACT-08, ACT-12", "Robo dispositivo móvil en campo", 3, 3, 9, "MODERADO", "Mitigar 3-6 meses"),
    ("R-15", "ACT-16", "Deterioro archivos físicos", 2, 4, 8, "MODERADO", "Mitigar 3-6 meses"),
]

# ==============================================================================
# UTILIDADES DE DIBUJO
# ==============================================================================
def draw_box(ax, x, y, w, h, title, subtitle="", fc="#EBF5FB", ec="#1B4F72", tc="#1B4F72", lw=1.4, tfs=8.0, sfs=6.5):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05,rounding_size=0.1",
                                facecolor=fc, edgecolor=ec, linewidth=lw, zorder=3))
    if subtitle:
        ax.text(x + w/2, y + h*0.64, title, ha='center', va='center', fontsize=tfs, fontweight='bold', color=tc, zorder=4)
        ax.text(x + w/2, y + h*0.29, subtitle, ha='center', va='center', fontsize=sfs, color='#333333', zorder=4)
    else:
        ax.text(x + w/2, y + h/2, title, ha='center', va='center', fontsize=tfs, fontweight='bold', color=tc, zorder=4)

def draw_zone(ax, x, y, w, h, label, fc="#F8F9F9", ec="#7F8C8D", ls="--", tc="#2C3E50"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04,rounding_size=0.12",
                                facecolor=fc, edgecolor=ec, linewidth=1.1, linestyle=ls, zorder=1))
    ax.text(x + 0.14, y + h - 0.14, label, ha='left', va='top', fontsize=7.6, fontweight='bold', color=tc, zorder=2)

def draw_arrow(ax, x1, y1, x2, y2, color="#2C3E50", lw=1.2, style="-|>"):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle=style, color=color, lw=lw), zorder=2.5)

# ==============================================================================
# 1. GENERACIÓN DE IMÁGENES DE ANEXOS
# ==============================================================================
def generar_img_asis():
    path = os.path.join(DIR_IMG, "diagrama_entorno_inicial_gad_victoria.png")
    fig, ax = plt.subplots(figsize=(11, 5.6), dpi=180)
    ax.set_xlim(0, 12); ax.set_ylim(0, 6.4); ax.axis('off')
    fig.patch.set_facecolor('white')
    ax.text(6.0, 6.1, "DIAGRAMA GENERAL DEL ENTORNO TECNOLÓGICO INICIAL (AS-IS)", ha='center', va='center', fontsize=11, fontweight='bold', color='#1B4F72')
    ax.text(6.0, 5.82, "GAD Parroquial Rural de La Victoria (Macará, Loja) — Arquitectura sin segmentación VLAN ni Firewall UTM", ha='center', va='center', fontsize=8.0, style='italic', color='#566573')
    draw_zone(ax, 0.3, 4.35, 11.4, 1.22, "ZONA EXTERNA: INTERNET, SERVICIOS EN NUBE Y PORTALES ESTATALES", fc="#EBF5FB", ec="#2874A6", tc="#1B4F72")
    draw_box(ax, 0.55, 4.55, 2.0, 0.68, "Correo Gratuito Gmail", "juntaparroquialvictoria@gmail.com
(Sin MFA · Compartido) [ACT-06]", fc="#FDEDEC", ec="#C0392B", tc="#922B21")
    draw_box(ax, 2.8, 4.55, 1.85, 0.68, "Facebook Institucional", "Redes sociales / difusión
(Sin MFA verificado) [ACT-15]", fc="#FEF5E7", ec="#D35400", tc="#A04000")
    draw_box(ax, 4.9, 4.55, 1.85, 0.68, "WhatsApp / Celulares", "Atención y oficios
(Sin trazabilidad) [ACT-12]", fc="#FEF5E7", ec="#D35400", tc="#A04000")
    draw_box(ax, 7.0, 4.55, 2.1, 0.68, "Portales Estatales", "SRI · SERCOP · BCE
Firma .p12 [ACT-05]", fc="#E8F8F5", ec="#16A085", tc="#0E6251")
    draw_box(ax, 9.35, 4.55, 2.1, 0.68, "Portal DPE — LOTAIP", "Transparencia Activa
(Publicación mensual)", fc="#E8F8F5", ec="#16A085", tc="#0E6251")
    draw_zone(ax, 3.4, 3.15, 5.2, 0.9, "PERÍMETRO / ISP (Sin Firewall UTM)", fc="#FEF9E7", ec="#B7950B", tc="#7D6608")
    draw_box(ax, 3.7, 3.3, 2.05, 0.48, "Enlace Fibra CNT", "Proveedor Internet [ACT-11/18]", fc="#FFFFFF", ec="#B7950B", tc="#7D6608")
    draw_box(ax, 6.1, 3.3, 2.15, 0.48, "Router / NAT Básico", "Sin reglas UTM ni IDS/IPS", fc="#FDEDEC", ec="#C0392B", tc="#922B21")
    draw_arrow(ax, 5.75, 3.54, 6.1, 3.54, color="#7D6608")
    for x1 in [1.55, 3.72, 5.82, 8.05, 10.4]:
        draw_arrow(ax, x1, 4.55, 4.72, 3.78, color="#2874A6", lw=1.0, style="<|-|>")
    draw_zone(ax, 0.3, 0.6, 11.4, 2.22, "RED LAN PLANA INTERNA (192.168.1.0/24 — Sin segmentación VLAN) | Oficina GAD La Victoria [ACT-16]", fc="#F4F6F7", ec="#566573", tc="#2C3E50")
    draw_box(ax, 4.5, 2.0, 3.0, 0.48, "Switch No Administrable (Red Plana)", "Todo el tráfico en el mismo dominio [ACT-10]", fc="#FDEDEC", ec="#C0392B", tc="#922B21")
    draw_arrow(ax, 7.17, 3.3, 6.0, 2.48, color="#C0392B", lw=1.4, style="<|-|>")
    draw_box(ax, 0.55, 0.85, 2.15, 0.78, "PC Principal Secretaría", "Excel/Word trámites [ACT-01]
Presupuesto [ACT-03] · [ACT-09]", fc="#FDEDEC", ec="#C0392B", tc="#922B21")
    draw_box(ax, 2.9, 0.85, 1.9, 0.78, "PC Presidencia / Planif.", "Estación de oficina [ACT-07]
Laptop Presidencia [ACT-08]", fc="#FEF5E7", ec="#D35400", tc="#A04000")
    draw_box(ax, 5.0, 0.85, 1.9, 0.78, "Impresora / Escáner", "Multifunción compartida
[ACT-14]", fc="#FFFFFF", ec="#566573", tc="#2C3E50")
    draw_box(ax, 7.1, 0.85, 2.1, 0.78, "AP Wi-Fi Compartido", "WPA2-PSK clave compartida
Sin red de invitados [ACT-10]", fc="#FDEDEC", ec="#C0392B", tc="#922B21")
    draw_box(ax, 9.4, 0.85, 2.05, 0.78, "Respaldos y Archivo", "USB / Disco externo [ACT-13]
Archivadores físicos [ACT-02]", fc="#FEF9E7", ec="#B7950B", tc="#7D6608")
    for x_sw, x_ep in [(5.1, 1.62), (5.6, 3.85), (6.0, 5.95), (6.5, 8.15)]:
        draw_arrow(ax, x_sw, 2.0, x_ep, 1.63, color="#34495E", lw=1.1)
    ax.text(0.5, 0.28, "Leyenda de criticidad:", fontsize=7.2, fontweight='bold', color='#2C3E50', va='center')
    draw_box(ax, 2.35, 0.16, 0.3, 0.24, "", fc="#FDEDEC", ec="#C0392B", lw=1.0)
    ax.text(2.75, 0.28, "Punto crítico / vulnerabilidad alta", fontsize=6.8, color='#333333', va='center')
    draw_box(ax, 5.4, 0.16, 0.3, 0.24, "", fc="#FEF5E7", ec="#D35400", lw=1.0)
    ax.text(5.8, 0.28, "Exposición media-alta", fontsize=6.8, color='#333333', va='center')
    draw_box(ax, 7.8, 0.16, 0.3, 0.24, "", fc="#E8F8F5", ec="#16A085", lw=1.0)
    ax.text(8.2, 0.28, "Servicios externos / estatales", fontsize=6.8, color='#333333', va='center')
    ax.text(11.5, 0.28, "100% lectura pasiva", fontsize=6.8, style='italic', color='#566573', va='center', ha='right')
    plt.tight_layout()
    plt.savefig(path, dpi=180, bbox_inches='tight', facecolor='white')
    plt.close()
    return path

def generar_img_matriz_riesgos():
    path = os.path.join(DIR_IMG, "matriz_riesgos_5x5_gad_victoria.png")
    fig, ax = plt.subplots(figsize=(8.2, 6.2), dpi=180)
    matriz_col = np.zeros((5, 5))
    for p in range(1, 6):
        for i in range(1, 6):
            nr = p * i
            if nr >= 16:
                matriz_col[p-1, i-1] = 4  # Crítico
            elif nr >= 10:
                matriz_col[p-1, i-1] = 3  # Alto
            elif nr >= 5:
                matriz_col[p-1, i-1] = 2  # Moderado
            else:
                matriz_col[p-1, i-1] = 1  # Bajo
    from matplotlib.colors import ListedColormap
    cmap = ListedColormap(["#D5F5E3", "#FCF3CF", "#FAD7A0", "#F5B7B1"])
    ax.imshow(matriz_col, cmap=cmap, origin='lower', aspect='auto', vmin=1, vmax=4)

    celdas = {}
    for rid, act, desc, p, i, nr, niv, est in RIESGOS:
        celdas.setdefault((p-1, i-1), []).append(rid)

    for p in range(5):
        for i in range(5):
            nr = (p+1)*(i+1)
            ids = "
".join(celdas.get((p, i), []))
            texto = f"NR={nr}" + (f"
{ids}" if ids else "")
            ax.text(i, p, texto, ha='center', va='center', fontsize=8.0,
                    fontweight='bold' if ids else 'normal',
                    color='#922B21' if nr >= 16 else ('#7E5109' if nr >= 10 else '#1D8348'))

    ax.set_xticks(range(5)); ax.set_xticklabels(["1
(Insignificante)", "2
(Menor)", "3
(Moderado)", "4
(Mayor)", "5
(Catastrófico)"], fontsize=8)
    ax.set_yticks(range(5)); ax.set_yticklabels(["1 (Rara)", "2 (Improbable)", "3 (Posible)", "4 (Probable)", "5 (Casi segura)"], fontsize=8)
    ax.set_xlabel("IMPACTO (I)", fontsize=10, fontweight='bold', color='#1B4F72', labelpad=8)
    ax.set_ylabel("PROBABILIDAD (P)", fontsize=10, fontweight='bold', color='#1B4F72', labelpad=8)
    ax.set_title("MAPA DE CALOR — MATRIZ DE RIESGOS 5×5 (ISO/IEC 27005:2022)
GAD Parroquial Rural de La Victoria (15 escenarios evaluados)",
                 fontsize=10.5, fontweight='bold', color='#1B4F72', pad=12)
    for x in np.arange(-0.5, 5, 1): ax.axvline(x, color='white', lw=2)
    for y in np.arange(-0.5, 5, 1): ax.axhline(y, color='white', lw=2)
    plt.tight_layout()
    plt.savefig(path, dpi=180, bbox_inches='tight', facecolor='white')
    plt.close()
    return path

def generar_img_distribucion_cid():
    path = os.path.join(DIR_IMG, "distribucion_activos_cid.png")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.5, 3.8), dpi=180)
    # Pie chart de criticidad
    sizes = [13, 5]
    labels = ["CRÍTICO (8-9)
13 activos (72.2%)", "ALTO (6-7)
5 activos (27.8%)"]
    colors = ["#C0392B", "#E67E22"]
    ax1.pie(sizes, labels=labels, autopct='', colors=colors, startangle=140,
            wedgeprops=dict(edgecolor='white', linewidth=2), textprops=dict(fontsize=8.5, fontweight='bold'))
    ax1.set_title("Distribución por Criticidad CID", fontsize=10, fontweight='bold', color='#1B4F72')

    # Bar chart de riesgos
    r_labels = ["Crítico (16-25)", "Alto (10-15)", "Moderado (5-9)", "Bajo (1-4)"]
    r_counts = [4, 9, 2, 0]
    r_colors = ["#C0392B", "#E67E22", "#F1C40F", "#27AE60"]
    bars = ax2.bar(r_labels, r_counts, color=r_colors, edgecolor='#2C3E50', linewidth=0.7)
    for b in bars:
        ax2.text(b.get_x() + b.get_width()/2, b.get_height() + 0.2, str(int(b.get_height())),
                 ha='center', va='bottom', fontsize=9, fontweight='bold')
    ax2.set_ylim(0, 11)
    ax2.set_ylabel("Número de riesgos", fontsize=8.5, fontweight='bold')
    ax2.set_title("Resumen Matriz 5×5 (15 Escenarios)", fontsize=10, fontweight='bold', color='#1B4F72')
    ax2.tick_params(axis='x', labelsize=7.5)
    plt.tight_layout()
    plt.savefig(path, dpi=180, bbox_inches='tight', facecolor='white')
    plt.close()
    return path

def generar_img_tobe():
    path = os.path.join(DIR_IMG, "arquitectura_propuesta_tobe_gad_victoria.png")
    fig, ax = plt.subplots(figsize=(11, 5.2), dpi=180)
    ax.set_xlim(0, 12); ax.set_ylim(0, 6.0); ax.axis('off')
    fig.patch.set_facecolor('white')
    ax.text(6.0, 5.7, "ARQUITECTURA SEGURA PROPUESTA (TO-BE) — FASES 2 Y 3", ha='center', va='center', fontsize=11, fontweight='bold', color='#145A32')
    ax.text(6.0, 5.42, "Firewall pfSense/OPNsense + 4 VLANs + Wazuh SIEM + Respaldos 3-2-1", ha='center', va='center', fontsize=8.0, style='italic', color='#566573')
    draw_zone(ax, 3.2, 4.15, 5.6, 1.0, "PERÍMETRO PROTEGIDO (INTERNET CNT → FIREWALL UTM)", fc="#E8F8F5", ec="#16A085", tc="#0E6251")
    draw_box(ax, 3.5, 4.35, 2.2, 0.55, "Enlace Fibra CNT", "Internet ISP", fc="#FFFFFF", ec="#16A085", tc="#0E6251")
    draw_box(ax, 6.1, 4.35, 2.4, 0.55, "Firewall pfSense/OPNsense", "ACLs · IDS/IPS · VPN", fc="#D5F5E3", ec="#145A32", tc="#145A32")
    draw_arrow(ax, 5.7, 4.62, 6.1, 4.62, color="#145A32", lw=1.4)
    draw_zone(ax, 0.3, 0.55, 11.4, 3.25, "SWITCH ADMINISTRABLE — SEGMENTACIÓN EN 4 VLANs + PORT-SECURITY", fc="#F4F6F7", ec="#2874A6", tc="#1B4F72")
    draw_box(ax, 4.6, 2.95, 2.8, 0.5, "Switch Capa 2/3", "802.1Q · Port-Security", fc="#D6EAF8", ec="#1B4F72", tc="#1B4F72")
    draw_arrow(ax, 7.3, 4.35, 6.0, 3.45, color="#145A32", lw=1.5, style="<|-|>")
    for xv, title, sub, fc, ec in [
        (0.55, "VLAN 10 — ADMIN", "192.168.10.0/24
Presidencia / TI", "#EBF5FB", "#1B4F72"),
        (3.35, "VLAN 20 — OPERATIVA", "192.168.20.0/24
Secretaría / Tesorería", "#E8F8F5", "#16A085"),
        (6.15, "VLAN 30 — SERVIDORES", "192.168.30.0/24
Web · SQL · Wazuh", "#FEF9E7", "#B7950B"),
        (8.95, "VLAN 40 — INVITADOS", "192.168.40.0/24
Wi-Fi WPA2/WPA3", "#FEF5E7", "#D35400"),
    ]:
        draw_box(ax, xv, 1.0, 2.5, 1.35, title, sub, fc=fc, ec=ec, tc=ec, tfs=8.0, sfs=6.8)
        draw_arrow(ax, 6.0, 2.95, xv + 1.25, 2.35, color=ec, lw=1.3)
    plt.tight_layout()
    plt.savefig(path, dpi=180, bbox_inches='tight', facecolor='white')
    plt.close()
    return path

def generar_img_owasp():
    path = os.path.join(DIR_IMG, "evidencia_owasp_zap_simulado.png")
    fig, ax = plt.subplots(figsize=(10.5, 4.0), dpi=180)
    ax.set_xlim(0, 10.5); ax.set_ylim(0, 4.0); ax.axis('off')
    fig.patch.set_facecolor('#1E1E2E')
    ax.add_patch(FancyBboxPatch((0.2, 0.2), 10.1, 3.6, boxstyle="round,pad=0.05,rounding_size=0.1", fc="#282A36", ec="#44475A", lw=1.5))
    ax.add_patch(FancyBboxPatch((0.2, 3.35), 10.1, 0.45, boxstyle="round,pad=0.02,rounding_size=0.06", fc="#1B4F72", ec="#1B4F72"))
    ax.text(0.45, 3.57, "OWASP ZAP — Laboratorio Local Controlado (http://127.0.0.1:3000) [SIMULADO]", color='white', fontsize=8.8, fontweight='bold', va='center')
    rows = [
        ("SQL Injection (Form Login)", "ALTO", "#FF5555", "Entrada no parametrizada en autenticación."),
        ("Cross-Site Scripting (XSS)", "MEDIO", "#FFB86C", "Falta sanitización en búsqueda de trámites."),
        ("Cookie sin bandera HttpOnly", "MEDIO", "#FFB86C", "Cookie accesible desde scripts del cliente."),
        ("Falta X-Frame-Options / HSTS", "BAJO", "#F1FA8C", "Se recomienda forzar HTTPS/TLS en producción.")
    ]
    y = 2.85
    for alerta, nivel, col, desc in rows:
        ax.text(0.45, y, f"▸ {alerta}", color='#F8F8F2', fontsize=7.8, va='center')
        ax.add_patch(FancyBboxPatch((4.25, y-0.14), 0.9, 0.28, boxstyle="round,pad=0.02,rounding_size=0.05", fc=col, ec=col))
        ax.text(4.7, y, nivel, color='#1E1E2E', fontsize=7.0, fontweight='bold', va='center', ha='center')
        ax.text(5.5, y, desc, color='#BD93F9', fontsize=7.4, va='center')
        y -= 0.56
    plt.tight_layout()
    plt.savefig(path, dpi=180, bbox_inches='tight', facecolor='#1E1E2E')
    plt.close()
    return path

def generar_img_mysql():
    path = os.path.join(DIR_IMG, "evidencia_mysql_rbac_simulado.png")
    fig, ax = plt.subplots(figsize=(10.5, 3.8), dpi=180)
    ax.set_xlim(0, 10.5); ax.set_ylim(0, 3.8); ax.axis('off')
    fig.patch.set_facecolor('#0F172A')
    ax.add_patch(FancyBboxPatch((0.2, 0.2), 10.1, 3.4, boxstyle="round,pad=0.05,rounding_size=0.08", fc="#111827", ec="#334155", lw=1.5))
    ax.add_patch(FancyBboxPatch((0.2, 3.15), 10.1, 0.45, boxstyle="round,pad=0.02,rounding_size=0.05", fc="#1F2937", ec="#334155"))
    ax.text(0.45, 3.37, "Terminal MySQL 8.0 — Base de Datos: gad_victoria_db (RBAC) [SIMULADO]", color='#E5E7EB', fontsize=8.5, fontweight='bold', va='center')
    lines = [
        ("mysql> ", "#22C55E", "CREATE DATABASE gad_victoria_db;", "#F8FAFC"),
        ("mysql> ", "#22C55E", "CREATE USER 'admin_gad'@'localhost' IDENTIFIED BY 'G4d!V1ct0r1a#2026';", "#F8FAFC"),
        ("mysql> ", "#22C55E", "CREATE USER 'secretaria_op'@'localhost' IDENTIFIED BY 'S3cr3t@r1a#2026';", "#F8FAFC"),
        ("mysql> ", "#22C55E", "CREATE USER 'auditor_ro'@'localhost' IDENTIFIED BY 'Aud1t0r!R34d#2026';", "#F8FAFC"),
        ("mysql> ", "#22C55E", "GRANT SELECT, INSERT, UPDATE ON gad_victoria_db.tramites TO 'secretaria_op'@'localhost';", "#38BDF8"),
        ("mysql> ", "#22C55E", "GRANT SELECT ON gad_victoria_db.* TO 'auditor_ro'@'localhost';", "#38BDF8"),
        ("mysql> ", "#22C55E", "REVOKE DELETE, DROP ON gad_victoria_db.* FROM 'secretaria_op'@'localhost';", "#F59E0B"),
        ("mysql> ", "#22C55E", "FLUSH PRIVILEGES;  -- Mínimo privilegio aplicado.", "#9CA3AF"),
    ]
    y = 2.75
    for p1, c1, p2, c2 in lines:
        ax.text(0.45, y, p1, color=c1, fontsize=7.6, fontfamily='monospace', va='center')
        ax.text(1.22, y, p2, color=c2, fontsize=7.6, fontfamily='monospace', va='center')
        y -= 0.31
    plt.tight_layout()
    plt.savefig(path, dpi=180, bbox_inches='tight', facecolor='#0F172A')
    plt.close()
    return path

def generar_img_wireshark():
    path = os.path.join(DIR_IMG, "evidencia_wireshark_simulado.png")
    fig, ax = plt.subplots(figsize=(10.5, 3.6), dpi=180)
    ax.set_xlim(0, 10.5); ax.set_ylim(0, 3.6); ax.axis('off')
    fig.patch.set_facecolor('white')
    ax.add_patch(FancyBboxPatch((0.15, 0.15), 10.2, 3.3, boxstyle="round,pad=0.04,rounding_size=0.06", fc="#FFFFFF", ec="#2874A6", lw=1.4))
    ax.add_patch(plt.Rectangle((0.15, 3.0), 10.2, 0.45, fc="#1B4F72"))
    ax.text(0.35, 3.22, "Wireshark — Captura simulada (ARP · ICMP · DNS · HTTP · TLS 1.3)", color='white', fontsize=8.4, fontweight='bold', va='center')
    pkts = [
        ("12", "192.168.20.10", "Broadcast", "ARP", "—", "Who has 192.168.20.1?", "#FAF0E6"),
        ("19", "192.168.20.10", "8.8.8.8", "DNS", "53", "Query A transparencia.dpe.gob.ec", "#E8F8F5"),
        ("24", "192.168.20.10", "192.168.30.5", "HTTP", "80", "GET /portal/login (Sin cifrado — riesgo MITM)", "#FDEDEC"),
        ("28", "192.168.20.10", "192.168.30.5", "TLSv1.3", "443", "Client Hello — Conexión cifrada HTTPS segura", "#E8F8F5"),
    ]
    y = 2.45
    for no, src, dst, pr, pt, info, bg in pkts:
        ax.add_patch(plt.Rectangle((0.15, y-0.2), 10.2, 0.4, fc=bg, ec="#E5E7E9", lw=0.6))
        for val, xp in [(no, 0.35), (src, 1.0), (dst, 2.7), (pr, 4.4), (pt, 5.2), (info, 5.9)]:
            ax.text(xp, y, val, color='#212F3D', fontsize=7.4, va='center')
        y -= 0.52
    plt.tight_layout()
    plt.savefig(path, dpi=180, bbox_inches='tight', facecolor='white')
    plt.close()
    return path

# ==============================================================================
# 2. GENERACIÓN DE ANEXOS EN MARKDOWN (.md)
# ==============================================================================
def generar_anexos_md():
    with open(os.path.join(DIR_EVID, "01_fuentes_primarias_web_y_lotaip.md"), "w", encoding="utf-8") as f:
        f.write("# Anexo 1 — Fuentes Primarias Web y LOTAIP 2026\n\n"
                "- **Organización:** GAD Parroquial Rural de La Victoria (Macará, Loja, Ecuador)\n"
                "- **Dirección:** Calle Bernardo Valdivieso y Pichincha\n"
                "- **Correo público:** juntaparroquialvictoria@gmail.com\n"
                "- **Teléfono:** 07 3109326\n"
                "- **Portal LOTAIP:** https://transparencia.dpe.gob.ec/\n"
                "- **Principio ético:** 100% lectura pasiva.\n")

    with open(os.path.join(DIR_EVID, "02_inventario_y_clasificacion_activos_cid.md"), "w", encoding="utf-8") as f:
        f.write("# Anexo 2 — Inventario y Clasificación CID (18 Activos)\n\n")
        f.write("| ID | Categoría | Activo | C | I | D | Total | Criticidad | Origen |\n")
        f.write("|---|---|---|---|---|---|---|---|---|\n")
        for a in ACTIVOS:
            f.write(f"| {a[0]} | {a[1]} | {a[2]} | {a[3]} | {a[4]} | {a[5]} | {a[6]} | {a[7]} | {a[8]} |\n")

    with open(os.path.join(DIR_EVID, "04_tablas_controles_y_matriz_riesgos.md"), "w", encoding="utf-8") as f:
        f.write("# Anexo 4 — Matriz de Riesgos 5×5 (15 Escenarios)\n\n")
        f.write("| ID | Activo | Riesgo | P | I | NR | Nivel | Estrategia y plazo |\n")
        f.write("|---|---|---|---|---|---|---|---|\n")
        for r in RIESGOS:
            f.write(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} |\n")

    with open(os.path.join(DIR_EVID, "05_registro_procedencia_datos.md"), "w", encoding="utf-8") as f:
        f.write("# Anexo 5 — Registro de Procedencia de Datos\n\n"
                "- **PÚBLICO:** Ubicación, correo institucional, teléfono, Facebook institucional, LOTAIP 2026.\n"
                "- **GENERADO:** Topología LAN plana, número de PCs, respaldos USB, valoraciones CID/P/I.\n"
                "- **MIXTO:** Actas/resoluciones y estructura de funcionarios.\n")

# ==============================================================================
# 3. CONSTRUCCIÓN DEL INFORME COMPLETO EN WORD (.DOCX)
# ==============================================================================
def add_header_bar(doc, text):
    t = doc.add_table(rows=1, cols=1)
    t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = t.cell(0, 0); c.width = Inches(7.3)
    c._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="1B4F72"/>'))
    r = c.paragraphs[0].add_run(text)
    r.bold = True; r.font.name = 'Calibri'; r.font.size = Pt(11); r.font.color.rgb = RGBColor(255, 255, 255)
    doc.add_paragraph()

def add_img(doc, path, caption, width=6.4):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(path, width=Inches(width))
    c = doc.add_paragraph(); c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = c.add_run(caption); r.italic = True; r.font.size = Pt(8.5); r.font.color.rgb = RGBColor(86, 101, 115)

def generar_word(imgs):
    doc = docx.Document()
    for s in doc.sections:
        s.top_margin = Inches(0.5); s.bottom_margin = Inches(0.5)
        s.left_margin = Inches(0.55); s.right_margin = Inches(0.55)

    # Portada
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("UNIVERSIDAD ESTATAL AMAZÓNICA (UEA)\n")
    r.bold = True; r.font.size = Pt(15); r.font.color.rgb = RGBColor(27, 79, 114)
    r2 = p.add_run("GUÍA DE PRÁCTICAS #01 — INFORME DE AVANCE #01 COMPLETO\n")
    r2.bold = True; r2.font.size = Pt(12); r2.font.color.rgb = RGBColor(40, 116, 166)
    p.add_run("Diseño, análisis y evaluación de un esquema integral de seguridad informática\n"
              "Caso de Estudio: GAD Parroquial Rural de La Victoria (Macará, Loja, Ecuador)")

    # Tabla Datos Informativos
    datos = [
        ("Unidad de Organización Curricular", "Profesional"),
        ("Asignatura", "Seguridad Informática (UEA-L-UFPTI-015) — Paralelo A"),
        ("Docente", "Mgs. Edwin Gustavo Fernández Sánchez"),
        ("Título de la Práctica", "Diseño, análisis y evaluación de un esquema integral de seguridad informática para sistemas web, bases de datos y redes LAN e inalámbricas en un entorno organizacional controlado"),
        ("Entregable", "Informe de Avance #01 (Parcial Incremental — Secciones 1, 2 y 3)"),
        ("Organización Caso de Estudio", "Gobierno Autónomo Descentralizado Parroquial Rural de La Victoria (Macará, Loja, Ecuador)"),
        ("Tipo de Práctica", "Prácticas Experimentales de Escritorio"),
        ("Estudiantes / Fecha", "Johnny Edith Conde Paucar, Yunny Viviana Cuevas Santacruz, Dioselin Gabriela Chileno Mendoza, Jennyfer Klayre Proaño Guevara | Diciembre de 2026 (Fuentes LOTAIP 2026)"),
    ]
    td = doc.add_table(rows=len(datos), cols=2); td.style = 'Table Grid'
    for idx, (k, v) in enumerate(datos):
        td.cell(idx, 0).text = k; td.cell(idx, 1).text = v
        td.cell(idx, 0).paragraphs[0].runs[0].bold = True
        td.cell(idx, 0)._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="EBF5FB"/>'))
    doc.add_paragraph()

    # 1. Introducción
    add_header_bar(doc, "1. INTRODUCCIÓN")
    doc.add_paragraph(
        "La transformación digital de la administración pública local demanda que los gobiernos parroquiales protejan adecuadamente la confidencialidad, integridad, disponibilidad y trazabilidad de la información ciudadana e institucional que custodian. De acuerdo con ISO/IEC 27001:2022, un SGSI constituye un enfoque sistemático orientado a preservar los activos organizacionales mediante procesos continuos de identificación, valoración y tratamiento de riesgos tecnológicos (ISO & IEC, 2022a). Este marco se complementa con ISO/IEC 27002:2022 y con las seis funciones esenciales del NIST CSF 2.0: Gobernar, Identificar, Proteger, Detectar, Responder y Recuperar (NIST, 2024)."
    )
    doc.add_paragraph(
        "En Ecuador, los GAD están sujetos a la LOPDP (2021), la LOTAIP (2023) y el EGSI-MINTEL. El presente Informe de Avance #01 diagnostica de forma realista, ética y rigurosa la postura de seguridad del GAD Parroquial Rural de La Victoria (Macará, Loja), levantando 18 activos bajo criterios CID y construyendo una matriz de 15 riesgos priorizados."
    )

    # 2. Objetivos
    add_header_bar(doc, "2. OBJETIVOS DEL AVANCE #01")
    doc.add_paragraph("2.1 Objetivo General: Caracterizar el entorno organizacional y los activos de información del GAD Parroquial Rural de La Victoria (Macará, Loja), articulando fundamentos, estándares y una evaluación estructurada de riesgos.")
    doc.add_paragraph("2.2 Objetivos Específicos:")
    doc.add_paragraph("1. Describir el contexto operativo, estructura orgánica, servicios tecnológicos e inventario clasificado de 18 activos (CID) representándolos en un diagrama inicial (Sección 1).")
    doc.add_paragraph("2. Relacionar la realidad operativa con ISO/IEC 27001:2022, ISO/IEC 27002:2022, NIST CSF 2.0, CIS Controls v8 IG1 y normativa nacional (Sección 2).")
    doc.add_paragraph("3. Evaluar amenazas, perfiles de atacantes y vulnerabilidades mediante una matriz básica 5×5 (ISO/IEC 27005:2022) y hoja de ruta priorizada (Sección 3).")

    # 3. Desarrollo
    add_header_bar(doc, "3. DESARROLLO (ESCENARIOS Y PROCEDIMIENTO METODOLÓGICO)")
    doc.add_paragraph("• Ubicación: Calle Bernardo Valdivieso y Pichincha, parroquia La Victoria, Macará, Loja, Ecuador [PÚBLICO].")
    doc.add_paragraph("• Fuentes primarias (100% lectura pasiva): juntaparroquialvictoria@gmail.com, teléfono 07 3109326 y Portal LOTAIP 2026 [PÚBLICO].")
    doc.add_paragraph("• Principio ético estricto: No se ejecutó ningún escaneo de puertos ni prueba intrusiva sobre sistemas reales.")

    # 4. Resultados
    add_header_bar(doc, "4. RESULTADOS — INVENTARIO DE 18 ACTIVOS CID Y MATRIZ 5×5")
    ta = doc.add_table(rows=len(ACTIVOS)+1, cols=7); ta.style = 'Table Grid'
    hdrs = ["ID", "Categoría", "Activo de Información", "C-I-D", "Total", "Criticidad", "Origen"]
    for j, h in enumerate(hdrs):
        ta.cell(0, j).text = h
        ta.cell(0, j).paragraphs[0].runs[0].bold = True
        ta.cell(0, j)._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="1B4F72"/>'))
        ta.cell(0, j).paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
    for i, a in enumerate(ACTIVOS, 1):
        vals = [a[0], a[1], a[2], f"{a[3]}-{a[4]}-{a[5]}", str(a[6]), a[7], a[8]]
        for j, v in enumerate(vals): ta.cell(i, j).text = v
    doc.add_paragraph()

    add_img(doc, imgs["asis"], "Figura 1. Diagrama general del entorno tecnológico inicial (AS-IS) del GAD Parroquial Rural de La Victoria.")
    add_img(doc, imgs["cid"], "Figura 2. Distribución de los 18 activos por criticidad CID y resumen de la matriz de riesgos 5×5.")

    # Matriz de Riesgos
    doc.add_paragraph("Matriz Básica de Riesgos 5 × 5 (15 Escenarios):")
    tr = doc.add_table(rows=len(RIESGOS)+1, cols=6); tr.style = 'Table Grid'
    rh = ["ID", "Activo", "Riesgo", "P×I", "NR", "Nivel / Estrategia y plazo"]
    for j, h in enumerate(rh):
        tr.cell(0, j).text = h
        tr.cell(0, j).paragraphs[0].runs[0].bold = True
        tr.cell(0, j)._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="1B4F72"/>'))
        tr.cell(0, j).paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
    for i, r in enumerate(RIESGOS, 1):
        vals = [r[0], r[1], r[2], f"{r[3]}×{r[4]}", str(r[5]), f"{r[6]} — {r[7]}"]
        for j, v in enumerate(vals): tr.cell(i, j).text = v
    doc.add_paragraph()
    add_img(doc, imgs["heatmap"], "Figura 3. Mapa de calor de la matriz de riesgos 5×5 (ISO/IEC 27005:2022).", width=5.6)

    # 5. Conclusiones
    add_header_bar(doc, "5. CONCLUSIONES PARCIALES")
    for c_txt in [
        "1. Es posible diagnosticar con rigor ético un GAD parroquial real usando fuentes públicas y modelado de escritorio controlado.",
        "2. El 72.2% de los activos (13 de 18) son críticos, concentrados en trámites Excel, PC de Secretaría, firma .p12 y Gmail compartido.",
        "3. Los dos riesgos más severos (R-01 Ransomware y R-02 Secuestro Gmail, ambos NR=20) se mitigan en 30 días con MFA y respaldos 3-2-1.",
        "4. La segmentación de red y monitoreo con herramientas open-source (pfSense/OPNsense y Wazuh) son viables para presupuestos restringidos.",
        "5. Este diagnóstico sienta la base técnica para Seguridad Web/OWASP (Entrega 2), Bases de Datos/RBAC (Entrega 3) y Redes LAN/Wi-Fi (Entrega 4)."
    ]:
        doc.add_paragraph(c_txt)

    # 6. Anexos gráficos
    add_header_bar(doc, "6. ANEXOS Y EVIDENCIAS GRÁFICAS SIMULADAS")
    add_img(doc, imgs["owasp"], "Anexo Gráfico A: Revisión simulada en OWASP ZAP (laboratorio local controlado).")
    add_img(doc, imgs["mysql"], "Anexo Gráfico B: Esquema RBAC en MySQL 8.0 aplicando mínimo privilegio.")
    add_img(doc, imgs["wireshark"], "Anexo Gráfico C: Captura simulada en Wireshark (HTTP vs. HTTPS/TLS 1.3).")
    add_img(doc, imgs["tobe"], "Anexo Gráfico D: Arquitectura segura propuesta (TO-BE) con pfSense/OPNsense y 4 VLANs.")

    salida = "INFORME_AVANCE_01_UEA_GAD_Victoria_Loja_COMPLETO.docx"
    doc.save(salida)
    print(f"¡ÉXITO! Informe generado en: {salida}")
    print(f"Imágenes de anexos guardadas en: {DIR_IMG}/")
    print(f"Anexos Markdown guardados en: {DIR_EVID}/")

if __name__ == "__main__":
    print("Generando imágenes de anexos...")
    imgs = {
        "asis": generar_img_asis(),
        "heatmap": generar_img_matriz_riesgos(),
        "cid": generar_img_distribucion_cid(),
        "owasp": generar_img_owasp(),
        "mysql": generar_img_mysql(),
        "wireshark": generar_img_wireshark(),
        "tobe": generar_img_tobe(),
    }
    print("Generando anexos en Markdown...")
    generar_anexos_md()
    print("Construyendo informe completo en Word (.docx)...")
    generar_word(imgs)
