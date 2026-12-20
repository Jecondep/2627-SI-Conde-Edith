Evidencia 05 — Registro de Procedencia de Datos (Público vs. Generado)
GAD Parroquial Victoria Loja · Entrega 01

> *Para qué sirve este documento:* el caso usa una institución real (el GAD Parroquial Victoria Loja) con *datos públicos verificables* y, donde no existe información pública, con *datos generados*: ficticios pero verosímiles, construidos para un escenario académico de GAD parroquial pequeño. Este registro permite al lector saber *en todo momento qué es real y qué fue generado*.
>
> *Aviso:* los datos 🟣 *generados* *no describen* la infraestructura, las configuraciones ni las prácticas reales de la institución. No se ejecutó ningún escaneo, prueba ni acceso sobre sistemas reales.

1. Convención de etiquetas
Etiqueta	Significado	Cómo se usa
🟢	**Público verificado**	Observado en fuente abierta (LOTAIP 2026 o datos institucionales públicos), por lectura pasiva. Se cita la fuente.
🟣	**Generado**	Dato ficticio verosímil, creado para completar lo que no es público. Se redactó según la realidad típica de un GAD parroquial pequeño (*NIST CSF Tier 1*).
🟢🟣	**Mixto**	Existencia o volumen público; configuración interna generada.
⚪	**Juicio del analista**	Valoraciones CID, probabilidad (P), impacto (I) y nivel de riesgo. Son criterios fundamentados, no datos de la institución.
2. Datos públicos verificados 🟢
Dato usado en el entregable	Valor	Fuente
Razón social	Gobierno Autónomo Descentralizado Parroquial Rural de La Victoria	Datos institucionales públicos
Ubicación matriz	Calle Bernardo Valdivieso y Pichincha, La Victoria, Macará, Loja, Ecuador	Datos institucionales públicos
Correo oficial	`juntaparroquialvictoria@gmail.com`	Datos institucionales públicos
Teléfono oficial	07 3109326	Datos institucionales públicos
Jurisdicción	Parroquia La Victoria, cantón Macará, provincia de Loja	Datos institucionales públicos
Estructura orgánica	Junta Parroquial, Presidencia, Secretaría-Tesorería, Planificación	Datos institucionales públicos / LOTAIP
Servicios en línea	Ninguno: atención 100% presencial	LOTAIP / Datos institucionales públicos
Información reservada	Sin clasificación formal de activos reservados / confidenciales	LOTAIP
Portal de Transparencia	Matrices de Transparencia Activa publicadas en Portal DPE	Portal Nacional de Transparencia DPE
3. Datos generados 🟣
Dato generado	Valor del escenario	Razón de plausibilidad
Topología LAN	Red plana `192.168.1.0/24`, sin VLANs	Configuración de fábrica habitual en GAD parroquiales pequeños
Seguridad perimetral	Router/NAT del ISP, sin firewall UTM ni IDS	Coherente con USD 0 en seguridad (dato del escenario)
Wi-Fi	`WPA2-PSK` con clave compartida, en la misma LAN	Práctica común sin segmentación
Respaldos	Copia manual en disco USB local, sin copia fuera de sitio	Consecuencia de un solo apoyo TI y sin presupuesto
Oficina / PC principal	PC principal de Secretaría, UPS básico, sin control de acceso	Típico de oficinas parroquiales pequeñas
Servidores locales	PC principal de Secretaría (Excel, Word, carpetas compartidas)	Deriva de los trámites presenciales declarados
Autenticación	Sin MFA; permisos de administrador local; firmas `.p12` en PCs	Coherente con el uso de cuenta Gmail compartida
Antivirus y parches	Heterogéneos, sin gestión central	Típico con 1 apoyo TI ocasional
Usuarios diarios de PC	8–12 personas	Estimación a partir de estructura parroquial
Roles de archivos Excel	Privilegios amplios, sin auditoría fina	Práctica frecuente en control con Excel
Entorno eléctrico	Cortes frecuentes en la zona	Contexto cualitativo, no medición
Cifrado de equipos móviles	Ausente	Coherente con falta de política
Trámites mensuales	~250 atenciones / trámites presenciales mensuales	Estimación verosímil para parroquia pequeña
Inversión en seguridad	USD 0.00 en seguridad informática / respaldos cloud	Coherente con presupuesto parroquial limitado
4. Reglas de generación aplicadas

1. *Solo se generó lo que no es público.* Todo lo público se citó tal cual en la fuente.
2. *Los datos generados son conservadores y coherentes* con los datos públicos (por ejemplo, USD 0 en seguridad respalda «sin firewall dedicado»).
3. *Ningún dato generado incluye* contraseñas, direcciones IP reales, nombres de personas ni configuraciones de sistemas reales.
4. *Se omitieron datos personales* innecesarios para el análisis: no se incluyen nombres de autoridades ni remuneraciones individuales.
5. *Toda tabla con datos mixtos* lleva una columna *Origen* con la etiqueta correspondiente.

5. Dónde aparece cada etiqueta
Documento	Dónde ver el origen
Inventario de activos (Evidencia 02)	Columna **Origen del dato**
Tabla relacional y matriz de riesgos (Evidencia 04)	Columnas **Origen** y **Origen vuln.**
Diagrama inicial (Evidencia 03 y `.drawio`)	Leyenda del diagrama
Informe de avance	Sección 3.1 y Anexo 5
