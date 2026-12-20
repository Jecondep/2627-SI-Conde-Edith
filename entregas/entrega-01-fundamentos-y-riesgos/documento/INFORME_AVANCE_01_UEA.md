UNIVERSIDAD ESTATAL AMAZÓNICA (UEA)
CARRERA DE INGENIERÍA EN TELECOMUNICACIONES E INFORMÁTICA
COMPONENTE DE APLICACIÓN Y EXPERIMENTACIÓN — GUÍA DE PRÁCTICAS #01

DATOS INFORMATIVOS
Campo	Detalle
Unidad de Organización Curricular	Profesional
Asignatura	Seguridad Informática (UEA-L-UFPTI-015)
Título de la Práctica	Diseño, análisis y evaluación de un esquema integral de seguridad informática para sistemas web, bases de datos y redes LAN e inalámbricas en un entorno organizacional controlado
Entregable	Informe de Avance #01 (Parcial Incremental — Secciones 1, 2 y 3)
Organización Caso de Estudio	Gobierno Autónomo Descentralizado Parroquial Rural de La Victoria (GAD Parroquial Victoria Loja, Macará, Loja, Ecuador)
Tipo de Práctica	Prácticas Experimentales de Escritorio
Estudiantes	Johnny Edith Conde Paucar, Yunny Viviana Cuevas Santacruz, Dioselin Gabriela Chileno Mendoza, Jennyfer Klayre Proaño Guevara
Paralelo	A
Fecha de Corte Documental	Diciembre de 2026
---

1. INTRODUCCIÓN

La transformación digital de la administración pública local demanda que los gobiernos parroquiales protejan adecuadamente la confidencialidad, integridad, disponibilidad y trazabilidad de la información ciudadana e institucional que custodian. De acuerdo con la norma internacional ISO/IEC 27001:2022, un Sistema de Gestión de Seguridad de la Información (SGSI) constituye un enfoque sistemático orientado a preservar los activos organizacionales mediante procesos continuos de identificación, valoración y tratamiento de riesgos tecnológicos (International Organization for Standardization [ISO] & International Electrotechnical Commission [IEC], 2022a). Este marco se complementa operativamente con el catálogo de controles organizacionales, de personas, físicos y tecnológicos definido en ISO/IEC 27002:2022 (ISO & IEC, 2022b), así como con la gobernanza estructurada en seis funciones esenciales —Gobernar, Identificar, Proteger, Detectar, Responder y Recuperar— introducida por el Marco de Ciberseguridad NIST CSF 2.0 (National Institute of Standards and Technology [NIST], 2024).

No obstante, la literatura técnica reciente advierte una brecha pronunciada entre las grandes entidades estatales y los gobiernos locales o parroquiales pequeños. Según la Agencia de la Unión Europea para la Ciberseguridad (ENISA, 2024), las administraciones públicas locales se han convertido en objetivos recurrentes de campañas de ransomware, spear-phishing y exfiltración de datos debido a la combinación de alta criticidad social de sus servicios con presupuestos restringidos, plantillas de tecnologías de la información (TI) mínimas y arquitecturas heredadas sin segmentación. Frente a esta realidad presupuestaria, el Center for Internet Security (CIS, 2023) propone dentro de sus CIS Critical Security Controls v8 el Grupo de Implementación 1 (IG1), concebido como el estándar industrial de higiene cibernética esencial para organizaciones pequeñas con recursos humanos y financieros limitados.

En el contexto ecuatoriano, los Gobiernos Autónomos Descentralizados (GAD) parroquiales están sujetos a obligaciones legales concurrentes que refuerzan la necesidad de controles técnicos y administrativos. Por una parte, la Ley Orgánica de Protección de Datos Personales (LOPDP) exige aplicar medidas de seguridad proporcionales al riesgo sobre los datos personales de ciudadanos, servidores públicos y grupos de atención prioritaria (Asamblea Nacional del Ecuador, 2021). Por otra parte, la Ley Orgánica de Transparencia y Acceso a la Información Pública (LOTAIP) reformada en 2023 impone la publicación mensual de matrices de datos abiertos sobre estructura orgánica, personal, servicios y activos de información (Asamblea Nacional del Ecuador, 2023), mientras que el Ministerio de Telecomunicaciones y de la Sociedad de la Información (MINTEL, 2022) establece a través de la Política Nacional de Ciberseguridad y el Esquema Gubernamental de Seguridad de la Información (EGSI) la obligatoriedad de adoptar controles basados en la familia ISO/IEC 27000 en el sector público.

Con base en estos antecedentes, el presente Entregable No. 1 justifica su desarrollo en la necesidad de diagnosticar de forma realista, ética y rigurosa la postura de seguridad de una entidad pública local: el Gobierno Autónomo Descentralizado Parroquial Rural de La Victoria (cantón Macará, provincia de Loja). A partir de evidencia documental pública verificada y del modelado técnico de escritorio propio de una parroquia pequeña con inversión limitada en ciberseguridad, se levanta su inventario de activos bajo criterios CID, se articula el escenario con estándares de la industria y se construye una matriz de riesgos priorizada que servirá de cimiento incremental para las fases posteriores de seguridad web, seguridad en bases de datos y seguridad en redes LAN e inalámbricas.

2. OBJETIVOS DEL AVANCE #01

2.1 Objetivo General
Caracterizar el entorno organizacional y los activos de información del GAD Parroquial Victoria Loja, articulando los fundamentos, estándares de la industria y una evaluación estructurada de riesgos que permita priorizar controles de seguridad viables para un gobierno local pequeño en un escenario académico controlado.

2.2 Objetivos Específicos
1. Describir el contexto operativo, estructura orgánica, servicios tecnológicos e inventario clasificado de activos (Confidencialidad, Integridad y Disponibilidad) del GAD Parroquial Victoria Loja, representándolos en un diagrama general de arquitectura inicial (Sección 1).
2. Relacionar la realidad operativa de la parroquia con los principios fundamentales de seguridad de la información, marcos internacionales (ISO/IEC 27001:2022, ISO/IEC 27002:2022, NIST CSF 2.0, CIS Controls v8 IG1) y normativa nacional (EGSI, LOPDP, LOTAIP), definiendo controles físicos y lógicos aplicables (Sección 2).
3. Evaluar las amenazas internas y externas, perfiles de atacantes y vulnerabilidades mediante una matriz básica de riesgos 5 × 5 (ISO/IEC 27005:2022), justificando una hoja de ruta de tratamiento priorizada bajo criterios de bajo presupuesto y alto impacto (Sección 3).

3. DESARROLLO (ESCENARIOS Y PROCEDIMIENTO METODOLÓGICO)

3.1 Escenario de Aprendizaje y Delimitación Ética
El trabajo se desarrolló combinando un escenario documental primario real con un escenario experimental de escritorio controlado:

- *Ubicación institucional:* Edificio del GAD Parroquial Victoria Loja, situado en la calle Bernardo Valdivieso y Pichincha, parroquia La Victoria, cantón Macará, provincia de Loja, con cobertura territorial sobre la parroquia La Victoria. Correo público: juntaparroquialvictoria@gmail.com, Teléfono: 07 3109326. 🟢
- *Fuentes primarias públicas (100% lectura pasiva):* Carta de aceptación de prácticas, datos de contacto institucional públicos y Portal Nacional de Transparencia de la Defensoría del Pueblo, correspondientes a 2026.
- *Principio ético estricto:* En cumplimiento absoluto de las directrices éticas y legales de la Guía de Prácticas #01, no se ejecutó ningún escaneo de puertos, análisis activo de vulnerabilidades, intento de autenticación ni prueba intrusiva sobre dominios o servidores reales de la institución.
- *Etiquetado de datos (público vs. generado):* todo dato del entregable lleva una etiqueta de procedencia: 🟢 público verificado, 🟣 generado (ficticio verosímil, creado donde no existe información pública) o 🟢🟣 mixto. Los datos 🟣 no describen la infraestructura real de la institución. Las valoraciones CID, las probabilidades y los impactos son juicio del analista. Se omitieron datos personales innecesarios (remuneraciones individuales).
- *Modelado realista de infraestructura interna (🟣 generado):* Aquellos componentes internos no expuestos públicamente (topología LAN interna, esquemas de respaldo y estaciones de atención) se completaron bajo un escenario académico representativo de la realidad estándar de GAD parroquiales pequeños con bajo presupuesto TI y escasos controles de seguridad (NIST CSF Tier 1 — Parcial/Reactivo).

3.2 Procedimiento Desarrollado
1. *Recolección y cruce documental:* Se extrajeron los datos de estructura orgánica, directorio, servicios y contacto institucional público.
2. *Levantamiento y valoración CID de activos:* Se consolidaron 18 activos principales distribuidos en las 9 categorías de la guía, evaluando Confidencialidad, Integridad y Disponibilidad en escala 1 (Bajo) a 3 (Alto) y suma global de 3 a 9.
3. *Modelado arquitectónico inicial:* Se diagramó la arquitectura actual utilizando Mermaid y http://Draw.io, visibilizando flujos ciudadanos, correo institucional, red LAN plana, Wi-Fi compartido y archivos físicos.
4. *Mapeo normativo y evaluación de riesgos:* Siguiendo ISO/IEC 27005:2022, se relacionaron activos, amenazas, vulnerabilidades e impactos con controles ISO/IEC 27002:2022 y CIS IG1, evaluando 15 escenarios de riesgo en una matriz Probabilidad (1–5) × Impacto (1–5).

4. RESULTADOS

4.1 Caracterización del Entorno Organizacional y Activos (Sección 1)

4.1.1 Selección y Contexto General de la Organización (1.1 y 1.2)
El Gobierno Autónomo Descentralizado Parroquial Rural de La Victoria es la entidad de gobierno local encargada de la planificación parroquial (PDYOT), obra pública menor, gestión comunitaria, coordinación con el GAD Municipal de Macará, atención ciudadana y promoción de proyectos sociales y productivos en la parroquia La Victoria.

- *Actividad principal:* Administración pública parroquial y prestación de servicios administrativos, sociales y comunitarios para la parroquia La Victoria.
- *Número aproximado de usuarios:* Personal interno total: ∼8 a 12 personas 🟣, compuestas por Presidente, Vicepresidenta, Vocales, Secretaria-Tesorera y personal de apoyo. De ellos, aproximadamente 5 a 7 usuarios internos operan estaciones informáticas diariamente 🟣.
- *Capacidad de TI:* No cuenta con Unidad de TICs formal. Cuenta con 1 responsable de apoyo informático / técnico ocasional 🟣, sin rol dedicado a seguridad informática.
- *Usuarios externos:* Ciudadanía, moradores y organizaciones comunitarias que generan aproximadamente 250 trámites presenciales mensuales 🟣.
- *Áreas y departamentos:* 1. Procesos Gobernantes: Junta Parroquial y Presidencia. 2. Asesoría y Apoyo: Secretaría-Tesorería (Archivo, Contabilidad, Compras). 3. Agregadores de Valor: Planificación, Obras y Proyectos, Desarrollo Social y Productivo. 4. Participación: Asamblea Parroquial y Consejo de Planificación.
- *Servicios tecnológicos y sistemas principales:* Modalidad 100% presencial en trámites. No existe servicio ni pasarela de cobro en línea. Sistemas: Hojas de cálculo Excel para tesorería y control de trámites 🟣, archivos en Word para actas y oficios 🟣, correo Gmail institucional juntaparroquialvictoria@gmail.com 🟢, WhatsApp para atención ciudadana 🟣, página de Facebook institucional 🟣, acceso a portales estatales (SRI, SERCOP, BCE y Portal DPE LOTAIP) 🟣.

4.1.2 Inventario de Activos y Clasificación CID (1.3 y 1.4)
ID	Categoría	Activo	C	I	D	Total	Criticidad	Origen
ACT-01	Datos	Base de datos de trámites y usuarios en Excel	3	3	3	9	Crítico	🟣
ACT-02	Datos	Actas, resoluciones y oficios de Junta Parroquial	2	3	3	8	Crítico	🟣
ACT-03	Datos	Información financiera / presupuesto y pagos	3	3	2	8	Crítico	🟣
ACT-04	Datos	Datos personales de ciudadanos (cédulas, solicitudes)	3	2	2	7	Crítico	🟣
ACT-05	Identidad	Firmas electrónicas .p12 / claves SRI y SERCOP	3	3	2	8	Crítico	🟣
ACT-06	Servicio	Correo institucional Gmail juntaparroquialvictoria@gmail.com	2	3	3	8	Crítico	🟢🟣
ACT-07	Datos	Expedientes sociales / grupos vulnerables	3	2	2	7	Crítico	🟣
ACT-08	Físico	Expedientes físicos / archivadores	2	2	2	6	Alto	🟣
ACT-09	Hardware	Servidor local / PC principal de Secretaría	2	3	3	8	Crítico	🟣
ACT-10	Software	Sistema de gestión documental en carpetas / Excel	2	3	2	7	Crítico	🟣
ACT-11	Web	Facebook institucional y difusión	1	2	2	5	Alto	🟣
ACT-12	Web	Portal de Transparencia / LOTAIP	1	2	2	5	Alto	🟢
ACT-13	Hardware	Estaciones PC de atención y Presidencia	2	2	3	7	Crítico	🟣
ACT-14	Hardware	Impresora / multifunción / escáner	1	2	3	6	Alto	🟣
ACT-15	Red	Red LAN plana / Wi-Fi de oficina	2	2	3	7	Crítico	🟣
ACT-16	Red	Router / Internet + Wi-Fi compartido	2	2	3	7	Crítico	🟣
ACT-17	Dispositivos móviles	Laptops y móviles de campo / comisiones	2	2	2	6	Alto	🟣
ACT-18	Nube / Externo	Hosting / Cloudflare / Portales Estatales (SRI/SERCOP/DPE)	2	3	3	8	Crítico	🟢
*Resultado: 13 Críticos (72.2%) y 5 Altos (27.8%).*

4.1.3 Diagrama General del Entorno Tecnológico Inicial (1.5)
Edificio GAD Victoria Loja — Bernardo Valdivieso y Pichincha. Ciudadanía → Atención presencial → Secretaría-Tesorería / Presidencia / Planificación → PC + Impresora → Router / Fibra ISP + Wi-Fi compartido (misma LAN) → Correo Gmail + WhatsApp + Facebook + Portales SRI/SERCOP/DPE. Respaldo manual en USB + disco externo, sin 3-2-1 off-site. Archivadores físicos con actas y expedientes. Archivo editable http://Draw.io en evidencias.

4.2 Análisis de Fundamentos, Modelos y Estándares (Sección 2)

4.2.1 Conceptos Básicos Aplicados al Escenario Parroquial (2.1)
1. *Confidencialidad:* Garantizar que datos personales de ciudadanos y expedientes sensibles de grupos vulnerables (ACT-04, ACT-07) solo sean accesibles por personal autorizado.
2. *Integridad:* Preservar exactitud de presupuestos, actas y registros de trámites (ACT-01, ACT-02, ACT-03), impidiendo modificaciones fraudulentas o daños por cortes eléctricos.
3. *Disponibilidad:* Mantener operativos los equipos y atención presencial en horario de atención, así como restablecer el correo y archivos ante fallas.
4. *Autenticación:* Verificar identidad de cada funcionario; actualmente debilitada por uso de correo Gmail compartido sin segundo factor (MFA).
5. *Autorización:* Aplicar control de acceso basado en roles (RBAC) y mínimo privilegio para que cada funcionario solo acceda a lo necesario.
6. *Trazabilidad:* Registrar en bitácoras quién, cuándo y desde qué estación emitió un certificado, modificó un presupuesto o accedió a un expediente.
7. *No repudio:* Asegurar mediante uso individual y custodiado de certificados de Firma Electrónica (.p12 / token) (ACT-05) que ningún funcionario pueda negar autoría de pagos BCE, comprobantes SRI o contratos SERCOP.
8. *Continuidad de servicios:* Capacidad para recuperar archivos críticos y mantener atención ciudadana ante ransomware, daño físico o interrupción eléctrica prolongada.

4.2.2 Relación con Modelos, Estándares y Normativa (2.2)
- *ISO/IEC 27001:2022 e ISO/IEC 27002:2022:* Proveen estructura formal del SGSI (cláusulas 4-10) y los 93 controles agrupados en Organizacionales (5), Personas (6), Físicos (7) y Tecnológicos (8) para subsanar ausencia de políticas, clasificación de activos y controles técnicos en el GAD Victoria Loja.
- *Marco NIST CSF 2.0 (2024):* Permite diagnosticar al GAD en Nivel Tier 1 (Parcial/Reactivo) y ordenar evolución en seis ejes: Govern, Identify, Protect, Detect, Respond y Recover.
- *CIS Controls v8 — Grupo IG1:* Referente práctico central, define 56 subcontroles esenciales de higiene cibernética para organizaciones con 1 solo técnico y presupuesto mínimo.
- *Normativa Ecuatoriana (EGSI-MINTEL, LOPDP y LOTAIP):* EGSI traduce ISO 27001/27002 en obligación administrativa; LOPDP exige medidas técnicas sobre datos personales; LOTAIP obliga a transparentar información pública sin exponer datos reservados ni vulnerar privacidad.

4.2.3 Medidas de Seguridad Física y Lógica Aplicables (2.3)
1. Control de acceso físico: Cerradura, restricción de paso y bitácora de ingreso a oficina y archivadores.
2. Protección de equipos: UPS con apagado limpio, supresores ante tormentas eléctricas, cableado ordenado y aseguramiento de equipos de atención.
3. Copias de seguridad: Transición de respaldo manual en USB local hacia estrategia 3-2-1 (3 copias, 2 soportes, 1 copia cifrada fuera del edificio o nube económica).
4. Antivirus o EDR: Protección antimalware gestionada en todas las estaciones Windows y bloqueo de ejecución en rutas temporales.
5. Actualización de sistemas: Ventana mensual de parches para Windows, Office, navegadores y antivirus.
6. Gestión de contraseñas y MFA: Longitud mínima 12 caracteres, prohibición de contraseñas compartidas y MFA obligatorio en correo Gmail institucional y portales estatales.
7. Políticas de usuarios: Eliminación de administrador local, bloqueo automático en 5 min, correo institucional nominal y revocación inmediata al cesar funciones.
8. Registro de eventos: Activación de logs de autenticación y modificaciones en PCs y correo, centralizados en herramienta ligera open-source (Wazuh).
9. Segmentación de red: División de red plana en VLANs (Administrativo, Financiero, Invitados Wi-Fi) con ACLs y firewall open-source (pfSense / OPNsense).
10. Cifrado: HTTPS/TLS 1.2+ en web, AES-256 en respaldos y expedientes sensibles, BitLocker en laptops de autoridades.

4.2.4 Tabla Relacional de Activos y Controles (2.4)
Se elaboró matriz completa que relaciona activos críticos con amenazas, vulnerabilidades, impacto y controles ISO/IEC 27002 / CIS IG1, documentada en Anexo 4.

4.3 Gestión del Riesgo, Amenazas y Vulnerabilidades (Sección 3)

4.3.1 Amenazas Internas y Externas y Perfiles de Atacantes (3.1 y 3.2)
El análisis evidencia que la combinación de datos de contacto públicos por LOTAIP con cuentas gratuitas compartidas y red plana multiplica la superficie de exposición frente a 11 categorías de amenazas (ransomware sobre PCs de Secretaría, spear-phishing y fraude BEC usando Gmail, movimiento lateral en LAN/Wi-Fi, pérdida de datos por cortes eléctricos, infección vía USB en atención y errores de configuración) y 7 perfiles de atacantes (servidor interno negligente, bots automatizados, ciberdelincuentes de ransomware, ex-funcionario, ladrón oportunista, estafador por phishing y tercero con interés en alterar actas o presupuestos).

4.3.2 Síntesis de la Matriz Básica de Riesgos (3.3)
Matriz completa (15 escenarios). NR = P × I. P e I son juicio del analista.
ID	Activo	Amenaza	Vulnerabilidad	P	I	NR	Nivel	Estrategia
R-01	ACT-01, ACT-09	Ransomware	Red plana + respaldos manuales USB sin copia off-site	4	5	20	Crítico	Mitigar 0-30 días
R-02	ACT-06	Spear-phishing, robo de cuenta	Correo Gmail compartido sin MFA ni auditoría	5	4	20	Crítico	Mitigar 0-30 días
R-03	ACT-15, ACT-13	Movimiento lateral malware	Sin VLANs, misma subred para todo	4	4	16	Crítico	Mitigar 1-3 meses
R-04	ACT-05	Robo / uso no autorizado firma .p12	.p12 guardado en PC con admin local sin bloqueo	3	5	15	Alto	Mitigar 1-3 meses
R-05	ACT-09, ACT-02	Interrupción / daño discos por fallas eléctricas	Sin UPS automatizado ni redundancia	4	4	16	Crítico	Mitigar 0-30 días
R-06	ACT-04, ACT-07	Fuga datos personales LOPDP	Sin clasificación reserva y permisos amplios	3	5	15	Alto	Mitigar 1-3 meses
R-07	ACT-16	Acceso no autorizado Wi-Fi / sniffing	WPA2-PSK compartida en misma LAN	4	3	12	Alto	Mitigar 1-3 meses
R-08	ACT-10	Explotación archivos desactualizados	Excel / Office sin parches ni control versiones	3	4	12	Alto	Mitigar 1-3 meses
R-09	ACT-03, ACT-01	Modificación fraudulenta presupuestos / trámites	Falta RBAC y auditoría en archivos Excel	3	4	12	Alto	Mitigar 1-3 meses
R-10	ACT-11	Suplantación Facebook / defacement	Sin MFA en Facebook, sin verificación	3	4	12	Alto	Mitigar 0-30 días
R-11	ACT-12	Indisponibilidad Transparencia / LOTAIP	Enlaces rotos / atraso publicación matrices	5	2	10	Alto	Mitigar 0-30 días
R-12	ACT-09, ACT-15	Retraso detección incidentes	1 técnico ocasional sin SIEM ni procedimientos	4	3	12	Alto	Mitigar 3-6 meses
R-13	ACT-13, ACT-14	Infección malware por USB	USB de ciudadanos sin escaneo forzado	4	3	12	Alto	Mitigar 1-3 meses
R-14	ACT-17	Extravío laptop / móvil campo	Sin BitLocker ni borrado remoto	3	3	9	Moderado	Mitigar 3-6 meses
R-15	ACT-08	Deterioro / pérdida archivo físico	Almacenamiento sin control ambiental ni digitalización	2	4	8	Moderado	Mitigar 3-6 meses
*Lectura:* 🔴 4 Críticos (NR 16-20): R-01, R-02, R-03, R-05. 🟠 9 Altos (NR 10-15). 🟡 2 Moderados (NR 8-9).

4.3.3 Priorización Justificada del Tratamiento (3.4)
Criterios: (1) nivel NR, (2) impacto en operación esencial (atención y tesorería), (3) esfuerzo y costo para un solo técnico, adelantando controles de costo casi cero.

1. *Atención Inmediata (0-30 días — Quick Wins):* Erradicar correo compartido, activar MFA en Gmail (R-02), automatizar respaldos cifrados 3-2-1 desconectados (R-01), asegurar oficina + UPS con apagado limpio (R-05) y depurar Facebook y LOTAIP (R-10, R-11).
2. *Controles Preventivos Estructurales (1-3 meses):* Segmentar LAN y Wi-Fi en VLANs con firewall open-source (R-03, R-07), retirar admin local y proteger .p12 (R-04, R-13), aplicar RBAC en archivos (R-09) y clasificar/cifrar información sensible bajo LOPDP (R-06).
3. *Controles Detectivos y Monitoreo (3-6 meses):* Desplegar Wazuh SIEM open-source para alertas (R-12, R-08), probar restauración de respaldos trimestralmente y cifrar portátiles con BitLocker (R-14).

5. CONCLUSIONES PARCIALES
1. La caracterización del GAD Parroquial Victoria Loja demuestra las limitaciones estructurales de los gobiernos parroquiales pequeños: una plantilla de ∼8 a 12 servidores atendida por un único apoyo informático ocasional, sin sistema en línea, con trámites 100% presenciales, lo que convierte a las PCs de Secretaría y archivos de trámites en el núcleo crítico (13 de 18 activos Críticos bajo CID).
2. La articulación conjunta de ISO/IEC 27001:2022, ISO/IEC 27002:2022 y NIST CSF 2.0 con CIS Controls v8 (IG1) y marco legal ecuatoriano (EGSI, LOPDP, LOTAIP) permite traducir exigencias normativas complejas en controles viables de higiene cibernética esencial, evitando propuestas sobredimensionadas incompatibles con el presupuesto parroquial.
3. La evaluación identificó 4 riesgos críticos (NR 16-20) y 9 altos (NR 10-15), evidenciando que las mayores vulnerabilidades —correo Gmail compartido sin MFA, ausencia de respaldos 3-2-1 fuera de sitio y red LAN plana sin VLANs— pueden mitigarse drásticamente en corto plazo mediante gobernanza y herramientas open-source, sentando base para diseñar en siguientes entregas arquitectura web segura (OWASP), controles RBAC/anti-SQLi en bases de datos y simulación de red LAN/Wi-Fi segmentada.

6. BIBLIOGRAFÍA (Norma APA 7ma. Edición)
- Asamblea Nacional del Ecuador. (2021). Ley Orgánica de Protección de Datos Personales (LOPDP). Registro Oficial Suplemento N.° 459, 26 de mayo de 2021.
- Asamblea Nacional del Ecuador. (2023). Ley Orgánica de Transparencia y Acceso a la Información Pública (LOTAIP). Registro Oficial Suplemento N.° 245, 7 de febrero de 2023.
- Center for Internet Security. (2023). CIS Critical Security Controls Version 8: Implementation Groups (IG1 essential cyber hygiene guide). https://www.cisecurity.org/controls/v8
- European Union Agency for Cybersecurity [ENISA]. (2024). ENISA threat landscape 2024: Public administration sector analysis. https://www.enisa.europa.eu/topics/cyber-threats/threats-and-trends
- Gobierno Autónomo Descentralizado Parroquial Rural de La Victoria. (2026). Datos institucionales públicos: Dirección Bernardo Valdivieso y Pichincha, La Victoria, Macará, Loja. Correo: juntaparroquialvictoria@gmail.com, Teléfono: 07 3109326.
- International Organization for Standardization & International Electrotechnical Commission. (2022a). ISO/IEC 27001:2022 Information security management systems — Requirements. ISO.
- International Organization for Standardization & International Electrotechnical Commission. (2022b). ISO/IEC 27002:2022 Information security controls. ISO.
- International Organization for Standardization & International Electrotechnical Commission. (2022c). ISO/IEC 27005:2022 Guidance on managing information security risks. ISO.
- Ministerio de Telecomunicaciones y de la Sociedad de la Información [MINTEL]. (2022). Política Nacional de Ciberseguridad del Ecuador y lineamientos del EGSI. https://www.telecomunicaciones.gob.ec/
- National Institute of Standards and Technology [NIST]. (2024). The NIST Cybersecurity Framework (CSF) 2.0 (NIST CSWP 29). https://doi.org/10.6028/NIST.CSWP.29
- Stallings, W., & Brown, L. (2023). Computer security: Principles and practice (5th ed.). Pearson Education.

7. ANEXOS
Todos los anexos técnicos se encuentran versionados en la carpeta evidencias/:
1. Anexo 1 — Levantamiento Documental Público: 01_fuentes_primarias_web_y_lotaip_oct2026.md
2. Anexo 2 — Inventario General de Activos (18 activos) y Matriz CID: 02_inventario_y_clasificacion_activos_cid.md
3. Anexo 3 — Diagrama General del Entorno Tecnológico Inicial: 03_diagrama_general_entorno_inicial.md
4. Anexo 3B — Archivo Editable http://Draw.io: diagrama_entorno_inicial_gad_victoria.drawio
5. Anexo 4 — Tabla Relacional de Controles, Matriz de Riesgos 5×5 y Priorización: 04_tablas_controles_y_matriz_riesgos.md
6. Anexo 5 — Registro de Procedencia de Datos: 05_registro_procedencia_datos.md
