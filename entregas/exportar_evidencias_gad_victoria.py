# -*- coding: utf-8 -*-
"""
EXPORTADOR DE EVIDENCIAS TÉCNICAS (ANEXOS 1–5) — ENTREGABLE NO. 1 (UEA)
Caso de Estudio: GAD Parroquial Rural de La Victoria (Macará, Loja, Ecuador)
Asignatura: Seguridad Informática (UEA-L-UFPTI-015) — Paralelo A
Docente: Mgs. Edwin Gustavo Fernández Sánchez
Integrantes:
  - Johnny Edith Conde Paucar
  - Yunny Viviana Cuevas Santacruz
  - Dioselin Gabriela Chileno Mendoza
  - Jennyfer Klayre Proaño Guevara

Al ejecutar este script se crea la carpeta `evidencias/` con los 5 anexos en Markdown:
  1. 01_fuentes_primarias_web_y_lotaip.md
  2. 02_inventario_y_clasificacion_activos_cid.md
  3. 03_diagrama_general_entorno_inicial.md
  4. 04_tablas_controles_y_matriz_riesgos.md
  5. 05_registro_procedencia_datos.md

Ejecución:
    python exportar_evidencias_gad_victoria.py
"""

import os

DIR_EVID = "evidencias"
os.makedirs(DIR_EVID, exist_ok=True)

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

CONTROLES = [
    ("ACT-01 Base trámites Excel", "Ransomware", "Red LAN plana + USB conectado", "Cifrado de archivos y paralización total", "Respaldo 3-2-1 + antivirus + VLAN (ISO 8.13, CIS 11)"),
    ("ACT-06 Correo Gmail", "Phishing / BEC", "Cuenta compartida sin MFA", "Suplantación institucional y robo de datos", "Cuentas nominales + MFA obligatorio (ISO 8.5, CIS 6)"),
    ("ACT-05 Firma .p12", "Robo / uso indebido", "Archivo guardado sin custodia", "Suplantación legal en SRI/SERCOP/BCE", "Custodia individual y bloqueo 5 min (ISO 5.16)"),
    ("ACT-10 Red LAN/Wi-Fi", "Acceso no autorizado", "Clave compartida sin segmentación", "Movimiento lateral y captura de tráfico", "VLANs + pfSense + WPA2/WPA3 (ISO 8.20-8.22)"),
]

def exportar_anexo_1():
    ruta = os.path.join(DIR_EVID, "01_fuentes_primarias_web_y_lotaip.md")
    contenido = """# Anexo 1 — Levantamiento Documental Público (Fuentes Primarias y LOTAIP 2026)

- **Organización:** Gobierno Autónomo Descentralizado Parroquial Rural de La Victoria
- **Ubicación:** Calle Bernardo Valdivieso y Pichincha, parroquia La Victoria, cantón Macará, provincia de Loja, Ecuador
- **Correo institucional público:** `juntaparroquialvictoria@gmail.com`
- **Teléfono público:** `07 3109326`
- **Portal Nacional de Transparencia (DPE - LOTAIP):** https://transparencia.dpe.gob.ec/
- **Red social institucional:** Página de Facebook del GAD Parroquial Rural de La Victoria
- **Principio ético estricto:** 100% lectura pública pasiva. No se ejecutó ningún escaneo de puertos, análisis activo de vulnerabilidades ni prueba intrusiva sobre sistemas reales.
"""
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(contenido)
    return ruta

def exportar_anexo_2():
    ruta = os.path.join(DIR_EVID, "02_inventario_y_clasificacion_activos_cid.md")
    lineas = [
        "# Anexo 2 — Inventario General de Activos (18 activos) y Clasificación CID",
        "",
        "Escala CID: `1` = Bajo, `2` = Medio, `3` = Alto. Total: `8–9` = **CRÍTICO**, `6–7` = **ALTO**.",
        "Resultado: **13 Críticos (72.2%)** y **5 Altos (27.8%)**.",
        "",
        "| ID | Categoría | Activo de Información | C | I | D | Total | Criticidad | Origen |",
        "| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |",
    ]
    for a in ACTIVOS:
        lineas.append(f"| {a[0]} | {a[1]} | {a[2]} | {a[3]} | {a[4]} | {a[5]} | {a[6]} | {a[7]} | {a[8]} |")
    with open(ruta, "w", encoding="utf-8") as f:
        f.write("\n".join(lineas) + "\n")
    return ruta

def exportar_anexo_3():
    ruta = os.path.join(DIR_EVID, "03_diagrama_general_entorno_inicial.md")
    contenido = """# Anexo 3 — Diagrama General del Entorno Tecnológico Inicial (AS-IS)

## Código Mermaid (Vista de Arquitectura Actual)

```mermaid
flowchart TB
    subgraph EXT["ZONA EXTERNA: Nube y Portales Estatales"]
        GMAIL["Correo Gratuito Gmail\njuntaparroquialvictoria@gmail.com\n(Sin MFA - Compartido) [ACT-06]"]
        FB["Facebook Institucional [ACT-15]"]
        WA["WhatsApp / Celulares [ACT-12]"]
        EST["Portales Estatales\nSRI · SERCOP · BCE [ACT-05]"]
        DPE["Portal DPE — LOTAIP"]
    end

    subgraph PER["PERÍMETRO (Sin Firewall UTM)"]
        CNT["Enlace Fibra CNT [ACT-11/18]"]
        RTR["Router / NAT Básico"]
    end

    subgraph LAN["RED LAN PLANA INTERNA (192.168.1.0/24 — Sin VLANs)"]
        SW["Switch No Administrable [ACT-10]"]
        PC1["PC Principal Secretaría\nExcel/Word [ACT-01/03/09]"]
        PC2["PC Presidencia / Planificación\n[ACT-07/08]"]
        IMP["Impresora / Escáner [ACT-14]"]
        WIFI["AP Wi-Fi Compartido\nWPA2-PSK [ACT-10]"]
        USB["Respaldos USB / Archivo Físico\n[ACT-02/13]"]
    end

    GMAIL & FB & WA & EST & DPE <--> CNT
    CNT --> RTR --> SW
    SW --> PC1 & PC2 & IMP & WIFI
    PC1 -. "Respaldo manual sin 3-2-1" .-> USB
```

## Guía de Lectura
1. La conexión externa ingresa por el enlace de fibra óptica CNT hacia un router básico sin reglas UTM ni IDS/IPS.
2. Todo el tráfico converge en una **red LAN plana (`192.168.1.0/24`)** sin segmentación VLAN.
3. Los respaldos se realizan manualmente en unidades USB/discos externos sin regla 3-2-1 ni cifrado.
"""
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(contenido)
    return ruta

def exportar_anexo_4():
    ruta = os.path.join(DIR_EVID, "04_tablas_controles_y_matriz_riesgos.md")
    lineas = [
        "# Anexo 4 — Tabla Relacional de Controles, Matriz de Riesgos 5×5 y Priorización",
        "",
        "## 1. Tabla Base Relacional (Activo → Amenaza → Vulnerabilidad → Impacto → Control)",
        "",
        "| Activo | Amenaza | Vulnerabilidad | Impacto | Control Recomendado |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for c in CONTROLES:
        lineas.append(f"| {c[0]} | {c[1]} | {c[2]} | {c[3]} | {c[4]} |")

    lineas.extend([
        "",
        "## 2. Matriz Básica de Riesgos 5 × 5 (15 Escenarios)",
        "",
        "`NR = Probabilidad (P: 1–5) × Impacto (I: 1–5)` | **CRÍTICO:** 16–25 | **ALTO:** 10–15 | **MODERADO:** 5–9 | **BAJO:** 1–4",
        "Resumen: **4 Críticos**, **9 Altos**, **2 Moderados**.",
        "",
        "| ID | Activo(s) | Riesgo | P | I | NR | Nivel | Estrategia y Plazo |",
        "| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |",
    ])
    for r in RIESGOS:
        lineas.append(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} |")

    lineas.extend([
        "",
        "## 3. Priorización del Tratamiento en 3 Fases",
        "",
        "1. **Fase 1 (0–30 días · costo casi cero):** MFA obligatorio, cuentas nominales, respaldo 3-2-1 fuera de sitio, UPS + cerradura física, MFA en Facebook y calendario LOTAIP (`R-01`, `R-02`, `R-05`, `R-10`, `R-11`).",
        "2. **Fase 2 (1–3 meses · controles preventivos estructurales):** Segmentación VLAN + firewall pfSense/OPNsense, RBAC / mínimo privilegio, custodia de firmas `.p12`, clasificación LOPDP y bloqueo de USB desconocidos (`R-03`, `R-04`, `R-06`, `R-07`, `R-08`, `R-09`, `R-13`).",
        "3. **Fase 3 (3–6 meses · detección y monitoreo continuo):** Despliegue de Wazuh SIEM open-source, guía de respuesta a incidentes, pruebas trimestrales de restauración, cifrado BitLocker y digitalización de archivos (`R-12`, `R-14`, `R-15`).",
    ])
    with open(ruta, "w", encoding="utf-8") as f:
        f.write("\n".join(lineas) + "\n")
    return ruta

def exportar_anexo_5():
    ruta = os.path.join(DIR_EVID, "05_registro_procedencia_datos.md")
    contenido = """# Anexo 5 — Registro de Procedencia de Datos (Público vs. Generado)

| Etiqueta | Descripción | Ejemplos en el Entregable |
| :--- | :--- | :--- |
| **PÚBLICO** | Verificado en fuentes abiertas oficiales (lectura pasiva) | Ubicación de la oficina (B. Valdivieso y Pichincha), correo `juntaparroquialvictoria@gmail.com`, teléfono `07 3109326`, página de Facebook institucional y Portal LOTAIP 2026 |
| **GENERADO** | Ficticio verosímil creado para modelado académico donde no hay información pública | Topología LAN plana (`192.168.1.0/24`), cantidad de PCs, respaldos manuales en USB, valoraciones CID y estimaciones P×I |
| **MIXTO** | Combina estructura pública con estimaciones operativas | Actas/resoluciones de Junta Parroquial y distribución de personal/funcionarios |
"""
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(contenido)
    return ruta

if __name__ == "__main__":
    archivos = [
        exportar_anexo_1(),
        exportar_anexo_2(),
        exportar_anexo_3(),
        exportar_anexo_4(),
        exportar_anexo_5(),
    ]
    print(f"¡ÉXITO! Se exportaron {len(archivos)} evidencias en la carpeta `{DIR_EVID}/`:")
    for a in archivos:
        print(f"  - {a}")
