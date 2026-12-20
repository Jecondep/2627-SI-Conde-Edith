Propuesta Consolidada de Trabajo — Entregable No. 1
Caso de Estudio: GAD Parroquial Victoria Loja (Loja, Ecuador)

> *Estado:* ✅ *Fuentes públicas 2026 verificadas y propuesta lista para ejecución*.
> *Alcance de la Entrega 01:* Secciones *1, 2 y 3* de la _Guía de Prácticas #01_ (`UEA-L-UFPTI-015`).
> *Formato de trabajo:* 100 % en archivos Markdown (`.md`) dentro del repositorio.
> *Evidencia documental base:* [01_fuentes_primarias_web_y_lotaip_oct2026.md](./evidencias/01_fuentes_primarias_web_y_lotaip_oct2026.md)

---

1. Diagnóstico Real + Escenario de GAD Parroquial Pequeño (Sin Porcentajes Artificiales)

La revisión pública de *2026* en el Portal Nacional de Transparencia (DPE) y datos institucionales públicos *confirmó exactamente la realidad de un GAD parroquial pequeño con presupuesto limitado y escasos controles de seguridad*:

1.1 Hechos Reales Verificados en Fuentes Públicas (2026)
1. *Escala organizacional:* ~*8–12 personas* (Junta Parroquial, Presidencia, Secretaría-Tesorería y apoyo operativo), atendiendo a la parroquia *La Victoria, cantón Macará*.
2. *Capacidad humana de TI mínima:* Toda el área tecnológica recae en *1 único apoyo informático ocasional*. No existe Unidad de TICs, CISO ni personal dedicado a seguridad informática.
3. *Baja inversión tecnológica:* Compras TI se limitan a equipos básicos de oficina, impresora y tóners, sin partidas visibles para ciberseguridad, licenciamiento especializado o respaldos en nube.
4. *Cero trámites en línea:* Los *∼250 trámites presenciales mensuales* —liderados por _certificados y constancias parroquiales, solicitudes de obra y oficios_— no tienen servicio por internet, obligando al ciudadano a desplazarse físicamente a la oficina del GAD.
5. *Brechas públicas evidentes de gobernanza digital:*
      - Uso institucional de cuenta gratuita compartida (*`juntaparroquialvictoria@gmail.com`* en Presidencia y Secretaría-Tesorería) y correos personales / WhatsApp para atención y coordinación.
      - Sin dominio propio, sin portal web transaccional, sin sistema de gestión documental, Facebook institucional sin MFA verificado, y sin clasificación formal de información reservada.

1.2 Escenario Interno Simulado Éticamente (Estándar de GAD Parroquial Pequeño — NIST Tier 1)
Respetando el principio ético de *jamás escanear ni intervenir infraestructura real*, los componentes internos no públicos se modelan reflejando las condiciones típicas de un GAD parroquial pequeño (_madurez inicial / ad-hoc_):
- *Red interna:* Red LAN plana en la oficina del GAD (switch sin segmentación VLAN entre PCs de Secretaría, Presidencia e impresora) y red Wi-Fi con contraseña compartida (`WPA2-PSK`) sin aislamiento efectivo de visitantes.
- *Servidores y bases de datos locales:* Oficina básica (sin estándar Tier de centro de datos ni redundancia eléctrica completa ante cortes frecuentes) que aloja los sistemas internos críticos: *Base de Trámites y Usuarios en Excel*, *Actas y Resoluciones de Junta Parroquial*, *Información Financiera / Presupuesto* y *Archivos en carpetas compartidas*.
- *Controles ausentes o débiles:* PCs heterogéneas, antivirus básico sin consola EDR centralizada, ausencia de MFA, respaldos manuales en discos USB locales (sin regla 3-2-1 _off-site_, vulnerables a _ransomware_), sin correlación de logs/SIEM ni Plan de Respuesta a Incidentes.

---

2. Propuesta de Contenido por Sección de la Guía UEA (Entregable 01)

Sección 1 — Caracterización del Entorno Organizacional y Activos de Información
- *1.1 y 1.2 Contexto general:* Ficha institucional completa con datos reales LOTAIP 2026 (correo `juntaparroquialvictoria@gmail.com`, 4 unidades orgánicas, ∼8–12 personas, ∼250 trámites presenciales/mes, servicios tecnológicos reales y brechas de conectividad).
- *1.3 y 1.4 Inventario y clasificación de activos (CID):*
    - Matriz de *18 activos principales* distribuidos en las 9 categorías de la guía:
        1. _Aplicaciones web:_ Facebook institucional, Portal DPE LOTAIP y conectores externos (SERCOP/SRI/Banco Central).
        2. _Bases de datos y sistemas internos:_ Base de Trámites en Excel, Actas y Resoluciones, Información Financiera / Presupuesto, Datos Personales de Ciudadanos.
        3. _Información sensible:_ Expedientes sociales y de grupos vulnerables, datos personales (LOPDP), certificados/firmas electrónicas (`.p12` / tokens de Presidencia y Secretaría).
        4. _Infraestructura, endpoints, autenticación y nube:_ PC principal de Secretaría, PCs de atención, red LAN y Wi-Fi de oficina, credenciales/cuentas de correo (`juntaparroquialvictoria@gmail.com` + cuentas personales), dispositivos móviles y Gmail / Facebook / Portal DPE.
    - Valoración *Confidencialidad, Integridad y Disponibilidad (escala Alta / Media / Baja y puntaje 1–3)* conforme al estándar de gestión de activos de *ISO/IEC 27001 / EGSI*.
- *1.5 Diagrama general del entorno tecnológico inicial:*
    - Diagrama arquitectónico del estado actual (red plana, PC principal de Secretaría, atención presencial, Gmail, Facebook, Portal DPE y puntos vulnerables identificados), documentado en *Mermaid* dentro del `.md` y con estructura lista para *Draw.io*.

Sección 2 — Fundamentos, Modelos y Estándares de Seguridad Informática
- *2.1 Conceptos fundamentales aplicados al GAD Victoria Loja:* Análisis práctico de _Confidencialidad_ (LOPDP y expedientes sociales), _Integridad_ (actas, presupuestos y certificados parroquiales), _Disponibilidad_ (atención presencial y PC principal), _Autenticación y Autorización_ (riesgo de cuenta Gmail compartida y falta de RBAC/MFA), _Trazabilidad y No Repudio_ (uso de firma electrónica y registro de trámites) y _Continuidad de Servicios_.
- *2.2 Marcos y estándares de la industria:*
    - *ISO/IEC 27001:2022* e *ISO/IEC 27002:2022* (estructura del SGSI y controles).
    - *NIST Cybersecurity Framework (CSF) 2.0* (_Govern, Identify, Protect, Detect, Respond, Recover_ — ubicando al GAD en _Tier 1: Parcial_).
    - *CIS Critical Security Controls v8 — Grupo de Implementación 1 (`IG1`):* Estándar de la industria específico para organizaciones pequeñas con bajo presupuesto (_Higiene Cibernética Esencial_).
    - *Marco legal ecuatoriano:* *EGSI-MINTEL* (obligatorio para sector público), *LOPDP (2021)* y *LOTAIP*.
- *2.3 Medidas de seguridad física y lógica (estándar y bajo costo):* Controles realistas para un GAD parroquial pequeño: adecuación básica y control de acceso físico a la oficina + UPS, eliminación progresiva de correo Gmail compartido migrando a dominio propio con MFA, política de contraseñas y mínimo privilegio, respaldos automatizados *3-2-1*, segmentación por *VLANs* (Secretaría, Presidencia, Invitados Wi-Fi), parcheo centralizado, antivirus gestionado/EDR ligero, cifrado TLS/reposo y centralización básica de logs (_open-source_).
- *2.4 Tabla relacional maestra:* Cruce `Activo → Amenaza → Vulnerabilidad → Impacto → Control recomendado (ISO 27002 / CIS IG1)`.

Sección 3 — Gestión del Riesgo, Amenazas y Vulnerabilidades
- *3.1 Amenazas internas y externas contextualizadas (11 categorías):*
    - _Ransomware_ paralizando PC principal de Secretaría y archivos Excel.
    - _Phishing / Spear-phishing y BEC_ contra Presidencia y Secretaría-Tesorería, facilitado por la exposición pública del correo `juntaparroquialvictoria@gmail.com`.
    - _Robo o uso indebido de credenciales y tokens de firma electrónica_ (SERCOP, SRI, BCE, Facebook, Gmail).
    - _Accesos no autorizados y movimiento lateral_ en la red LAN plana o desde el Wi-Fi de oficina compartido.
    - _Errores humanos y fallas de configuración_ (publicación accidental de datos personales LOPDP, sobrescritura de archivos Excel, enlaces LOTAIP desactualizados).
    - _Pérdida física o corrupción de información_ por fallas eléctricas y respaldos locales sin copia externa.
- *3.2 Perfiles de posibles atacantes (7 perfiles de la guía):* Funcionario negligente, interno malintencionado / exfuncionario sin revocación de cuenta, atacante externo, grupo ciberdelincuente (_ransomware_/fraude), bots automatizados (escaneo masivo a Gmail y Facebook), actor con interés ilícito (alteración de presupuestos, actas, certificados o pliegos de compras) y actor oportunista en red local/Wi-Fi.
- *3.3 y 3.4 Matriz Básica de Riesgos y Priorización:*
    - Evaluación estándar `Probabilidad (1–5) × Impacto (1–5) = Nivel de Riesgo (1–25)` sobre *15 riesgos clave* del GAD Parroquial Victoria Loja.
    - Plan de tratamiento priorizado por presupuesto limitado:
        - *Prioridad 1 — Atención inmediata ("Quick Wins" de bajo costo y alto impacto):* Erradicación de cuenta Gmail compartida en funciones oficiales + activación de MFA, esquema de respaldos 3-2-1 aislados contra ransomware, MFA en Facebook / verificación de página y revocación de accesos huérfanos.
        - *Prioridad 2 — Controles preventivos estructurales:* Segmentación LAN por VLANs, separación de Wi-Fi de visitantes, RBAC/mínimo privilegio en archivos Excel y carpetas, y endurecimiento (_hardening_) de cuentas y PCs.
        - *Prioridad 3 — Controles detectivos, correctivos y de monitoreo:* Centralización de registros de auditoría (ej. Wazuh open-source), pruebas periódicas de restauración de backups y protocolo básico de respuesta a incidentes.

---

3. Archivos Markdown a Generar para Completar el Entregable No. 1

Si apruebas esta propuesta consolidada, generaremos de inmediato los siguientes archivos `.md` listos para revisión en el repositorio:
Archivo Markdown en `entrega-01-fundamentos-y-riesgos/`	Estado	Contenido
`evidencias/01_fuentes_primarias_web_y_lotaip_oct2026.md`	✅ **Listo**	Datos reales verificados del portal web y matrices LOTAIP de 2026.
`evidencias/02_inventario_y_clasificacion_activos_cid.md`	✅ **Listo**	Secciones **1.3 y 1.4**: Inventario de 18 activos del GAD Victoria Loja y matriz de valoración CID.
`evidencias/03_diagrama_general_entorno_inicial.md`	✅ **Listo**	Sección **1.5**: Diagrama arquitectónico inicial (Mermaid renderizable en GitHub + guía paso a paso para http://Draw.io).
`evidencias/04_tablas_controles_y_matriz_riesgos.md`	✅ **Listo**	Secciones **2.4, 3.3 y 3.4**: Tabla relacional de controles, Matriz de 15 riesgos `5×5` y priorización justificada.
`evidencias/05_registro_procedencia_datos.md`	✅ **Listo**	Registro de procedencia: qué es público verificado y qué es generado.
`documento/INFORME_AVANCE_01_UEA.md`	🔜 Por generar	**Informe formal UEA** completo (Introducción con citas reales **APA 7ma ed. 2022–2026**, Desarrollo, Resultados Secciones 1–3, Conclusiones, Bibliografía y Anexos).
`presentacion/DIAPOSITIVAS_AVANCE_01.md`	🔜 Por generar	**Diapositivas en Markdown (Marp)** listas para proyectar o exportar a PDF/HTML/PPTX.
`guion-video/GUION_EXPOSICION_AVANCE_01.md`	🔜 Por generar	**Guion de video minuto a minuto** sincronizado con cada diapositiva.
