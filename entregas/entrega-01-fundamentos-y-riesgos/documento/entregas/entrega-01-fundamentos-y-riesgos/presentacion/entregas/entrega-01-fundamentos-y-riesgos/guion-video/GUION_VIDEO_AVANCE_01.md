Guion de Exposición y Video — Entregable No. 1
Caso de Estudio: GAD Parroquial Victoria Loja (Secciones 1, 2 y 3)

> *Duración del video grabado:* *06:00 min* (rúbrica: 5 a 7 minutos).
> *Material visual de apoyo:* [DIAPOSITIVAS_AVANCE_01.md](../presentacion/DIAPOSITIVAS_AVANCE_01.md)

---

Recomendaciones Rápidas Antes de Grabar

1. *Cómo proyectar las diapositivas:* Pueden previsualizar `DIAPOSITIVAS_AVANCE_01.md` usando la extensión gratuita *Marp for VS Code* (o exportarlo con un clic a *PDF / HTML / PowerPoint `.pptx`*).
2. *Ritmo:* Hablar con tono técnico y ejecutivo (∼30-40 segundos por diapositiva), enfatizando que los datos organizacionales provienen de *evidencia pública real* y que el análisis respeta *estrictos principios éticos*.
3. *Reparto:* Cada integrante habla 2 o 3 láminas, en orden.

Qué debe explicar el video (rúbrica: caso, un riesgo prioritario y su tratamiento)
Requisito de la rúbrica	Dónde se cumple	Lámina
**Explica el caso**	Contexto institucional, brechas y arquitectura	2 – 5
**Un riesgo prioritario**	**`R-01` Ransomware sobre la PC de Secretaría y archivos Excel (`NR = 20`)**, junto con `R-02`	7
**Su tratamiento**	Respaldos 3-2-1 fuera de sitio, segmentación y UPS, en la fase 0–30 días	8
> *Aviso de datos:* al presentar la lámina 2 indica que los datos de la institución son *públicos (LOTAIP)* y que la *infraestructura interna es generada (ficticia verosímil)*.

Guion Cronometrado Lámina por Lámina

🎬 Lámina 1 — Portada (`00:00 – 00:25` · 25 s)
*Habla: Johnny Edith Conde Paucar*
- *En pantalla:* Portada de `DIAPOSITIVAS_AVANCE_01.md`.
- *Qué decir:*
  > _"Saludos cordiales. Mi nombre es Johnny Edith Conde Paucar, estudiante de la carrera de Ingeniería en Telecomunicaciones e Informática de la Universidad Estatal Amazónica. En esta presentación expongo el primer avance incremental de la Guía de Prácticas número 1 de Seguridad Informática, enfocado en la caracterización organizacional, análisis de estándares y gestión de riesgos aplicados al Gobierno Autónomo Descentralizado Parroquial Rural de La Victoria, cantón Macará, provincia de Loja."_

---

🎬 Lámina 2 — Contexto Institucional y Delimitación Ética (`00:25 – 01:05` · 40 s)
*Habla: Johnny Edith Conde Paucar*
- *En pantalla:* Lámina _"1. Contexto Institucional y Delimitación Ética"_.
- *Qué decir:*
  > _"Seleccionamos al GAD Parroquial Victoria Loja por ser un gobierno local cercano a nuestra realidad, que atiende a la parroquia La Victoria. Metodológicamente aplicamos una regla ética estricta: cero escaneos o pruebas intrusivas contra servidores reales. Toda la caracterización proviene de lectura pública pasiva de datos institucionales públicos y de las matrices oficiales de transparencia LOTAIP en la Defensoría del Pueblo; mientras que la infraestructura interna no pública se modela reflejando la realidad estándar de parroquias pequeñas con bajo presupuesto TI, ubicándolo en el Nivel 1 Parcial o Reactivo del marco NIST."_

---

🎬 Lámina 3 — Brechas Públicas de Gobernanza Digital (`01:05 – 01:41` · 36 s)
*Habla: Yunny Viviana Cuevas Santacruz*
- *En pantalla:* Lámina _"2. Brechas Públicas de Gobernanza Digital"_.
- *Qué decir:*
  > _"Sin tocar ningún sistema interno, la sola revisión documental reveló tres brechas críticas de gobernanza: primero, el uso oficial de la cuenta gratuita compartida juntaparroquialvictoria@gmail.com, sin doble factor, y el uso de correos personales y WhatsApp para trámites, lo que elimina la trazabilidad individual. Segundo, trámites 100% presenciales, sin sistema en línea ni pasarela de cobro, con control en Excel y Word. Y tercero, información reservada sin clasificar pese a manejar datos sensibles protegidos por la Ley de Protección de Datos Personales, como cédulas y expedientes sociales."_

---

🎬 Lámina 4 — Inventario y Clasificación CID de Activos (`01:41 – 02:24` · 42 s)
*Habla: Yunny Viviana Cuevas Santacruz*
- *En pantalla:* Lámina _"3. Inventario y Clasificación CID de Activos"_.
- *Qué decir:*
  > _"Con este contexto levantamos 18 activos principales en las 9 categorías exigidas por la guía y los evaluamos según Confidencialidad, Integridad y Disponibilidad en escala de 1 a 3. El resultado muestra que el 72.2% —es decir, 13 de los 18 activos— son de nivel Crítico. Destacan con puntaje máximo de 9 sobre 9 la base de trámites y usuarios en Excel, y con 8 sobre 9 las actas de Junta Parroquial, las firmas electrónicas .p12 para SRI y SERCOP, y la PC principal de Secretaría que representa un punto único de fallo."_

---

🎬 Lámina 5 — Arquitectura Tecnológica Inicial (`02:24 – 03:00` · 36 s)
*Habla: Dioselin Gabriela Chileno Mendoza*
- *En pantalla:* Lámina _"4. Arquitectura Tecnológica Inicial"_.
- *Qué decir:*
  > _"En el diagrama general inicial observamos cómo interactúan estas capas. Hacia el exterior tenemos Gmail, WhatsApp, Facebook y los portales del Estado SRI, SERCOP y DPE. Al ingresar al edificio del GAD por el enlace de fibra, no existe un firewall dedicado ni zona desmilitarizada; todo converge en una red LAN plana sin VLANs donde conviven las PCs de atención, impresoras y puntos Wi-Fi con contraseña compartida. Finalmente, en la oficina los respaldos son locales en discos USB, quedando expuestos tanto a ransomware como a cortes eléctricos frecuentes."_

---

🎬 Lámina 6 — Fundamentos y Estándares de la Industria (`03:00 – 03:44` · 44 s)
*Habla: Dioselin Gabriela Chileno Mendoza*
- *En pantalla:* Lámina _"5. Fundamentos y Estándares de la Industria"_.
- *Qué decir:*
  > _"Para estructurar los controles alineamos el caso con ISO/IEC 27001 y 27002 versión 2022, el marco NIST CSF 2.0 y la normativa ecuatoriana obligatoria: el Esquema Gubernamental EGSI del MINTEL, la LOPDP y la LOTAIP. Especialmente incorporamos el estándar CIS Controls versión 8 en su Grupo de Implementación 1 —higiene cibernética esencial—, porque es el estándar de la industria diseñado específicamente para organizaciones pequeñas que cuentan con un solo técnico de TI y presupuesto limitado."_

---

🎬 Lámina 7 — Matriz de Riesgos `5 × 5` (`03:44 – 04:11` · 28 s)
*Habla: Jennyfer Klayre Proaño Guevara*
- *En pantalla:* Lámina _"6. Evaluación y Matriz de Riesgos 5 × 5"_.
- *Qué decir:*
  > _"Al evaluar 15 escenarios en nuestra matriz cinco por cinco de probabilidad por impacto, identificamos 4 riesgos críticos y 9 riesgos altos. Los dos riesgos más severos alcanzan 20 puntos sobre 25: R-01, una infección por ransomware que cifre la PC de Secretaría y los respaldos USB conectados localmente, paralizando por completo los trámites presenciales; y R-02, ataques de spear-phishing o secuestro de la cuenta Gmail compartida sin doble factor de autenticación. Les siguen con 16 puntos el movimiento lateral por la red plana, R-03, y el daño de archivos por fallas eléctricas sin protección UPS automatizada, R-05."_

---

🎬 Lámina 8 — Plan de Tratamiento para Bajo Presupuesto (`04:11 – 04:48` · 36 s)
*Habla: Jennyfer Klayre Proaño Guevara*
- *En pantalla:* Lámina _"7. Plan de Tratamiento Viable para Bajo Presupuesto"_.
- *Qué decir:*
  > _"Por ello proponemos una hoja de ruta realista en tres fases sin licencias costosas. En los primeros 30 días, acciones inmediatas de costo casi cero: activar autenticación multifactor obligatoria en el correo Gmail institucional, automatizar respaldos cifrados bajo la regla 3-2-1 con una copia aislada fuera de sitio, asegurar la oficina con UPS y corregir Facebook y matrices LOTAIP. De 1 a 3 meses, segmentar la red y el Wi-Fi en VLANs usando un firewall open-source como pfSense u OPNsense, retirar permisos de administrador local y aplicar mínimo privilegio RBAC y clasificación LOPDP. Y de 3 a 6 meses, centralizar alertas con Wazuh SIEM open-source."_

---

🎬 Lámina 9 — Conclusiones y Proyección (`04:48 – 05:32` · 44 s)
*Habla: Johnny Edith Conde Paucar*
- *En pantalla:* Lámina _"8. Conclusiones y Proyección Incremental"_.
- *Qué decir:*
  > _"En conclusión, demostramos que es posible diagnosticar con rigor ético una parroquia pequeña real y priorizar controles estándar de alto impacto ajustados a su presupuesto. Este diagnóstico deja trazado el camino exacto para nuestras siguientes tres entregas incrementales: seguridad web OWASP en la Entrega 2, seguridad y mínimo privilegio en bases de datos en la Entrega 3, y simulación de red segmentada y monitoreo en la Entrega 4."_

---

🎬 Lámina 10 — Cierre / Gracias (`05:32 – 06:00` · 28 s)
*Habla: Todas juntas*
- *En pantalla:* Lámina _"9. Cierre / Gracias"_.
- *Qué decir:*
  > _"Muchas gracias por su atención. Somos el grupo del GAD Parroquial Victoria Loja. Muchas gracias."_
