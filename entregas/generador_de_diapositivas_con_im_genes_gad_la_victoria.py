# -*- coding: utf-8 -*-
"""
GENERADOR DE DIAPOSITIVAS (.PPTX) CON IMÁGENES — AVANCE #01 (UEA)
Caso de Estudio: GAD Parroquial Rural de La Victoria (Macará, Loja, Ecuador)
Asignatura: Seguridad Informática (UEA-L-UFPTI-015) — Paralelo A
Docente: Mgs. Edwin Gustavo Fernández Sánchez

Al ejecutar este script se genera:
  1. Carpeta `imagenes_diapositivas/` con:
       - diagrama_asis.png (Arquitectura actual AS-IS)
       - distribucion_cid.png (Gráfico de 18 activos CID y riesgos)
       - matriz_riesgos_5x5.png (Mapa de calor 5x5)
       - arquitectura_tobe.png (Arquitectura propuesta TO-BE)
  2. Presentación PowerPoint completa (10 diapositivas):
       `DIAPOSITIVAS_AVANCE_01_GAD_La_Victoria.pptx`

Requisitos:
    pip install python-pptx matplotlib numpy
Ejecución:
    python generar_diapositivas_gad_victoria.py
"""

import os
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.colors import ListedColormap
import numpy as np
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# ==============================================================================
# CONFIGURACIÓN DE COLORES Y CARPETAS
# ==============================================================================
DIR_IMG = "imagenes_diapositivas"
os.makedirs(DIR_IMG, exist_ok=True)

AZUL_OSCURO = RGBColor(27, 79, 114)     # #1B4F72
AZUL_MEDIO = RGBColor(40, 116, 166)     # #2874A6
DORADO = RGBColor(245, 176, 65)         # #F5B041
ROJO = RGBColor(192, 57, 43)            # #C0392B
NARANJA = RGBColor(211, 84, 0)          # #D35400
VERDE = RGBColor(22, 160, 133)          # #16A085
GRIS_TEXTO = RGBColor(55, 65, 81)       # #374151
GRIS_FONDO = RGBColor(248, 250, 252)    # #F8FAFC
BLANCO = RGBColor(255, 255, 255)
AZUL_CLARO = RGBColor(214, 234, 248)    # #D6EAF8

# ==============================================================================
# 1. GENERACIÓN DE IMÁGENES PARA LAS DIAPOSITIVAS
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

def generar_img_asis():
    path = os.path.join(DIR_IMG, "diagrama_asis.png")
    fig, ax = plt.subplots(figsize=(10.5, 5.2), dpi=180)
    ax.set_xlim(0, 12); ax.set_ylim(0, 6.2); ax.axis('off')
    fig.patch.set_facecolor('white')
    draw_zone(ax, 0.3, 4.2, 11.4, 1.3, "ZONA EXTERNA: INTERNET, NUBE Y PORTALES ESTATALES", fc="#EBF5FB", ec="#2874A6", tc="#1B4F72")
    draw_box(ax, 0.55, 4.45, 2.1, 0.72, "Gmail Gratuito", "Sin MFA · Compartido\n[ACT-06]", fc="#FDEDEC", ec="#C0392B", tc="#922B21")
    draw_box(ax, 2.9, 4.45, 1.85, 0.72, "Facebook", "Sin MFA verificado\n[ACT-15]", fc="#FEF5E7", ec="#D35400", tc="#A04000")
    draw_box(ax, 5.0, 4.45, 1.85, 0.72, "WhatsApp", "Sin trazabilidad\n[ACT-12]", fc="#FEF5E7", ec="#D35400", tc="#A04000")
    draw_box(ax, 7.1, 4.45, 2.05, 0.72, "SRI / SERCOP / BCE", "Firma .p12\n[ACT-05]", fc="#E8F8F5", ec="#16A085", tc="#0E6251")
    draw_box(ax, 9.4, 4.45, 2.05, 0.72, "Portal DPE", "LOTAIP mensual\n(Transparencia)", fc="#E8F8F5", ec="#16A085", tc="#0E6251")

    draw_zone(ax, 3.4, 3.0, 5.2, 0.9, "PERÍMETRO / ISP (Sin Firewall UTM)", fc="#FEF9E7", ec="#B7950B", tc="#7D6608")
    draw_box(ax, 3.7, 3.16, 2.05, 0.5, "Enlace Fibra CNT", "Internet ISP [ACT-11]", fc="#FFFFFF", ec="#B7950B", tc="#7D6608")
    draw_box(ax, 6.1, 3.16, 2.15, 0.5, "Router NAT Básico", "Sin UTM ni IDS/IPS", fc="#FDEDEC", ec="#C0392B", tc="#922B21")
    draw_arrow(ax, 5.75, 3.41, 6.1, 3.41, color="#7D6608")
    for x1 in [1.6, 3.82, 5.92, 8.12, 10.4]:
        draw_arrow(ax, x1, 4.45, 4.72, 3.66, color="#2874A6", lw=1.0, style="<|-|>")

    draw_zone(ax, 0.3, 0.45, 11.4, 2.25, "RED LAN PLANA INTERNA (192.168.1.0/24 — Sin VLANs)", fc="#F4F6F7", ec="#566573", tc="#2C3E50")
    draw_box(ax, 4.5, 1.85, 3.0, 0.5, "Switch No Administrable", "Mismo dominio [ACT-10]", fc="#FDEDEC", ec="#C0392B", tc="#922B21")
    draw_arrow(ax, 7.17, 3.16, 6.0, 2.35, color="#C0392B", lw=1.4, style="<|-|>")
    draw_box(ax, 0.55, 0.72, 2.1, 0.78, "PC Secretaría", "Excel/Word [ACT-01/09]", fc="#FDEDEC", ec="#C0392B", tc="#922B21")
    draw_box(ax, 2.9, 0.72, 1.9, 0.78, "PC Presidencia", "Estación [ACT-07/08]", fc="#FEF5E7", ec="#D35400", tc="#A04000")
    draw_box(ax, 5.05, 0.72, 1.9, 0.78, "Impresora", "Compartida [ACT-14]", fc="#FFFFFF", ec="#566573", tc="#2C3E50")
    draw_box(ax, 7.2, 0.72, 2.05, 0.78, "AP Wi-Fi", "WPA2-PSK [ACT-10]", fc="#FDEDEC", ec="#C0392B", tc="#922B21")
    draw_box(ax, 9.5, 0.72, 1.95, 0.78, "USB / Archivo", "Sin 3-2-1 [ACT-02/13]", fc="#FEF9E7", ec="#B7950B", tc="#7D6608")
    for x_sw, x_ep in [(5.1, 1.6), (5.6, 3.85), (6.0, 6.0), (6.5, 8.2)]:
        draw_arrow(ax, x_sw, 1.85, x_ep, 1.5, color="#34495E", lw=1.1)
    plt.tight_layout()
    plt.savefig(path, dpi=180, bbox_inches='tight', facecolor='white')
    plt.close()
    return path

def generar_img_cid():
    path = os.path.join(DIR_IMG, "distribucion_cid.png")
    fig, ax = plt.subplots(figsize=(5.2, 3.8), dpi=180)
    sizes = [13, 5]
    labels = ["CRÍTICO (8-9)\n13 activos\n(72.2%)", "ALTO (6-7)\n5 activos\n(27.8%)"]
    colors = ["#C0392B", "#E67E22"]
    ax.pie(sizes, labels=labels, colors=colors, startangle=140,
           wedgeprops=dict(edgecolor='white', linewidth=2.5),
           textprops=dict(fontsize=10, fontweight='bold', color='#1B4F72'))
    ax.set_title("Criticidad CID (18 Activos)", fontsize=12, fontweight='bold', color='#1B4F72', pad=10)
    plt.tight_layout()
    plt.savefig(path, dpi=180, bbox_inches='tight', facecolor='white')
    plt.close()
    return path

def generar_img_matriz_riesgos():
    path = os.path.join(DIR_IMG, "matriz_riesgos_5x5.png")
    riesgos = [
        ("R-01", 4, 5), ("R-02", 5, 4), ("R-03", 4, 4), ("R-05", 4, 4),
        ("R-04", 3, 5), ("R-06", 5, 3), ("R-07", 4, 3), ("R-08", 3, 4),
        ("R-09", 3, 4), ("R-10", 3, 4), ("R-11", 5, 2), ("R-12", 4, 3),
        ("R-13", 4, 3), ("R-14", 3, 3), ("R-15", 2, 4)
    ]
    fig, ax = plt.subplots(figsize=(5.6, 4.6), dpi=180)
    mat = np.zeros((5, 5))
    for p in range(1, 6):
        for i in range(1, 6):
            nr = p * i
            mat[p-1, i-1] = 4 if nr >= 16 else (3 if nr >= 10 else (2 if nr >= 5 else 1))
    cmap = ListedColormap(["#D5F5E3", "#FCF3CF", "#FAD7A0", "#F5B7B1"])
    ax.imshow(mat, cmap=cmap, origin='lower', aspect='auto', vmin=1, vmax=4)
    celdas = {}
    for rid, p, i in riesgos:
        celdas.setdefault((p-1, i-1), []).append(rid)
    for p in range(5):
        for i in range(5):
            nr = (p+1)*(i+1)
            ids = "\n".join(celdas.get((p, i), []))
            ax.text(i, p, f"{nr}" + (f"\n{ids}" if ids else ""), ha='center', va='center',
                    fontsize=7.2, fontweight='bold' if ids else 'normal',
                    color='#922B21' if nr >= 16 else ('#7E5109' if nr >= 10 else '#1D8348'))
    ax.set_xticks(range(5)); ax.set_xticklabels(["1", "2", "3", "4", "5"], fontsize=9, fontweight='bold')
    ax.set_yticks(range(5)); ax.set_yticklabels(["1", "2", "3", "4", "5"], fontsize=9, fontweight='bold')
    ax.set_xlabel("IMPACTO (I)", fontsize=10, fontweight='bold', color='#1B4F72')
    ax.set_ylabel("PROBABILIDAD (P)", fontsize=10, fontweight='bold', color='#1B4F72')
    ax.set_title("Mapa de Calor 5×5 (NR = P × I)", fontsize=11, fontweight='bold', color='#1B4F72', pad=8)
    for x in np.arange(-0.5, 5, 1): ax.axvline(x, color='white', lw=2)
    for y in np.arange(-0.5, 5, 1): ax.axhline(y, color='white', lw=2)
    plt.tight_layout()
    plt.savefig(path, dpi=180, bbox_inches='tight', facecolor='white')
    plt.close()
    return path

def generar_img_tobe():
    path = os.path.join(DIR_IMG, "arquitectura_tobe.png")
    fig, ax = plt.subplots(figsize=(10.5, 4.0), dpi=180)
    ax.set_xlim(0, 12); ax.set_ylim(0, 4.5); ax.axis('off')
    fig.patch.set_facecolor('white')
    draw_box(ax, 4.2, 3.3, 3.6, 0.72, "Firewall pfSense / OPNsense", "ACLs · IDS/IPS · VPN", fc="#D5F5E3", ec="#145A32", tc="#145A32")
    draw_box(ax, 4.6, 2.2, 2.8, 0.62, "Switch Capa 2/3", "802.1Q · Port-Security", fc="#D6EAF8", ec="#1B4F72", tc="#1B4F72")
    draw_arrow(ax, 6.0, 3.3, 6.0, 2.82, color="#145A32", lw=1.6, style="<|-|>")
    for xv, title, sub, fc, ec in [
        (0.45, "VLAN 10 · ADMIN", "192.168.10.0/24\nPresidencia / TI", "#EBF5FB", "#1B4F72"),
        (3.3, "VLAN 20 · OPERATIVA", "192.168.20.0/24\nSecretaría / Tesorería", "#E8F8F5", "#16A085"),
        (6.15, "VLAN 30 · SERVIDORES", "192.168.30.0/24\nWeb · SQL · Wazuh", "#FEF9E7", "#B7950B"),
        (9.0, "VLAN 40 · INVITADOS", "192.168.40.0/24\nWi-Fi WPA2/WPA3", "#FEF5E7", "#D35400"),
    ]:
        draw_box(ax, xv, 0.45, 2.55, 1.15, title, sub, fc=fc, ec=ec, tc=ec, tfs=8.2, sfs=6.8)
        draw_arrow(ax, 6.0, 2.2, xv + 1.27, 1.6, color=ec, lw=1.3)
    plt.tight_layout()
    plt.savefig(path, dpi=180, bbox_inches='tight', facecolor='white')
    plt.close()
    return path

# ==============================================================================
# 2. UTILIDADES DE POWERPOINT (16:9 - 13.333 x 7.5 pulgadas)
# ==============================================================================
def set_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_text(slide, left, top, width, height, text, size=16, bold=False, color=GRIS_TEXTO, align=PP_ALIGN.LEFT):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.name = "Calibri"
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color
    return tb

def add_card(slide, left, top, width, height, fill_color=BLANCO, border_color=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1.2)
    else:
        shape.line.fill.background()
    return shape

def add_header(slide, eyebrow, title, num_str):
    add_text(slide, 0.7, 0.45, 9.0, 0.35, eyebrow, size=11, bold=True, color=AZUL_MEDIO)
    add_text(slide, 0.7, 0.75, 11.5, 0.65, title, size=28, bold=True, color=AZUL_OSCURO)
    # Pie de página discreto
    add_text(slide, 0.7, 7.02, 8.0, 0.3, "UEA · Seguridad Informática · GAD Parroquial Rural de La Victoria", size=10, color=RGBColor(120, 130, 145))
    add_text(slide, 11.5, 7.02, 1.1, 0.3, num_str, size=10, bold=True, color=AZUL_OSCURO, align=PP_ALIGN.RIGHT)

# ==============================================================================
# 3. CONSTRUCCIÓN DE LAS 10 DIAPOSITIVAS
# ==============================================================================
def construir_presentacion(imgs):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # --- SLIDE 1: PORTADA CON INTEGRANTES ---
    s1 = prs.slides.add_slide(blank)
    set_bg(s1, AZUL_OSCURO)
    add_text(s1, 0.9, 1.1, 11.0, 0.4, "ENTREGABLE NO. 1 · GUÍA DE PRÁCTICAS #01 · UEA", size=13, bold=True, color=DORADO)
    add_text(s1, 0.9, 1.55, 11.2, 1.5, "Esquema Integral de\nSeguridad Informática", size=44, bold=True, color=BLANCO)
    add_text(s1, 0.9, 3.15, 10.5, 0.6, "Entorno organizacional, estándares y gestión de riesgos — GAD Parroquial Rural de La Victoria (Macará, Loja)", size=18, color=AZUL_CLARO)
    bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.9), Inches(3.95), Inches(1.4), Inches(0.06))
    bar.fill.solid(); bar.fill.fore_color.rgb = DORADO; bar.line.fill.background()

    add_text(s1, 0.9, 4.35, 5.5, 0.35, "INTEGRANTES", size=12, bold=True, color=DORADO)
    add_text(s1, 0.9, 4.72, 5.8, 1.6,
             "• Johnny Edith Conde Paucar\n"
             "• Yunny Viviana Cuevas Santacruz\n"
             "• Dioselin Gabriela Chileno Mendoza\n"
             "• Jennyfer Klayre Proaño Guevara", size=15, color=BLANCO)

    add_text(s1, 7.2, 4.35, 5.2, 0.35, "DATOS ACADÉMICOS", size=12, bold=True, color=DORADO)
    add_text(s1, 7.2, 4.72, 5.3, 1.6,
             "Docente: Mgs. Edwin Gustavo Fernández Sánchez\n"
             "Asignatura: Seguridad Informática (UEA-L-UFPTI-015)\n"
             "Paralelo A · Diciembre 2026\n"
             "Universidad Estatal Amazónica", size=15, color=AZUL_CLARO)

    # --- SLIDE 2: CONTEXTO INSTITUCIONAL ---
    s2 = prs.slides.add_slide(blank)
    set_bg(s2, BLANCO)
    add_header(s2, "1. CONTEXTO INSTITUCIONAL", "Contexto institucional y delimitación ética", "02/10")
    cards_s2 = [
        (0.7, "Entidad seleccionada", "GAD Parroquial Rural\nde La Victoria\n\nCalle Bernardo Valdivieso y Pichincha, Macará, Loja, Ecuador.", RGBColor(244, 246, 247), AZUL_OSCURO),
        (4.75, "Fuentes primarias reales", "100% lectura pública pasiva\n\nPortal DPE LOTAIP 2026 y correo oficial público.", RGBColor(235, 245, 251), AZUL_MEDIO),
        (8.8, "Principio ético estricto", "Cero escaneo intrusivo\n\nModelado académico Tier 1 (Parcial/Reactivo).", RGBColor(232, 248, 245), VERDE),
    ]
    for x, t, b, fc, tc in cards_s2:
        add_card(s2, x, 2.2, 3.8, 3.8, fc)
        add_text(s2, x + 0.35, 2.65, 3.1, 0.5, t, size=20, bold=True, color=tc)
        add_text(s2, x + 0.35, 3.3, 3.1, 2.2, b, size=16, color=GRIS_TEXTO)

    # --- SLIDE 3: RADIOGRAFÍA REAL ---
    s3 = prs.slides.add_slide(blank)
    set_bg(s3, BLANCO)
    add_header(s3, "2. LOTAIP 2026", "Radiografía operativa del GAD parroquial", "03/10")
    stats = [
        (0.7, "1", "Apoyo TI ocasional", "Sin Unidad TIC ni CISO formal.", ROJO),
        (3.85, "8–12", "Funcionarios", "Distribuidos en 4 unidades.", AZUL_OSCURO),
        (7.0, "0%", "Trámites en línea", "~250 atenciones presenciales/mes.", NARANJA),
        (10.15, "$0", "En ciberseguridad", "Respaldos manuales en USB.", ROJO),
    ]
    for x, num, tit, sub, col in stats:
        add_text(s3, x, 2.5, 2.5, 1.2, num, size=56, bold=True, color=col, align=PP_ALIGN.CENTER)
        add_text(s3, x, 3.85, 2.5, 0.5, tit, size=18, bold=True, color=AZUL_OSCURO, align=PP_ALIGN.CENTER)
        add_text(s3, x, 4.4, 2.5, 1.0, sub, size=15, color=GRIS_TEXTO, align=PP_ALIGN.CENTER)

    # --- SLIDE 4: BRECHAS PÚBLICAS ---
    s4 = prs.slides.add_slide(blank)
    set_bg(s4, GRIS_FONDO)
    add_header(s4, "3. BRECHAS PÚBLICAS", "Brechas de gobernanza digital", "04/10")
    brechas = [
        (0.7, "01 · CORREO E IDENTIDAD", "Cuenta Gmail compartida", "juntaparroquialvictoria@gmail.com usada sin MFA ni trazabilidad.", ROJO),
        (4.75, "02 · CANALES INFORMALES", "Excel, WhatsApp y Facebook", "Gestión de trámites sin sistema web ni control de versiones.", NARANJA),
        (8.8, "03 · NORMATIVA LOPDP", "Sin clasificación de datos", "Cédulas y solicitudes ciudadanas sin cifrado formal.", RGBColor(183, 149, 11)),
    ]
    for x, tag, tit, desc, col in brechas:
        add_card(s4, x, 2.3, 3.8, 3.5, BLANCO, RGBColor(229, 231, 235))
        add_text(s4, x + 0.35, 2.7, 3.1, 0.35, tag, size=11, bold=True, color=col)
        add_text(s4, x + 0.35, 3.15, 3.1, 0.7, tit, size=20, bold=True, color=AZUL_OSCURO)
        add_text(s4, x + 0.35, 3.95, 3.1, 1.4, desc, size=16, color=GRIS_TEXTO)

    # --- SLIDE 5: INVENTARIO CID + IMAGEN ---
    s5 = prs.slides.add_slide(blank)
    set_bg(s5, BLANCO)
    add_header(s5, "4. SECCIÓN 1 · ACTIVOS", "Inventario y clasificación CID (18 activos)", "05/10")
    add_text(s5, 0.7, 1.55, 6.5, 0.4, "18 activos en 9 categorías  |  13 Críticos (72.2%)  |  5 Altos (27.8%)", size=14, bold=True, color=GRIS_TEXTO)
    rows_cid = [
        ("ACT-01", "BD usuarios/trámites Excel", "3-3-3", "9"),
        ("ACT-02", "Actas y resoluciones Junta", "3-3-2", "8"),
        ("ACT-05", "Firmas electrónicas (.p12)", "3-3-2", "8"),
        ("ACT-06", "Correo Gmail compartido", "3-2-3", "8"),
        ("ACT-09", "PC principal Secretaría", "3-3-2", "8"),
        ("ACT-10", "Red LAN/Wi-Fi plana", "2-3-3", "8"),
    ]
    tbl_shape = s5.shapes.add_table(len(rows_cid)+1, 4, Inches(0.7), Inches(2.15), Inches(6.9), Inches(3.8))
    tbl = tbl_shape.table
    headers = ["ID", "Activo núcleo", "C-I-D", "Total"]
    for j, h in enumerate(headers):
        c = tbl.cell(0, j); c.text = h
        c.fill.solid(); c.fill.fore_color.rgb = AZUL_OSCURO
        p = c.text_frame.paragraphs[0]; p.font.bold = True; p.font.size = Pt(13); p.font.color.rgb = BLANCO
    for i, r in enumerate(rows_cid, 1):
        for j, v in enumerate(r):
            c = tbl.cell(i, j); c.text = v
            p = c.text_frame.paragraphs[0]; p.font.size = Pt(12); p.font.color.rgb = ROJO if j == 3 else GRIS_TEXTO
            if j in (0, 3): p.font.bold = True
    s5.shapes.add_picture(imgs["cid"], Inches(7.9), Inches(2.0), width=Inches(4.7))

    # --- SLIDE 6: ARQUITECTURA INICIAL AS-IS (IMAGEN) ---
    s6 = prs.slides.add_slide(blank)
    set_bg(s6, GRIS_FONDO)
    add_header(s6, "5. ARQUITECTURA AS-IS", "Diagrama general del entorno tecnológico inicial", "06/10")
    s6.shapes.add_picture(imgs["asis"], Inches(0.85), Inches(1.55), width=Inches(11.6))

    # --- SLIDE 7: ESTÁNDARES Y NORMATIVA ---
    s7 = prs.slides.add_slide(blank)
    set_bg(s7, BLANCO)
    add_header(s7, "6. SECCIÓN 2 · ESTÁNDARES", "Fundamentos y estándares aplicables", "07/10")
    tiles = [
        (0.7, 2.0, "ISO/IEC 27001 y 27002:2022", "Estructura SGSI y controles físicos/lógicos: RBAC, cifrado y respaldos.", RGBColor(235, 245, 251), AZUL_OSCURO),
        (6.8, 2.0, "NIST CSF 2.0 (2024)", "Estado Tier 1 (parcial/reactivo). Funciones Gobernar, Proteger y Recuperar.", RGBColor(232, 248, 245), RGBColor(14, 98, 81)),
        (0.7, 4.3, "CIS Controls v8 · IG1", "Higiene cibernética esencial para entidades con presupuesto mínimo.", RGBColor(254, 249, 231), RGBColor(125, 102, 8)),
        (6.8, 4.3, "EGSI · LOPDP · LOTAIP", "Cumplimiento legal ecuatoriano en datos personales y transparencia.", RGBColor(244, 246, 247), AZUL_OSCURO),
    ]
    for x, y, tit, desc, fc, tc in tiles:
        add_card(s7, x, y, 5.8, 1.95, fc)
        add_text(s7, x + 0.4, y + 0.35, 5.0, 0.45, tit, size=19, bold=True, color=tc)
        add_text(s7, x + 0.4, y + 0.9, 5.0, 0.8, desc, size=15, color=GRIS_TEXTO)

    # --- SLIDE 8: MATRIZ DE RIESGOS 5x5 + MAPA DE CALOR ---
    s8 = prs.slides.add_slide(blank)
    set_bg(s8, BLANCO)
    add_header(s8, "7. SECCIÓN 3 · NR = P × I", "Evaluación y matriz de riesgos 5×5", "08/10")
    add_text(s8, 0.7, 1.55, 6.5, 0.4, "15 escenarios  |  4 Críticos (16–20)  |  9 Altos  |  2 Moderados", size=14, bold=True, color=ROJO)
    rows_r = [
        ("R-01", "Ransomware PC Secretaría + USB", "4×5", "20"),
        ("R-02", "Phishing / secuestro Gmail", "5×4", "20"),
        ("R-03", "Movimiento lateral red plana", "4×4", "16"),
        ("R-05", "Cortes eléctricos sin UPS", "4×4", "16"),
    ]
    tr_shape = s8.shapes.add_table(len(rows_r)+1, 4, Inches(0.7), Inches(2.15), Inches(6.6), Inches(3.2))
    tr = tr_shape.table
    for j, h in enumerate(["ID", "Riesgo crítico prioritario", "P×I", "NR"]):
        c = tr.cell(0, j); c.text = h
        c.fill.solid(); c.fill.fore_color.rgb = ROJO
        p = c.text_frame.paragraphs[0]; p.font.bold = True; p.font.size = Pt(13); p.font.color.rgb = BLANCO
    for i, r in enumerate(rows_r, 1):
        for j, v in enumerate(r):
            c = tr.cell(i, j); c.text = v
            p = c.text_frame.paragraphs[0]; p.font.size = Pt(12); p.font.color.rgb = ROJO if j == 3 else GRIS_TEXTO
            if j in (0, 3): p.font.bold = True
    add_text(s8, 0.7, 5.55, 6.6, 0.8, "Altos destacados: R-04 firma .p12 (15) · R-06 fuga LOPDP (15) · R-07 Wi-Fi/MITM (12) · R-10 Facebook (12) · R-11 LOTAIP (10).", size=12, color=GRIS_TEXTO)
    s8.shapes.add_picture(imgs["heatmap"], Inches(7.55), Inches(1.65), width=Inches(5.15))

    # --- SLIDE 9: PLAN DE TRATAMIENTO + ARQUITECTURA TO-BE ---
    s9 = prs.slides.add_slide(blank)
    set_bg(s9, GRIS_FONDO)
    add_header(s9, "8. SECCIÓN 3.4 · CIS IG1 + OPEN-SOURCE", "Plan de tratamiento en 3 fases y arquitectura TO-BE", "09/10")
    fases = [
        (0.7, "FASE 1 · 0–30 DÍAS", "• MFA y cuentas nominales.\n• Respaldos 3-2-1.\n• UPS y cerradura física.", ROJO),
        (4.75, "FASE 2 · 1–3 MESES", "• VLANs + pfSense.\n• RBAC y custodia .p12.\n• Clasificación LOPDP.", AZUL_MEDIO),
        (8.8, "FASE 3 · 3–6 MESES", "• Wazuh SIEM open-source.\n• BitLocker en laptops.\n• Pruebas de restauración.", VERDE),
    ]
    for x, tag, body, col in fases:
        add_card(s9, x, 1.55, 3.8, 1.85, BLANCO, RGBColor(229, 231, 235))
        add_text(s9, x + 0.28, 1.75, 3.25, 0.3, tag, size=12, bold=True, color=col)
        add_text(s9, x + 0.28, 2.1, 3.25, 1.15, body, size=13, color=GRIS_TEXTO)
    s9.shapes.add_picture(imgs["tobe"], Inches(1.4), Inches(3.55), width=Inches(10.5))

    # --- SLIDE 10: CONCLUSIONES Y CIERRE ---
    s10 = prs.slides.add_slide(blank)
    set_bg(s10, AZUL_OSCURO)
    add_text(s10, 1.0, 1.35, 11.33, 0.35, "9. CIERRE · CONCLUSIONES", size=13, bold=True, color=DORADO, align=PP_ALIGN.CENTER)
    add_text(s10, 1.0, 1.85, 11.33, 1.0, "Diagnóstico ético y hoja de ruta viable", size=38, bold=True, color=BLANCO, align=PP_ALIGN.CENTER)
    add_text(s10, 1.8, 3.0, 9.73, 0.9,
             "El 72.2% de los activos son críticos. Controles de costo mínimo (MFA, respaldos 3-2-1, pfSense y Wazuh) protegen eficazmente la operación parroquial.",
             size=18, color=AZUL_CLARO, align=PP_ALIGN.CENTER)
    entregas = [
        (1.6, "ENTREGA 02", "Seguridad Web (OWASP)"),
        (5.15, "ENTREGA 03", "Bases de Datos (RBAC)"),
        (8.7, "ENTREGA 04", "Redes LAN/Wi-Fi + Wazuh"),
    ]
    for x, tag, tit in entregas:
        add_card(s10, x, 4.45, 3.05, 1.35, RGBColor(36, 98, 138))
        add_text(s10, x + 0.2, 4.72, 2.65, 0.3, tag, size=11, bold=True, color=DORADO, align=PP_ALIGN.CENTER)
        add_text(s10, x + 0.2, 5.08, 2.65, 0.5, tit, size=15, bold=True, color=BLANCO, align=PP_ALIGN.CENTER)

    salida = "DIAPOSITIVAS_AVANCE_01_GAD_La_Victoria.pptx"
    prs.save(salida)
    print(f"¡ÉXITO! Presentación generada en: {salida}")
    print(f"Imágenes guardadas en: {DIR_IMG}/")

if __name__ == "__main__":
    print("1/2 Generando imágenes de alta resolución...")
    imgs = {
        "asis": generar_img_asis(),
        "cid": generar_img_cid(),
        "heatmap": generar_img_matriz_riesgos(),
        "tobe": generar_img_tobe(),
    }
    print("2/2 Construyendo diapositivas PowerPoint (.pptx)...")
    construir_presentacion(imgs)