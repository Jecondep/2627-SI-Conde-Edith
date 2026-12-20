Evidencia 02 — Inventario y Clasificación de Activos de Información (CID)
GAD Parroquial Victoria Loja (Secciones 1.3 y 1.4 de la Guía)

> *Base documental:* Estructura real verificada en datos institucionales públicos y LOTAIP 2026, complementada con el modelo estándar de infraestructura interna para un GAD parroquial pequeño (madurez inicial _NIST Tier 1_).

> *Convención de etiquetado de datos (obligatoria en todo el entregable):*
> 🟢 *Público verificado* — dato observado en fuente abierta (LOTAIP 2026, datos institucionales públicos).
> 🟣 *Generado* — dato *ficticio pero verosímil*, creado para completar lo que no es público (infraestructura interna, configuración, respaldos, controles). *No describe a la institución real.*
> 🟢🟣 *Mixto* — la existencia o el volumen del activo es público; su configuración interna es generada.
> Las valoraciones CID, probabilidades e impactos son *juicio del analista*, no datos de la institución. Detalle completo en [`05_registro_procedencia_datos.md`](./05_registro_procedencia_datos.md).

---

1. Metodología de Valoración y Clasificación CID

Siguiendo las directrices de *ISO/IEC 27001:2022*, *ISO/IEC 27002:2022* y el *Esquema Gubernamental de Seguridad de la Información (EGSI — MINTEL)* aplicable al sector público ecuatoriano, cada activo se evalúa en tres dimensiones con escala de `1` a `3`:
Nivel	Puntaje	Confidencialidad (C)	Integridad (I)	Disponibilidad (D)
**Alto**	**3**	Datos personales protegidos (LOPDP), credenciales, firmas electrónicas, expedientes de grupos vulnerables o financieros reservados.	Alteración causa perjuicio económico/legal grave (presupuestos, actas, trámites, registros parroquiales).	Interrupción detiene la atención presencial, trámites urgentes o plazos legales obligatorios.
**Medio**	**2**	Información administrativa interna de uso restringido a Presidencia o Secretaría-Tesorería.	Inexactitud afecta procesos internos pero es detectable y corregible administrativamente.	Caída temporal genera retrasos moderados (tolerable por horas mediante contingencia manual).
**Bajo**	**1**	Información pública o de transparencia activa (LOTAIP, actas públicas, noticias).	Errores menores de formato sin impacto jurídico ni financiero directo.	Interrupción > 24 h no detiene la atención presencial ni operaciones críticas de la parroquia.
Escala de Criticidad Global (`Suma = C + I + D`)
- 🔴 *Crítico (`8 – 9` puntos):* Activo esencial; requiere protección prioritaria e inmediata.
- 🟠 *Alto (`6 – 7` puntos):* Activo muy relevante para la operación parroquial y cumplimiento normativo.
- 🟡 *Medio (`4 – 5` puntos):* Activo de soporte operativo estándar.
- 🟢 *Bajo (`3` puntos):* Activo público o auxiliar de bajo impacto.

---

2. Inventario General y Clasificación CID de Activos (Secciones 1.3 y 1.4)

El inventario cubre las *9 categorías obligatorias* establecidas en la sección `1.3` de la Guía de Prácticas #01, totalizando *18 activos principales*:
ID	Categoría (Guía 1.3)	Activo de Información	Propietario / Custodio	C	I	D	Total	Criticidad	Justificación en el Escenario del GAD Victoria Loja	Origen del dato
**ACT-01**	**Bases de datos**	**Base de datos de trámites y usuarios en Excel** (solicitudes, certificados, constancias)	Secretaría-Tesorería / Apoyo TI	3	3	3	**9**	🔴 **Crítico**	Al no existir sistema en línea, el 100% de la atención presencial (~250 trámites/mes) depende de esta base local.	🟣
**ACT-02**	**Bases de datos**	**Actas, resoluciones y oficios de Junta Parroquial** (actas, resoluciones, oficios)	Secretaría-Tesorería / Presidencia	2	3	3	**8**	🔴 **Crítico**	Garantiza la validez legal de las decisiones de la Junta Parroquial; alteración o pérdida tiene consecuencias legales.	🟣
**ACT-03**	**Bases de datos**	**Información financiera / presupuesto y pagos** (presupuesto parroquial, pagos, compras)	Secretaría-Tesorería / Presidencia	3	3	2	**8**	🔴 **Crítico**	Base de control del presupuesto parroquial y pagos. Alteración afecta rendición de cuentas.	🟣
**ACT-04**	**Bases de datos**	**Datos personales de ciudadanos** (cédulas, solicitudes, datos de contacto)	Secretaría-Tesorería	3	2	2	**7**	🔴 **Crítico**	Contiene datos personales protegidos por LOPDP. Fuga afecta a ciudadanos de La Victoria.	🟣
**ACT-05**	**Sistemas de autenticación**	**Certificados y Tokens de Firma Electrónica (`.p12` / USB)** de Presidencia, Secretaría y Tesorería	Presidente / Secretaria-Tesorera	3	3	2	**8**	🔴 **Crítico**	Garantizan el no repudio legal en pagos BCE, facturación SRI y contrataciones SERCOP.	🟣
**ACT-06**	**Sistemas de autenticación**	**Cuentas de Usuario y Buzones de Correo** (`juntaparroquialvictoria@gmail.com` + cuentas personales)	Presidencia / Secretaría / Funcionarios	2	3	3	**8**	🔴 **Crítico**	Vector crítico actual: uso compartido de Gmail sin MFA impide trazabilidad individual y facilita suplantación.	🟢🟣
**ACT-07**	**Información sensible**	**Expedientes Sociales y de Grupos Vulnerables** (adultos mayores, proyectos sociales)	Presidencia / Desarrollo Social	3	2	2	**7**	🔴 **Crítico**	Datos sensibles de grupos vulnerables (máxima protección bajo LOPDP).	🟣
**ACT-08**	**Información sensible**	**Expedientes físicos / archivadores** (actas físicas, oficios, contratos)	Secretaría-Tesorería	2	2	2	**6**	🟠 **Alto**	Evidencia física auditada; vulnerable por almacenamiento sin control ambiental ni digitalización.	🟣
**ACT-09**	**Servidores**	**Servidor local / PC principal de Secretaría** (aloja Excel, Word, archivos compartidos)	Secretaría-Tesorería (Apoyo TI)	2	3	3	**8**	🔴 **Crítico**	Punto único de fallo en oficina básica expuesto a cortes eléctricos y sin alta disponibilidad.	🟣
**ACT-10**	**Servidores**	**Sistema de gestión documental en carpetas / Excel** (carpetas compartidas, control de trámites)	Secretaría-Tesorería	2	3	2	**7**	🔴 **Crítico**	Centraliza oficios, actas y trámites internos del GAD parroquial.	🟣
**ACT-11**	**Aplicaciones web**	**Facebook institucional y difusión** (página de Facebook)	Presidencia / Comunicación	1	2	2	**5**	🟠 **Alto**	Imagen pública oficial y canal de convocatorias; suplantación afecta confianza ciudadana.	🟣
**ACT-12**	**Aplicaciones web**	**Portal de Transparencia / LOTAIP** (Portal DPE)	Secretaría-Tesorería	1	2	2	**5**	🟠 **Alto**	Canal de cumplimiento LOTAIP; atraso o enlaces rotos afecta transparencia.	🟢
**ACT-13**	**Equipos informáticos**	**Estaciones de Trabajo de Atención y Presidencia** (PCs de Secretaría y Presidencia)	Funcionarios asignados / Apoyo TI	2	2	3	**7**	🔴 **Crítico**	Equipos desde donde se atienden trámites, se emiten certificados y se accede a SRI/SERCOP/BCE.	🟣
**ACT-14**	**Equipos informáticos**	**Impresora / multifunción / escáner**	Secretaría-Tesorería	1	2	3	**6**	🟠 **Alto**	Equipo que procesa formularios físicos para los ~250 trámites mensuales.	🟣
**ACT-15**	**Redes LAN e inalámbricas**	**Infraestructura de Red LAN Cableada y Equipos de Borde** (router ISP, switch no segmentado, cableado)	Apoyo TI	2	2	3	**7**	🔴 **Crítico**	Columna vertebral de los servicios internos; al operar como red plana sin VLANs, un equipo infectado compromete PCs de Secretaría.	🟣
**ACT-16**	**Redes LAN e inalámbricas**	**Red Inalámbrica de Oficina (Puntos de Acceso Wi-Fi)** en edificio del GAD	Apoyo TI	2	2	3	**7**	🔴 **Crítico**	Red con cifrado WPA2-PSK y clave compartida sin separación entre funcionarios, visitantes e infraestructura LAN.	🟣
**ACT-17**	**Dispositivos móviles**	**Laptops y Teléfonos Móviles usados en Gestión Parroquial** (Presidencia, técnicos de campo)	Presidente y Técnicos de Campo	2	2	2	**6**	🟠 **Alto**	Usados fuera del perímetro (comisiones, inspecciones) con acceso a correos y WhatsApp.	🟣
**ACT-18**	**Servicios en la nube**	**Servicios Cloud y Plataformas Estatales Externas** (Gmail, Facebook, Portal DPE LOTAIP, SRI, SERCOP)	Proveedores externos / Secretaría / Presidencia	2	3	3	**8**	🔴 **Crítico**	Dependencia externa crítica para facturación SRI, compras públicas, cumplimiento LOTAIP y correo oficial.	🟢
---

3. Resumen Ejecutivo de la Clasificación
Nivel de Criticidad	Rango CID	Cantidad de Activos	Porcentaje	Observación Estratégica
🔴 **Crítico**	`8 – 9`	**13**	**72.2 %**	Concentrados en bases de datos locales, PC principal de Secretaría, firmas electrónicas, identidad/correo, red LAN y atención presencial.
🟠 **Alto**	`6 – 7`	**5**	**27.8 %**	Facebook institucional, Portal LOTAIP, impresora, archivadores físicos y dispositivos móviles de campo.
🟡 **Medio / 🟢 Bajo**	`3 – 5`	**0**	**0.0 %**	Los activos secundarios o puramente impresos quedan subsumidos dentro de las estaciones y repositorios públicos.
**TOTAL**	—	**18**	**100 %**	Cobertura completa de las **9 categorías** exigidas en la Sección 1.3 de la guía.
