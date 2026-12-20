PRESENTACIÓN - AVANCE 01
Esquema Integral de Seguridad Informática
GAD Parroquial Victoria Loja

---

DIAPOSITIVA 1 - PORTADA
*ENTREGABLE No. 1 - GUÍA DE PRÁCTICAS #01*
*Esquema Integral de Seguridad Informática*
*Entorno organizacional, estándares y gestión de riesgos*

Caso de estudio: GAD Parroquial Victoria Loja (Macará, Loja, Ecuador)
Asignatura: Seguridad Informática - UEA-L-UFPTI-015
Carrera: Ingeniería en Telecomunicaciones e Informática - Universidad Estatal Amazónica
Autoras: Johnny Edith Conde Paucar, Yunny Viviana Cuevas Santacruz, Dioselin Gabriela Chileno Mendoza, Jennyfer Klayre Proaño Guevara
Corte documental: Diciembre 2026

---

DIAPOSITIVA 2 - CONTEXTO INSTITUCIONAL
*Contexto institucional y delimitación ética*

Entidad seleccionada: GAD Parroquial Victoria Loja
Dirección: Bernardo Valdivieso y Pichincha, La Victoria, Macará, Loja
Correo público: juntaparroquialvictoria@gmail.com - Teléfono: 07 3109326
Parroquia La Victoria.

Fuentes primarias reales - 100% lectura pública pasiva:
- Portal Nacional de Transparencia DPE: LOTAIP 2026
- Carta de aceptación de prácticas
- Datos institucionales públicos

Principio ético - Cero escaneo intrusivo:
Ninguna prueba sobre la infraestructura real de la institución.
Lo interno no público es un modelo con datos generados (ficticios verosímiles, etiquetados) de una parroquia pequeña de bajo presupuesto TI: NIST CSF Tier 1.

---

DIAPOSITIVA 3 - BRECHAS PÚBLICAS
*Brechas públicas de gobernanza digital*

01 - Correo e identidad fragmentados
juntaparroquialvictoria@gmail.com: cuenta gratuita usada como correo oficial y compartida. Sin MFA. Uso de correos personales y WhatsApp para trámites.

02 - Sin sistema en línea
Trámites 100% presenciales. No hay pasarela de cobro en línea. Control en Excel y Word, sin sistema de gestión documental.

03 - Sin clasificación de reserva
Información reservada sin clasificar. Pese a custodiar datos personales regulados por la LOPDP (cédulas, expedientes sociales).

---

DIAPOSITIVA 4 - INVENTARIO Y CLASIFICACIÓN CID
*Inventario y clasificación CID de activos*

18 activos principales
9 categorías de la guía
13 - 72.2% activos críticos
5 - 27.8% activos altos
3-9 escala C + I + D

ACT-01 Base de trámites y usuarios en Excel - 3 3 3 = 9
ACT-02 Actas, resoluciones y oficios - 2 3 3 = 8
ACT-05 Firmas electrónicas .p12 - SRI, SERCOP - 3 3 2 = 8
ACT-09 PC principal de Secretaría - punto único de fallo - 2 3 3 = 8
ACT-03/04/07 Presupuesto, datos personales y expedientes sociales (LOPDP) - 3 3 2 = 8
ACT-06/15 Correo Gmail institucional; red LAN plana - 2 3 3 = 8

---

DIAPOSITIVA 5 - ARQUITECTURA TECNOLÓGICA INICIAL
*Arquitectura tecnológica inicial*

Nube / exterior: Gmail + WhatsApp + Facebook - Portales SRI, SERCOP, DPE
Brecha: correo gratuito externo sin MFA, sin dominio propio.

Perímetro: Fibra óptica del ISP - Router / NAT básico
Brecha: sin firewall UTM, IDS ni DMZ.

Red interna: LAN plana - PCs de atención - Impresoras - Wi-Fi WPA2-PSK
Brecha: red plana sin VLANs; clave Wi-Fi compartida.

Oficina / Archivo: PC Secretaría + Archivadores físicos - Respaldo en disco USB
Brecha: sin esquema 3-2-1 fuera de sitio; cortes eléctricos.

---

DIAPOSITIVA 6 - FUNDAMENTOS Y ESTÁNDARES
*Fundamentos y estándares de la industria*

Marco del SGSI: ISO/IEC 27001 y 27002:2022
Estructura del SGSI y controles físicos y lógicos: acceso RBAC, criptografía, respaldos, logs y seguridad de redes.

Madurez: NIST CSF 2.0 (2024)
Diagnóstico actual en Tier 1 (parcial / reactivo).
Ruta: Govern, Identify, Protect, Detect, Respond, Recover.

Clave para el caso: CIS Controls v8 - IG1
Higiene cibernética esencial, diseñada para entidades con 1 solo técnico TI y bajo presupuesto.

Marco legal Ecuador: EGSI - LOPDP - LOTAIP
EGSI (MINTEL): ISO 27000 obligatorio en el sector público.
LOPDP (2021): datos ciudadanos y grupos vulnerables.
LOTAIP (2023): transparencia frente a lo confidencial.

---

DIAPOSITIVA 7 - EVALUACIÓN Y MATRIZ DE RIESGOS 5x5
*Evaluación y matriz de riesgos 5 x 5 - NR = Probabilidad x Impacto*

15 escenarios evaluados
4 críticos (16-20)
9 altos (10-15)
2 moderados (8-9)

R-01 Ransomware en PC de Secretaría y archivos Excel sin backup 3-2-1 externo - 4 5 = 20 Crítico - Paralización total de trámites presenciales.
R-02 Spear-phishing o secuestro de cuenta Gmail compartida sin MFA - 5 4 = 20 Crítico - Suplantación oficial, fraude BEC y cero trazabilidad.
R-03 Movimiento lateral y sniffing en red LAN plana sin VLANs - 4 4 = 16 Crítico - Compromiso directo de PCs de Tesorería y Secretaría.
R-05 Fallas eléctricas o daño físico en PC y archivos - 4 4 = 16 Crítico - Pérdida de presupuestos y actas.

Altos destacados: R-04 tokens .p12 (15) - R-06 fuga datos LOPDP (15) - R-07 Wi-Fi compartido (12) - R-08 Excel sin parches (12) - R-09 sin RBAC (12) - R-11 LOTAIP atrasada (10).

---

DIAPOSITIVA 8 - PRIORIZACIÓN
*Priorización justificada - 3 horizontes*

0-30 DÍAS - Quick Wins, costo casi cero:
Activar MFA en Gmail (R-02), respaldos cifrados 3-2-1 desconectados (R-01), UPS con apagado limpio (R-05), depurar Facebook y LOTAIP (R-10, R-11).

1-3 MESES - Controles estructurales:
Segmentar LAN y Wi-Fi en VLANs con pfSense (R-03, R-07), retirar admin local y proteger .p12 (R-04, R-13), RBAC en archivos (R-09), clasificar y cifrar datos LOPDP (R-06).

3-6 MESES - Detección y monitoreo:
Wazuh SIEM open-source (R-12, R-08), probar restauración de respaldos, BitLocker en laptops (R-14).

---

DIAPOSITIVA 9 - CONCLUSIONES Y PROYECCIÓN
*Conclusiones y proyección incremental*

Diagnóstico realista y ético:
Sin ningún escaneo intrusivo, LOTAIP 2026 confirmó las brechas típicas: 1 apoyo TI ocasional, trámites 100% presenciales, cuenta Gmail compartida y 72.2% de activos críticos.

Seguridad viable:
ISO 27001/27002 + NIST CSF 2.0 + CIS Controls IG1 + EGSI/LOPDP protegen la operación parroquial con controles de alto impacto y mínima inversión.

PRÓXIMAS ENTREGAS:
Entrega 02 - Seguridad web: Prototipo de módulo web parroquial (consulta de trámites) diseñado bajo OWASP en laboratorio local.
Entrega 03 - Seguridad en BD: RBAC, mínimo privilegio, respaldos y prevención de SQLi sobre el modelo de datos parroquial.
Entrega 04 - Redes y propuesta final: Simulación de VLANs, firewall, Wi-Fi segura, Wireshark / Wazuh y arquitectura integral definitiva.

---

DIAPOSITIVA 10 - CIERRE / GRACIAS
*¡Gracias!*

Entrega 01 - Fundamentos, Entorno Organizacional y Gestión de Riesgos
GAD Parroquial Victoria Loja - Macará, Loja

Repositorio: https://github.com/Jecondep/2627-SI-Conde-Edith/tree/main/entregas/entrega-01-fundamentos-y-riesgos

Integrantes:
Johnny Edith Conde Paucar, Yunny Viviana Cuevas Santacruz, Dioselin Gabriela Chileno Mendoza, Jennyfer Klayre Proaño Guevara
UEA - Seguridad Informática - Paralelo A
