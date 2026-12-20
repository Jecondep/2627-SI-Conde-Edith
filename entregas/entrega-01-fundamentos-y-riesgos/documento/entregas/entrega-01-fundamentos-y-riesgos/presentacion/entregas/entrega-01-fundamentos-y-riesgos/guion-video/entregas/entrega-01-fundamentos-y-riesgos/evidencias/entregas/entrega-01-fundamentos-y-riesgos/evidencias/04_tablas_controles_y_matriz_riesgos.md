Evidencia 04 — Tabla Relacional de Controles, Matriz de Riesgos y Priorización
GAD Parroquial Victoria Loja (Secciones 2.4, 3.1, 3.2, 3.3 y 3.4 de la Guía)

> *Enfoque estándar de la industria:* Evaluación alineada con *ISO/IEC 27005:2022*, *NIST SP 800-30*, *ISO/IEC 27002:2022*, *CIS Critical Security Controls v8 (Grupo de Implementación 1 — IG1)* y el *EGSI-MINTEL*, adaptada a las restricciones presupuestarias y operativas reales de un GAD parroquial pequeño (1 apoyo TI ocasional y operación presencial).

> *Etiquetas de procedencia:* 🟢 público verificado · 🟣 dato *generado* (ficticio verosímil, no describe a la institución real) · 🟢🟣 mixto. Las *probabilidades (P) e impactos (I)* son juicio fundamentado del analista. Ver [`05_registro_procedencia_datos.md`](./05_registro_procedencia_datos.md).

---

1. Tabla Relacional Activo – Amenaza – Vulnerabilidad – Impacto – Control (Sección 2.4)
Activo (Ref.)	Amenaza Principal	Vulnerabilidad Identificada	Impacto Organizacional	Control de Seguridad Recomendado (ISO 27002 / CIS IG1)	Marco NIST CSF 2.0 (subcategoría)	Origen
**Base de Trámites y Usuarios en Excel (`ACT-01`)**	*Ransomware* y corrupción de datos	Red LAN plana sin aislamiento de PC principal y respaldos manuales en disco USB conectado localmente.	**Catastrófico:** Paralización total de la atención presencial y emisión de los ~250 trámites/mes.	**ISO 8.13 / CIS 11:** Respaldos automatizados **3-2-1** (copia diaria cifrada fuera de sitio/desconectada) + aislamiento de la PC principal en VLAN dedicada.	http://PR.DS-11, http://RC.RP-03	🟣
**Actas, Resoluciones y Oficios (`ACT-02`)**	Alteración o pérdida de actas y resoluciones	Sin replicación externa verificada ni auditoría centralizada de consultas/modificaciones en archivos.	**Catastrófico:** Inseguridad jurídica sobre decisiones de la Junta Parroquial; responsabilidad civil/administrativa.	**ISO 8.15, 8.13 / CIS 3, 8:** Activación de bitácoras de auditoría, control de integridad (*hashing*) y respaldo externo cifrado.	http://PR.DS-01, http://PR.PS-04	🟣
**Información Financiera / Presupuesto (`ACT-03`)**	Modificación no autorizada de presupuesto o pagos	Control de roles laxo (cuentas operativas con privilegios amplios) y carpetas compartidas sin restricción estricta.	**Mayor:** Pérdida de control presupuestario, fraude y glosas de Contraloría General del Estado.	**ISO 5.15, 8.2 / CIS 6:** Control de Acceso Basado en Roles (**RBAC**), principio de mínimo privilegio y registro de cambios por usuario.	http://PR.AA-05, http://PR.PS-04	🟣
**Datos Personales y Expedientes Sociales (`ACT-04`, `ACT-07`)**	Fuga o exposición de datos personales sensibles	Ausencia de clasificación de información reservada y almacenamiento sin cifrado.	**Mayor:** Sanciones legales bajo la **LOPDP (2021)** y afectación grave a derechos de grupos vulnerables y ciudadanos.	**ISO 5.12, 8.24 / CIS 3:** Política formal de clasificación de datos (Público, Interno, Confidencial), cifrado de archivos sensibles y permisos estrictos.	http://GV.PO-01, http://PR.DS-01	🟣
**Tokens y Certificados de Firma Electrónica (`ACT-05`)**	Robo o uso indebido de credenciales de firma `.p12`	Custodia compartida o almacenamiento de archivos `.p12` y contraseñas en PCs administrativas sin MFA.	**Catastrófico:** Autorización fraudulenta de transferencias BCE, contratos SERCOP o comprobantes SRI con validez legal (no repudio).	**ISO 5.17, 8.5 / CIS 5, 6:** Custodia personal intransferible por token criptográfico/clave robusta, prohibición de guardar claves en texto plano y bloqueo automático de sesión.	http://PR.AA-01, http://PR.AA-03	🟣
**Cuentas de Correo e Identidad (`ACT-06`)**	*Spear-phishing*, suplantación (BEC) y secuestro de cuenta	Uso de cuenta Gmail gratuita compartida (`juntaparroquialvictoria@gmail.com`) y correos personales sin MFA.	**Mayor:** Fraude institucional, pérdida de trazabilidad individual ante auditorías y robo de documentación oficial.	**ISO 5.16, 8.5 / CIS 5, 6:** Migrar a buzones nominales con dominio propio, activación obligatoria de **MFA**, registros SPF/DKIM/DMARC y baja de cuentas compartidas.	http://PR.AA-03, http://PR.AA-05	🟢🟣
**PC Principal de Secretaría (`ACT-09`, `ACT-10`)**	Daño físico, apagado abrupto o intrusión	Oficina básica sin climatización/energía redundante (cortes eléctricos) ni control físico de acceso; archivos sin parcheo centralizado.	**Mayor:** Caída simultánea de atención, gestión documental y trámites internos; degradación prematura de discos.	**ISO 7.1, 7.11, 8.8 / CIS 7:** Cerradura/registro de ingreso a oficina, UPS dimensionado con apagado controlado, reguladores de voltaje y plan de parcheo programado.	http://PR.IR-02, http://PR.PS-02	🟣
**Facebook y Portal LOTAIP (`ACT-11`, `ACT-12`)**	Suplantación, *defacement* e indisponibilidad	Facebook sin MFA verificado, sin verificación de página, y matrices LOTAIP sin verificación mensual de enlaces.	**Moderado-Mayor:** Daño reputacional, incumplimiento de transparencia activa y bloqueo de información ciudadana.	**ISO 8.8, 8.26 / CIS 4, 7:** MFA en cuentas administradoras, verificación de página, corrección de enlaces y verificación mensual LOTAIP.	http://PR.PS-01, http://ID.RA-01	🟢🟣
**Estaciones de Trabajo y PC (`ACT-13`, `ACT-14`)**	Infección por malware vía USB o adjuntos maliciosos	Usuarios operando con permisos de administrador local, parches heterogéneos y antivirus sin gestión centralizada.	**Mayor:** Robo de sesiones activas del SRI/SERCOP y salto lateral hacia PC principal.	**ISO 8.1, 8.7 / CIS 4, 10:** Eliminación de permisos de administrador local en usuarios estándar, bloqueo/escaneo de USB, parches automáticos y antivirus centralizado/EDR ligero.	http://PR.PS-05, http://DE.CM-09	🟣
**Red LAN y Wi-Fi de Oficina (`ACT-15`, `ACT-16`)**	Interceptación de tráfico (*sniffing*), ARP spoofing y acceso no autorizado	Red LAN plana (`192.168.1.0/24`) sin VLANs y Wi-Fi con contraseña `WPA2-PSK` compartida con visitantes/móviles.	**Mayor:** Captura de tráfico interno no cifrado, exposición directa de puertos de PCs/impresora y propagación rápida de gusanos/ransomware.	**ISO 8.20, 8.22 / CIS 12, 13:** Segmentación en **VLANs** con listas de control de acceso (ACLs), firewall interno/perimetral (pfSense/OPNsense) y SSID de invitados totalmente aislado.	http://PR.IR-01, http://PR.AA-05	🟣
1.1 Justificación de los controles prioritarios (ISO/IEC 27001/27002 · NIST CSF 2.0 · CIS IG1)

Cada control propuesto para los *riesgos críticos* se justifica por su relación con el estándar, la brecha que cierra y su costo para un GAD con un solo apoyo TI:
Riesgo	Cláusula / control ISO/IEC 27001 y 27002:2022	Función y subcategoría NIST CSF 2.0	Control CIS v8 (IG1)	¿Por qué este control y no otro?
**R-01** Ransomware	27001 cl. 6.1.3 (tratamiento) y 8.1 · 27002 **8.13** Respaldo de la información, **8.22** Segregación de redes	**Recover** http://RC.RP-03 · **Protect** http://PR.DS-11	CIS 11 Recuperación de datos	La copia 3-2-1 fuera de sitio es lo único que garantiza reanudar la atención aunque la PC se cifre; cuesta poco (scripts + medio externo) y no depende de licencias.
**R-02** Phishing y cuentas compartidas	27002 **5.16** Gestión de identidad, **5.17** Información de autenticación, **8.5** Autenticación segura	**Protect** http://PR.AA-01, http://PR.AA-03	CIS 5 Gestión de cuentas, CIS 6 Control de acceso	Un buzón nominal con MFA devuelve trazabilidad individual (exigida por auditorías) y bloquea el vector de ingreso más probable; es gobernanza, no compra.
**R-03** Red plana	27002 **8.20** Seguridad de redes, **8.22** Segregación de redes	**Protect** http://PR.IR-01	CIS 12 Gestión de infraestructura de red, CIS 13 Monitoreo y defensa de red	La segmentación por VLAN limita el movimiento lateral que amplifica R-01; se logra con un switch administrable y un firewall libre.
**R-05** Fallas eléctricas	27002 **7.5** Amenazas físicas y ambientales, **7.8** Ubicación de equipos, **7.11** Servicios de apoyo	**Protect** http://PR.IR-02	CIS 3 Protección de datos (disponibilidad)	Un UPS con apagado limpio evita corrupción de los archivos Excel y actas; el riesgo es probable por la frecuencia de cortes.
> *Cómo leer la alineación:* ISO/IEC 27001 define _qué debe existir_ (apreciación y tratamiento de riesgos, cl. 6.1.2–6.1.3; declaración de aplicabilidad); ISO/IEC 27002 propone _el control concreto_; NIST CSF 2.0 ubica el control en una *función* (Gobernar, Identificar, Proteger, Detectar, Responder, Recuperar); y CIS IG1 prioriza _qué hacer primero_ con recursos limitados.

---

2. Amenazas y Perfiles de Atacantes en el Contexto Parroquial (Secciones 3.1 y 3.2)

2.1 Síntesis de Amenazas Internas y Externas (Sección 3.1)
1. *Malware / Ransomware:* Cifrado masivo de PC principal y carpetas compartidas a través de la red plana.
2. *Phishing / Spear-phishing:* Correos falsos del SRI, SERCOP, Contraloría o Ministerio de Finanzas dirigidos al buzón público `juntaparroquialvictoria@gmail.com`.
3. *Accesos no autorizados:* Ingreso a carpetas compartidas desde equipos no autorizados conectados a tomas RJ45 o al Wi-Fi de oficina.
4. *Pérdida de información:* Daño de disco en PC principal o unidades USB de respaldo sin copia externa, o borrado accidental de expedientes.
5. *Robo de credenciales:* Extracción de contraseñas almacenadas en navegadores de Secretaría o reutilizadas en cuentas gratuitas sin MFA.
6. *Ingeniería social:* Llamadas o mensajes suplantando a autoridades parroquiales o soporte técnico para obtener claves o pagos urgentes.
7. *Errores humanos:* Publicación accidental de datos sensibles (LOPDP) en matrices de transparencia, enlaces rotos o desconexión accidental de equipos.
8. *Fallas de configuración:* Archivos compartidos expuestos, puertos SMB abiertos a toda la LAN y cuentas por defecto.
9. *Ataques a servicios web:* Fuerza bruta, inyección o explotación de cuentas de Facebook o correo sin MFA.
10. *Ataques a archivos / bases de datos:* Consultas no autorizadas, abuso de privilegios excesivos o alteración de Excel sin control de versiones.
11. *Interceptación en redes inalámbricas:* Escucha de tráfico (_MITM / ARP spoofing_) por terceros conectados al Wi-Fi de oficina con clave compartida.

2.2 Caracterización de Perfiles de Posibles Atacantes (Sección 3.2)
Perfil (Guía 3.2)	Caracterización Específica en el GAD Parroquial Victoria Loja	Motivación Principal	Capacidad Técnica
**1. Usuario interno negligente**	Servidor parroquial o apoyo que abre adjuntos de phishing, comparte el buzón `juntaparroquialvictoria@gmail.com`, anota contraseñas o conecta memorias USB personales infectadas.	Sin intención maliciosa (desconocimiento o prisa operativa).	Baja
**2. Usuario interno malintencionado**	Funcionario descontento o exservidor cuya cuenta/clave compartida no fue revocada al terminar su contrato/periodo.	Sabotaje, filtración de documentos o beneficio personal ilícito.	Baja – Media
**3. Atacante externo**	Individuo que intenta vulnerar remotamente la página de Facebook, el correo Gmail o cuentas expuestas públicamente.	Reconocimiento, vandalismo digital o acceso inicial.	Media – Alta
**4. Ciberdelincuente**	Grupos organizados dedicados a campañas de *ransomware* contra gobiernos locales o fraude financiero (suplantación BEC / desvío de pagos).	Extorsión económica directa o robo de fondos públicos.	Alta
**5. Bot automatizado**	Scripts globales que escanean 24/7 dominios y correos públicos buscando credenciales filtradas, paneles expuestos o cuentas sin MFA.	Explotación masiva oportunista para *botnets*, spam o criptominería.	Automatizada
**6. Competidor desleal / Actor con interés ilícito**	Proveedor participante en compras públicas o tercero interesado en alterar presupuestos, actas, certificados o pliegos SERCOP.	Ventaja económica indebida en contrataciones o evasión.	Baja – Media (a menudo vía colusión o ingeniería social)
**7. Actor oportunista**	Visitante o usuario externo en la oficina del GAD que obtiene la clave compartida del Wi-Fi o accede físicamente a un equipo desbloqueado.	Curiosidad, uso abusivo de red o acceso fortuito a carpetas compartidas.	Baja – Media
---

3. Matriz Básica de Riesgos `5 × 5` (Sección 3.3)

3.1 Criterios de Evaluación (`Nivel de Riesgo = Probabilidad × Impacto`)
- *Probabilidad (`P`):* `1` Improbable · `2` Poco probable · `3` Posible · `4` Probable · `5` Casi seguro.
- *Impacto (`I`):* `1` Insignificante · `2` Menor · `3` Moderado · `4` Mayor · `5` Catastrófico.
- *Clasificación del Nivel de Riesgo (`NR = P × I`):*
    - 🔴 *Crítico (`16 – 25`):* Inaceptable; requiere *atención inmediata*.
    - 🟠 *Alto (`10 – 15`):* Prioritario; requiere controles *preventivos y correctivos a corto plazo*.
    - 🟡 *Moderado (`5 – 9`):* Gestionable mediante controles *preventivos estándar y monitoreo*.
    - 🟢 *Bajo (`1 – 4`):* Aceptable bajo monitoreo periódico.

3.2 Matriz de Riesgos Identificados (15 Escenarios Evaluados)
ID	Activo Afectado	Amenaza	Vulnerabilidad	P	I	NR (`P×I`)	Nivel	Medida de Tratamiento Recomendada (Mitigar / Prevenir)	Estrategia (ISO 27005)	Plazo	Origen vuln.
**R-01**	`ACT-01`, `ACT-09` (Base Excel / PC Secretaría)	Infección por *Ransomware*	Red LAN plana sin VLANs + respaldos manuales en disco USB local sin copia *off-site* inmutable.	4	5	**20**	🔴 **Crítico**	Implementar respaldo automatizado **3-2-1** (1 copia aislada/nube cifrada), segmentar VLAN de Secretaría y restringir SMB.	Mitigar	0–30 días	🟣
**R-02**	`ACT-06` (Cuentas de Correo e Identidad)	*Spear-phishing*, robo de cuenta y suplantación institucional	Uso oficial de cuenta Gmail gratuita compartida (`juntaparroquialvictoria@gmail.com`) y correos personales sin MFA ni auditoría.	5	4	**20**	🔴 **Crítico**	Migrar a buzones nominales con dominio propio, habilitar **MFA obligatorio**, configurar SPF/DKIM/DMARC y eliminar correos compartidos en trámites oficiales.	Mitigar	0–30 días	🟢🟣
**R-03**	`ACT-15` (Red LAN Plana) y `ACT-13` (PCs Secretaría)	Movimiento lateral de malware y captura de tráfico interno	Ausencia total de segmentación VLAN: PCs, impresora y Wi-Fi comparten la subred `192.168.1.0/24`.	4	4	**16**	🔴 **Crítico**	Segmentar la red mediante **VLANs y ACLs** en switch/firewall separando Secretaría, Presidencia, Administración e Invitados.	Mitigar	1–3 meses	🟣
**R-04**	`ACT-05` (Tokens/Firmas Electrónicas `.p12`) y `ACT-13`	Robo o uso no autorizado de firma electrónica y accesos SRI/SERCOP/BCE	Archivos `.p12` o contraseñas guardadas en PCs con permisos de administrador local y sin bloqueo automático.	3	5	**15**	🟠 **Alto**	Uso exclusivo de tokens/claves con custodia individual, eliminar administrador local en PCs de atención y política de bloqueo de pantalla (5 min).	Mitigar	1–3 meses	🟣
**R-05**	`ACT-09`, `ACT-02` (PC Secretaría y Actas)	Interrupción prolongada o daño de archivos por fallas eléctricas	Oficina básica sin redundancia eléctrica dimensionada ni apagado automático ante cortes frecuentes en la provincia de Loja.	4	4	**16**	🔴 **Crítico**	Instalar UPS dimensionado con monitoreo de apagado limpio, protección contra sobretensiones, control de humedad/temperatura y acceso físico restringido.	Mitigar	0–30 días	🟣
**R-06**	`ACT-04`, `ACT-07` (Datos Personales y Expedientes Sociales)	Exposición o fuga de datos personales sensibles (grupos vulnerables)	Inexistencia de clasificación de información reservada/confidencial y permisos amplios en carpetas compartidas.	3	5	**15**	🟠 **Alto**	Aprobar matriz de clasificación de datos alineada a **LOPDP**, cifrar carpetas/columnas sensibles y restringir acceso estrictamente por rol.	Mitigar	1–3 meses	🟣
**R-07**	`ACT-16` (Red Wi-Fi Oficina)	Acceso no autorizado e interceptación (*sniffing* / MITM)	Puntos de acceso con clave `WPA2-PSK` compartida conectada directamente a la LAN administrativa sin portal/VLAN de invitados.	4	3	**12**	🟠 **Alto**	Crear SSID separado para visitantes en VLAN aislada (solo salida a Internet con límite de ancho de banda) y rotación periódica de clave WPA2/WPA3 corporativa.	Mitigar	1–3 meses	🟣
**R-08**	`ACT-10` (Gestión Documental en Carpetas / Excel)	Pérdida / alteración de oficios y actas por falta de control de versiones	Carpetas compartidas sin control de versiones, sin auditoría de cambios ni respaldo versionado.	3	4	**12**	🟠 **Alto**	Control de versiones en carpetas, permisos RBAC, respaldo versionado y registro de cambios.	Mitigar	1–3 meses	🟣
**R-09**	`ACT-03`, `ACT-01` (Presupuesto y Trámites Excel)	Modificación fraudulenta o errónea de presupuestos, deudas o certificados	Falta de segregación estricta de privilegios en Excel y ausencia de monitoreo/alerta sobre cambios directos en archivos críticos.	3	4	**12**	🟠 **Alto**	Implementar roles **RBAC** con mínimo privilegio (separar Presidencia, Secretaría y consulta) y habilitar log de auditoría de cambios.	Mitigar	1–3 meses	🟣
**R-10**	`ACT-11` (Facebook Institucional)	Suplantación / secuestro de página de Facebook	Página sin MFA verificado en cuentas administradoras, sin verificación de página y administradores con cuentas personales.	3	4	**12**	🟠 **Alto**	Activar MFA en cuentas administradoras, verificar página, retirar administradores personales y revisar roles.	Mitigar	0–30 días	🟣
**R-11**	`ACT-12` (Portal LOTAIP / Transparencia)	Incumplimiento LOTAIP por atraso o enlaces rotos	Sin calendario de publicación, sin verificación pre-publicación, dependencia de 1 persona.	5	2	**10**	🟠 **Alto**	Corregir enlaces caídos, establecer lista de verificación pre-publicación mensual LOTAIP y calendario de publicación.	Mitigar	0–30 días	🟢
**R-12**	`ACT-09`, `ACT-15` (Infraestructura TI General — Apoyo TI)	Retraso crítico en detección y recuperación ante incidentes	Dependencia de 1 apoyo TI ocasional sin procedimientos documentados, sin SIEM/logs centralizados ni respaldo de funciones.	4	3	**12**	🟠 **Alto**	Documentar manuales operativos críticos (credenciales en bóveda segura institucional), desplegar monitoreo ligero open-source (**Wazuh**) y definir protocolo básico de incidentes.	Mitigar	3–6 meses	🟢🟣
**R-13**	`ACT-13`, `ACT-14` (Estaciones PC e Impresora)	Infección por malware en memorias USB de usuarios o ciudadanos	Intercambio frecuente de archivos por USB para trámites presenciales sin política de bloqueo ni escaneo forzado.	4	3	**12**	🟠 **Alto**	Deshabilitar ejecución automática, restringir puertos USB en PC de Secretaría y forzar análisis antimalware al conectar medios extraíbles.	Mitigar	1–3 meses	🟣
**R-14**	`ACT-17` (Laptops y Móviles en Campo)	Extravío/robo de dispositivo con sesiones de correo o documentos abiertos	Autoridades y técnicos en comisiones sin cifrado de disco (BitLocker) ni borrado remoto.	3	3	**9**	🟡 **Moderado**	Activar cifrado de disco completo en portátiles institucionales, PIN/biometría obligatoria y acceso vía webmail con cierre de sesión remoto.	Mitigar	3–6 meses	🟣
**R-15**	`ACT-08` (Expedientes físicos / archivadores)	Deterioro o pérdida de archivos históricos por humedad / polvo	Almacenamiento local en oficina sin control ambiental ni índice digitalizado redundante.	2	4	**8**	🟡 **Moderado**	Digitalización progresiva firmada electrónicamente e inclusión en el repositorio de respaldo 3-2-1 fuera de sitio.	Mitigar y aceptar riesgo residual	3–6 meses	🟣
3.3 Mapa de Calor de Riesgos (`Probabilidad × Impacto`)
Probabilidad \ Impacto	1 · Insignificante	2 · Menor	3 · Moderado	4 · Mayor	5 · Catastrófico
**5 · Casi seguro**	🟢 (5)	🟠 **R-11** (10)	🟠 (15)	🔴 **R-02** (20)	🔴 (25)
**4 · Probable**	🟢 (4)	🟡 (8)	🟠 **R-07, R-12, R-13** (12)	🔴 **R-03, R-05** (16)	🔴 **R-01** (20)
**3 · Posible**	🟢 (3)	🟡 (6)	🟡 **R-14** (9)	🟠 **R-08, R-09, R-10** (12)	🟠 **R-04, R-06** (15)
**2 · Poco probable**	🟢 (2)	🟢 (4)	🟡 (6)	🟡 **R-15** (8)	🟠 (10)
**1 · Improbable**	🟢 (1)	🟢 (2)	🟢 (3)	🟢 (4)	🟡 (5)
---

4. Priorización Justificada de Riesgos para un GAD con Presupuesto Limitado (Sección 3.4)

Criterios de priorización aplicados

Los riesgos se ordenaron con tres criterios, en este orden de decisión:
1. *Nivel de riesgo (`NR = P × I`)*: primero los *Críticos (16–25)*, luego los Altos.
2. *Impacto sobre la operación esencial*: a igual `NR`, pasa primero el que detiene la atención presencial o compromete la firma electrónica (`R-01` y `R-05` antes que `R-11`).
3. *Esfuerzo y costo para 1 apoyo TI*: se adelantan los controles de *costo casi cero* (correo con MFA, respaldos, cerradura, LOTAIP) aunque su `NR` sea menor, porque reducen exposición de inmediato (_quick wins_). Los controles de infraestructura (VLAN, firewall) van a 1–3 meses y los de monitoreo a 3–6 meses.

*Lectura del resultado:* los dos riesgos más severos (`R-01` y `R-02`, `NR = 20`) se tratan en los primeros 30 días porque, juntos, explican la mayor parte del daño probable: pérdida total de la operación y suplantación sin trazabilidad.

Dado que el GAD Parroquial Victoria Loja cuenta con *un solo apoyo TI ocasional* y presupuesto tecnológico restringido, el tratamiento se estructura en *tres horizontes realistas* basados en *CIS Controls IG1* (máxima reducción de riesgo con mínima inversión financiera):

Fase Inmediata (0 – 30 días): Atención Urgente sobre Riesgos Críticos (`R-01`, `R-02`, `R-03`, `R-05`) y Fallas Visibles (`R-11`)
- *Justificación:* Un ataque de _ransomware_ (`R-01`), el secuestro de la cuenta Gmail compartida (`R-02`) o una falla eléctrica severa (`R-05`) detendrían por completo la atención presencial parroquial y dejarían al GAD sin capacidad de respuesta. Son medidas de *costo cercano a cero o muy bajo*:
    1. *Gobernanza de correo e identidad (`R-02` — Control Preventivo/Correctivo):* Crear cuentas nominales con dominio propio, activar *MFA*, configurar registros DNS `SPF/DKIM/DMARC` y prohibir cuentas compartidas para trámites oficiales.
    2. *Respaldo 3-2-1 contra Ransomware (`R-01` — Control Preventivo/Recuperación):* Automatizar copias diarias (Excel + archivos cifrados con 7-Zip/GPG o `restic`) hacia un medio desconectado (_air-gapped_) y almacenamiento externo económico.
    3. *Protección eléctrica y física básica (`R-05` — Control Preventivo):* Restringir con llave y bitácora la oficina / archivadores y configurar apagado limpio por UPS en la PC principal.
    4. *Higiene web inmediata (`R-11`, `R-10` — Control Correctivo):* Activar MFA en Facebook, verificar página, corregir enlaces LOTAIP y establecer calendario mensual de publicación.

Corto Plazo (1 – 3 meses): Controles Preventivos Estructurales (`R-03`, `R-04`, `R-06`, `R-07`, `R-08`, `R-09`, `R-13`)
- *Justificación:* Una vez asegurados los respaldos y el correo, se debe eliminar la propagación lateral en red y proteger los datos regulados por la *LOPDP* y el *SRI/SERCOP*:
    1. *Segmentación LAN y Wi-Fi (`R-03`, `R-07` — Control Preventivo):* Configurar *VLANs* (Secretaría, Presidencia, Administración e Invitados Wi-Fi) apoyándose en un firewall open-source (*pfSense / OPNsense*) sobre hardware reutilizado o económico y un switch administrable.
    2. *Mínimo privilegio en estaciones y archivos (`R-04`, `R-09`, `R-13` — Control Preventivo):* Retirar permisos de administrador local en PCs de atención, custodiar individualmente los tokens `.p12` y aplicar roles *RBAC* en carpetas y archivos Excel críticos.
    3. *Clasificación y protección LOPDP (`R-06` — Control Preventivo):* Formalizar el índice de activos confidenciales/reservados y cifrar los expedientes sociales y de Talento Humano.

Mediano Plazo (3 – 6 meses): Controles Detectivos, Monitoreo Continuo y Resiliencia (`R-08`, `R-12`, `R-14`, `R-15`)
- *Justificación:* Con un solo apoyo TI ocasional, la única forma sostenible de vigilar la infraestructura sin contratar un SOC comercial costoso es mediante automatización _open-source_ y procedimientos claros:
    1. *Monitoreo centralizado y auditoría (`R-12`, `R-08` — Control de Monitoreo/Detectivo):* Desplegar *Wazuh SIEM (open-source)* para centralizar alertas de inicio de sesión, integridad de archivos en PC principal y eventos de carpetas compartidas.
    2. *Continuidad y respuesta básica (`R-12`, `R-14`, `R-15` — Control Correctivo):* Documentar una guía rápida de Respuesta a Incidentes (1–2 páginas accionables), realizar una prueba trimestral de restauración de backups y cifrar discos de equipos portátiles con BitLocker.
