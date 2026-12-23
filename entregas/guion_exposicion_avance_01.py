# -*- coding: utf-8 -*-
"""
GUION DE EXPOSICIÓN Y VIDEO — ENTREGABLE NO. 1 (UEA)
Caso de Estudio: GAD Parroquial Rural de La Victoria (Macará, Loja, Ecuador)
Asignatura: Seguridad Informática (UEA-L-UFPTI-015) — Paralelo A
Docente: Mgs. Edwin Gustavo Fernández Sánchez
Duración estimada: 06:00 min (rúbrica: 5 a 7 minutos)

Uso:
    python guion_exposicion_avance_01.py
    - Muestra el guion cronometrado lámina por lámina en la terminal.
    - Opcionalmente genera el archivo `GUION_EXPOSICION_AVANCE_01_GAD_Victoria.md`.
"""

GUION = [
    {
        "lamina": 1,
        "titulo": "Portada",
        "tiempo": "00:00 – 00:25",
        "duracion_seg": 25,
        "habla": "Johnny Edith Conde Paucar",
        "en_pantalla": "Portada de DIAPOSITIVAS_AVANCE_01.md / .pptx",
        "texto": (
            "Saludos cordiales. Mi nombre es Johnny Edith Conde Paucar, estudiante de la carrera "
            "de Ingeniería en Telecomunicaciones e Informática de la Universidad Estatal Amazónica. "
            "En esta presentación expongo el primer avance incremental de la Guía de Prácticas "
            "número 1 de Seguridad Informática, enfocado en la caracterización organizacional, "
            "análisis de estándares y gestión de riesgos aplicados al Gobierno Autónomo "
            "Descentralizado Parroquial Rural de La Victoria, cantón Macará, provincia de Loja."
        ),
    },
    {
        "lamina": 2,
        "titulo": "Contexto Institucional y Delimitación Ética",
        "tiempo": "00:25 – 01:05",
        "duracion_seg": 40,
        "habla": "Johnny Edith Conde Paucar",
        "en_pantalla": 'Lámina "1. Contexto Institucional y Delimitación Ética"',
        "texto": (
            "Seleccionamos al GAD Parroquial Victoria Loja por ser un gobierno local cercano a "
            "nuestra realidad, que atiende a la parroquia La Victoria. Metodológicamente aplicamos "
            "una regla ética estricta: cero escaneos o pruebas intrusivas contra servidores reales. "
            "Toda la caracterización proviene de lectura pública pasiva de datos institucionales "
            "públicos y de las matrices oficiales de transparencia LOTAIP en la Defensoría del "
            "Pueblo; mientras que la infraestructura interna no pública se modela reflejando la "
            "realidad estándar de parroquias pequeñas con bajo presupuesto TI, ubicándolo en el "
            "Nivel 1 Parcial o Reactivo del marco NIST."
        ),
    },
    {
        "lamina": 3,
        "titulo": "Brechas Públicas de Gobernanza Digital",
        "tiempo": "01:05 – 01:41",
        "duracion_seg": 36,
        "habla": "Yunny Viviana Cuevas Santacruz",
        "en_pantalla": 'Lámina "2. Brechas Públicas de Gobernanza Digital"',
        "texto": (
            "Sin tocar ningún sistema interno, la sola revisión documental reveló tres brechas "
            "críticas de gobernanza: primero, el uso oficial de la cuenta gratuita compartida "
            "juntaparroquialvictoria@gmail.com, sin doble factor, y el uso de correos personales "
            "y WhatsApp para trámites, lo que elimina la trazabilidad individual. Segundo, trámites "
            "100% presenciales, sin sistema en línea ni pasarela de cobro, con control en Excel "
            "y Word. Y tercero, información reservada sin clasificar pese a manejar datos sensibles "
            "protegidos por la Ley de Protección de Datos Personales, como cédulas y expedientes sociales."
        ),
    },
    {
        "lamina": 4,
        "titulo": "Inventario y Clasificación CID de Activos",
        "tiempo": "01:41 – 02:24",
        "duracion_seg": 42,
        "habla": "Yunny Viviana Cuevas Santacruz",
        "en_pantalla": 'Lámina "3. Inventario y Clasificación CID de Activos"',
        "texto": (
            "Con este contexto levantamos 18 activos principales en las 9 categorías exigidas por "
            "la guía y los evaluamos según Confidencialidad, Integridad y Disponibilidad en escala "
            "de 1 a 3. El resultado muestra que el 72.2% —es decir, 13 de los 18 activos— son de "
            "nivel Crítico. Destacan con puntaje máximo de 9 sobre 9 la base de trámites y usuarios "
            "en Excel, y con 8 sobre 9 las actas de Junta Parroquial, las firmas electrónicas .p12 "
            "para SRI y SERCOP, y la PC principal de Secretaría que representa un punto único de fallo."
        ),
    },
    {
        "lamina": 5,
        "titulo": "Arquitectura Tecnológica Inicial",
        "tiempo": "02:24 – 03:00",
        "duracion_seg": 36,
        "habla": "Dioselin Gabriela Chileno Mendoza",
        "en_pantalla": 'Lámina "4. Arquitectura Tecnológica Inicial" (Diagrama AS-IS)',
        "texto": (
            "En el diagrama general inicial observamos cómo interactúan estas capas. Hacia el "
            "exterior tenemos Gmail, WhatsApp, Facebook y los portales del Estado SRI, SERCOP y DPE. "
            "Al ingresar al edificio del GAD por el enlace de fibra, no existe un firewall dedicado "
            "ni zona desmilitarizada; todo converge en una red LAN plana sin VLANs donde conviven "
            "las PCs de atención, impresoras y puntos Wi-Fi con contraseña compartida. Finalmente, "
            "en la oficina los respaldos son locales en discos USB, quedando expuestos tanto a "
            "ransomware como a cortes eléctricos frecuentes."
        ),
    },
    {
        "lamina": 6,
        "titulo": "Fundamentos y Estándares de la Industria",
        "tiempo": "03:00 – 03:44",
        "duracion_seg": 44,
        "habla": "Dioselin Gabriela Chileno Mendoza",
        "en_pantalla": 'Lámina "5. Fundamentos y Estándares de la Industria"',
        "texto": (
            "Para estructurar los controles alineamos el caso con ISO/IEC 27001 y 27002 versión "
            "2022, el marco NIST CSF 2.0 y la normativa ecuatoriana obligatoria: el Esquema "
            "Gubernamental EGSI del MINTEL, la LOPDP y la LOTAIP. Especialmente incorporamos el "
            "estándar CIS Controls versión 8 en su Grupo de Implementación 1 —higiene cibernética "
            "esencial—, porque es el estándar de la industria diseñado específicamente para "
            "organizaciones pequeñas que cuentan con un solo técnico de TI y presupuesto limitado."
        ),
    },
    {
        "lamina": 7,
        "titulo": "Evaluación y Matriz de Riesgos 5 × 5",
        "tiempo": "03:44 – 04:11",
        "duracion_seg": 28,
        "habla": "Jennyfer Klayre Proaño Guevara",
        "en_pantalla": 'Lámina "6. Evaluación y Matriz de Riesgos 5 × 5"',
        "texto": (
            "Al evaluar 15 escenarios en nuestra matriz cinco por cinco de probabilidad por impacto, "
            "identificamos 4 riesgos críticos y 9 riesgos altos. Los dos riesgos más severos "
            "alcanzan 20 puntos sobre 25: R-01, una infección por ransomware que cifre la PC de "
            "Secretaría y los respaldos USB conectados localmente, paralizando por completo los "
            "trámites presenciales; y R-02, ataques de spear-phishing o secuestro de la cuenta Gmail "
            "compartida sin doble factor de autenticación. Les siguen con 16 puntos el movimiento "
            "lateral por la red plana, R-03, y el daño de archivos por fallas eléctricas sin "
            "protección UPS automatizada, R-05."
        ),
    },
    {
        "lamina": 8,
        "titulo": "Plan de Tratamiento para Bajo Presupuesto",
        "tiempo": "04:11 – 04:48",
        "duracion_seg": 36,
        "habla": "Jennyfer Klayre Proaño Guevara",
        "en_pantalla": 'Lámina "7. Plan de Tratamiento Viable para Bajo Presupuesto"',
        "texto": (
            "Por ello proponemos una hoja de ruta realista en tres fases sin licencias costosas. "
            "En los primeros 30 días, acciones inmediatas de costo casi cero: activar autenticación "
            "multifactor obligatoria en el correo Gmail institucional, automatizar respaldos "
            "cifrados bajo la regla 3-2-1 con una copia aislada fuera de sitio, asegurar la oficina "
            "con UPS y corregir Facebook y matrices LOTAIP. De 1 a 3 meses, segmentar la red y el "
            "Wi-Fi en VLANs usando un firewall open-source como pfSense u OPNsense, retirar permisos "
            "de administrador local y aplicar mínimo privilegio RBAC y clasificación LOPDP. Y de 3 "
            "a 6 meses, centralizar alertas con Wazuh SIEM open-source."
        ),
    },
    {
        "lamina": 9,
        "titulo": "Conclusiones y Proyección Incremental",
        "tiempo": "04:48 – 05:32",
        "duracion_seg": 44,
        "habla": "Johnny Edith Conde Paucar",
        "en_pantalla": 'Lámina "8. Conclusiones y Proyección Incremental"',
        "texto": (
            "En conclusión, demostramos que es posible diagnosticar con rigor ético una parroquia "
            "pequeña real y priorizar controles estándar de alto impacto ajustados a su presupuesto. "
            "Este diagnóstico deja trazado el camino exacto para nuestras siguientes tres entregas "
            "incrementales: seguridad web OWASP en la Entrega 2, seguridad y mínimo privilegio en "
            "bases de datos en la Entrega 3, y simulación de red segmentada y monitoreo en la Entrega 4."
        ),
    },
    {
        "lamina": 10,
        "titulo": "Cierre / Gracias",
        "tiempo": "05:32 – 06:00",
        "duracion_seg": 28,
        "habla": "Todas juntas",
        "en_pantalla": 'Lámina "9. Cierre / Gracias"',
        "texto": (
            "Muchas gracias por su atención. Somos el grupo del GAD Parroquial Victoria Loja. "
            "Muchas gracias."
        ),
    },
]

def mostrar_guion():
    print("=" * 78)
    print("GUION DE EXPOSICIÓN Y VIDEO — ENTREGABLE NO. 1 (UEA)")
    print("Caso de Estudio: GAD Parroquial Rural de La Victoria (Macará, Loja)")
    print("=" * 78)
    for item in GUION:
        print(f"
[LÁMINA {item['lamina']}] {item['titulo']} ({item['tiempo']} · {item['duracion_seg']} s)")
        print(f"Habla: {item['habla']}")
        print(f"En pantalla: {item['en_pantalla']}")
        print(f'Qué decir: "{item["texto"]}"')
        print("-" * 78)

def exportar_markdown(ruta="GUION_EXPOSICION_AVANCE_01_GAD_Victoria.md"):
    lineas = [
        "# Guion de Exposición y Video — Entregable No. 1",
        "## Caso de Estudio: GAD Parroquial Rural de La Victoria (Macará, Loja, Ecuador)",
        "",
        "> **Duración del video:** **06:00 min** (rúbrica: 5 a 7 minutos).",
        "> **Material visual de apoyo:** `DIAPOSITIVAS_AVANCE_01.md` / `DIAPOSITIVAS_AVANCE_01_GAD_La_Victoria.pptx`",
        "",
        "---",
        "",
        "## Guion Cronometrado Lámina por Lámina",
        "",
    ]
    for item in GUION:
        lineas.extend([
            f"### 🎬 Lámina {item['lamina']} — {item['titulo']} (`{item['tiempo']}` · {item['duracion_seg']} s)",
            f"*Habla: {item['habla']}*",
            f"- **En pantalla:** {item['en_pantalla']}",
            "- **Qué decir:**",
            f'  > *"{item["texto"]}"*',
            "",
            "---",
            "",
        ])
    with open(ruta, "w", encoding="utf-8") as f:
        f.write("
".join(lineas))
    print(f"
Archivo Markdown generado correctamente: {ruta}")

if __name__ == "__main__":
    mostrar_guion()
    exportar_markdown()
