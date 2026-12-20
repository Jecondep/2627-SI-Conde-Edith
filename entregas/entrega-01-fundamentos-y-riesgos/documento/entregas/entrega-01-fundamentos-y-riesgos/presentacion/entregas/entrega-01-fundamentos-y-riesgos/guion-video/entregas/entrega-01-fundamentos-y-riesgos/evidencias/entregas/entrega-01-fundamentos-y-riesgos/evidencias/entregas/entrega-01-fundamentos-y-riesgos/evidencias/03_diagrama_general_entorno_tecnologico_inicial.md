Evidencia 03 — Diagrama General del Entorno Tecnológico Inicial
GAD Parroquial Victoria Loja (Sección 1.5 de la Guía)

> *Propósito:* Representar gráficamente la arquitectura tecnológica inicial del *GAD Parroquial Victoria Loja* combinando la infraestructura pública verificada (correo Gmail oficial, Facebook, Portal DPE LOTAIP y plataformas estatales) con el escenario interno realista de un GAD parroquial pequeño (red LAN plana sin VLANs, Wi-Fi compartido, atención presencial y PC principal de Secretaría).
> *Archivo editable para http://Draw.io incluido:* [diagrama_entorno_inicial_gad_victoria.drawio](./diagrama_entorno_inicial_gad_victoria.drawio)

> *Leyenda de procedencia de los elementos del diagrama* _(ver [`05_registro_procedencia_datos.md`](./05_registro_procedencia_datos.md))_
>
> | Elemento del diagrama | Origen |
> | :--- | :--- |
> | Ciudadanía, correo Gmail oficial, Facebook, Portal DPE LOTAIP, portales del Estado, áreas parroquiales, 1 apoyo TI ocasional, trámites presenciales | 🟢 público |
> | Router/NAT sin firewall UTM, switch y *red plana `192.168.1.0/24`*, Wi-Fi `WPA2-PSK` compartida, PC principal de Secretaría, carpetas compartidas, respaldo manual en USB, UPS básico | 🟣 *generado* |
>
> _Este diagrama es un *modelo académico*: la parte interna (🟣) es ficticia pero verosímil y *no representa la red real* del GAD._

---

1. Diagrama General de Arquitectura Inicial (Renderizado Nativo Mermaid)

Este diagrama incluye todos los componentes requeridos por el apartado `1.5` de la guía: *usuarios (internos y ciudadanos), áreas parroquiales, red LAN, red inalámbrica, servidores, bases de datos, aplicaciones web, conexión a internet, controles básicos existentes y brechas de seguridad detectadas*.
flowchart TB
    %% Actores externos
    subgraph EXT["🌐 USUARIOS EXTERNOS E INTERNET"]
        CIU["👥 Ciudadanía de La Victoria<br/>Solo consulta / Trámite presencial"]
        PROV["🏢 Proveedores y Contratistas"]
        TEC_CAMPO["📱 Técnicos de Campo y Autoridades<br/>(Dispositivos móviles / Laptops)"]
    end

    %% Nube y Servicios Externos
    subgraph CLOUD["☁️ SERVICIOS EXTERNOS, NUBE Y ESTADO"]
        FB["📘 Facebook Institucional<br/>Difusión de actividades y convocatorias<br/>⚠️ Sin MFA verificado"]
        FREE_MAIL["📧 Correo Gratuito Oficial<br/>⚠️ juntaparroquialvictoria@gmail.com<br/>⚠️ Uso compartido Presidencia / Secretaría<br/>⚠️ Cuentas personales y WhatsApp"]
        GOV["🏛️ Plataformas Estatales Externas<br/>DPE LOTAIP | SRI Facturación<br/>SERCOP Compras | BCE Pagos"]
        DPE["📄 Portal Nacional de Transparencia DPE<br/>Matrices LOTAIP"]
    end

    %% Perímetro Parroquial
    subgraph GAD["🏛️ OFICINA GAD PARROQUIAL VICTORIA LOJA (La Victoria, Macará)"]
        ISP["📡 Enlace Fibra Óptica ISP<br/>Router / NAT Perimetral Básico<br/>(Sin Firewall UTM/IDS dedicado)"]

        SW_CORE["🔀 Switch Principal No Segmentado<br/>⚠️ RED LAN PLANA (192.168.1.0/24 — Sin VLANs)"]

        %% Áreas y Usuarios Internos
        subgraph AREAS["🏢 ÁREAS PARROQUIALES Y USUARIOS INTERNOS (~8-12 personas / PCs + Impresora)"]
            PRES["👤 Presidencia y Junta Parroquial<br/>Presidente, Vicepresidenta y Vocales<br/>Firma Electrónica (.p12)"]
            SEC["💰 Secretaría-Tesorería<br/>Atención presencial (~250 trámites/mes)<br/>Excel, Word, Contabilidad"]
            PLAN["🗺️ Planificación y Proyectos<br/>PDYOT, Proyectos y Cooperación"]
            OBR["⚙️ Obras y Desarrollo Social<br/>Obra menor, mantenimiento, proyectos sociales<br/>👨‍💻 Apoyo TI ocasional (1 persona)"]
        end

        %% Red Inalámbrica
        subgraph WIFI["📶 RED INALÁMBRICA DE OFICINA"]
            AP["📡 Puntos de Acceso Wi-Fi (SOHO)<br/>⚠️ WPA2-PSK con contraseña compartida<br/>⚠️ Sin VLAN separada de invitados"]
            MOV["📱 Móviles de Funcionarios y Visitantes<br/>Conectados al mismo segmento LAN"]
        end

        %% Servidor Local / PC Principal
        subgraph SRV["🖥️ OFICINA / PC PRINCIPAL DE SECRETARÍA (On-Premise)"]
            SRV_MAIN["🗄️ PC Principal de Secretaría<br/>App Local Excel / Word / Carpetas Compartidas"]
            DB_MAIN[("🛢️ BD Trámites y Usuarios en Excel<br/>Actas, Oficios y Presupuesto")]

            SRV_DOC["🗄️ Archivadores Físicos y Carpetas<br/>Actas físicas, oficios, contratos"]
            DB_DOC[("🛢️ Expedientes Físicos<br/>y Datos Personales (LOPDP)")]

            BKP["💾 Respaldos Manuales en Disco USB<br/>⚠️ Sin copia 3-2-1 fuera de sitio<br/>⚠️ UPS básico / Riesgo eléctrico"]
        end
    end

    %% Relaciones Externas
    CIU -->|"Facebook / WhatsApp"| FB
    CIU ==>|"Desplazamiento físico obligatorio<br/>(Sin trámites en línea)"| SEC
    PROV -->|"Correo / WhatsApp"| FREE_MAIL
    CIU -->|"Consulta LOTAIP"| DPE
    TEC_CAMPO -->|"Sin VPN corporativa"| FREE_MAIL
    TEC_CAMPO -->|"HTTPS"| ISP

    %% Salida desde LAN a Internet
    ISP <--> SW_CORE
    SW_CORE -->|"Consultas / Cargas oficiales"| GOV
    SW_CORE -->|"Uso masivo sin control DLP/MFA"| FREE_MAIL
    SW_CORE -->|"Difusión"| FB

    %% Conexiones LAN Plana
    SW_CORE --- PRES
    SW_CORE --- SEC
    SW_CORE --- PLAN
    SW_CORE --- OBR
    SW_CORE --- AP
    AP --- MOV

    %% Acceso a Servidores Locales (Sin Firewall Interno)
    SW_CORE === SRV_MAIN
    SW_CORE === SRV_DOC

    SRV_MAIN --- DB_MAIN
    SRV_DOC --- DB_DOC

    SRV_MAIN -.->|"Copia manual"| BKP
    SRV_DOC -.->|"Copia manual"| BKP
---

2. Lectura Técnica del Diagrama Inicial (Estado Actual vs. Controles Requeridos)
Capa Arquitectónica	Elementos Existentes (Base Operativa)	Debilidades Críticas Visibles en el Diseño Inicial	Controles Propuestos para las Siguientes Fases
**Perímetro e Internet**	Enlace de fibra óptica, router ISP con NAT, Gmail oficial y Facebook institucional.	Sin firewall NGFW/UTM dedicado ni IDS/IPS local; sin dominio propio ni portal web propio; sin DMZ.	Implementar firewall perimetral (ej. pfSense/OPNsense), VPN WireGuard/IPsec para acceso remoto y dominio propio con MFA.
**Red LAN y Wi-Fi**	Switch central, cableado básico y AP Wi-Fi operativo en la oficina del GAD.	**Red plana (`192.168.1.0/24`)**: PCs de Secretaría, Presidencia, impresora y móviles Wi-Fi comparten dominio de difusión.	Segmentación mediante **VLANs** (`VLAN 10 Secretaría`, `VLAN 20 Presidencia`, `VLAN 30 Administración`, `VLAN 99 Invitados Wi-Fi`) + ACLs y WPA2/WPA3 separado.
**Servidores y Bases de Datos**	PC principal de Secretaría con Excel/Word, carpetas compartidas y archivadores físicos.	Oficina sin estándar físico de centro de datos, sin monitoreo SIEM/logs, sin auditoría fina y respaldos manuales en disco USB local.	Control de acceso físico + UPS dimensionado, endurecimiento (*hardening*) con mínimo privilegio (RBAC), monitoreo con **Wazuh** y respaldos automatizados **3-2-1**.
**Aplicaciones e Identidad**	Gmail gratuito oficial, Facebook, Portal DPE LOTAIP y tokens de firma electrónica `.p12`.	Sin trámites en línea; cuenta Gmail compartida sin MFA ni trazabilidad individual; sin sistema de gestión documental.	Estandarización en dominio propio con **MFA**, retiro de cuentas compartidas y diseño de arquitectura web segura bajo **OWASP** (Entrega 02).
---

3. Cómo Abrir o Exportar el Archivo http://Draw.io Incluido

Junto a este documento se encuentra el archivo vectorial editable *[diagrama_entorno_inicial_gad_victoria.drawio](./diagrama_entorno_inicial_gad_victoria.drawio)*:
1. Abre https://app.diagrams.net/ (Draw.io) o la extensión *Draw.io Integration* dentro de tu editor.
2. Selecciona *Archivo → Abrir desde → Dispositivo* y elige `diagrama_entorno_inicial_gad_victoria.drawio`.
3. Puedes exportarlo en un clic como *PNG / SVG / PDF* (`Archivo → Exportar como`) para adjuntarlo en alta resolución si se requiere versión Word/PDF del informe UEA.
