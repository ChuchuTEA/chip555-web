"""Genera index.html (español) y en/index.html (inglés) desde una sola plantilla.

Uso:  python build.py
Los textos están en T["es"] y T["en"]; la estructura, en PAGE.
"""
from pathlib import Path

SITE = "https://chip555-web.vercel.app/"  # cambiar acá cuando haya dominio propio
REPO = "https://github.com/ChuchuTEA/Chip555"
RELEASE = REPO + "/releases/latest"
PACKS = "https://github.com/ChuchuTEA/chip555-packs/blob/main/CONTRIBUTING.md"

GH_ICON = ('<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 '
           '5.47 7.59.4.07.55-.17.55-.38v-1.33c-2.23.48-2.7-1.07-2.7-1.07-.36-.92-.89-1.17-.89-1.17-.73-.5.06-.49.06-.49.8.06 '
           '1.23.83 1.23.83.72 1.22 1.88.87 2.33.66.07-.52.28-.87.5-1.07-1.78-.2-3.65-.89-3.65-3.95 0-.87.31-1.59.82-2.15-.08-.2'
           '-.36-1.02.08-2.12 0 0 .67-.21 2.2.82a7.6 7.6 0 0 1 4 0c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27'
           '.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48v2.2c0 .21.15.46.55.38A8 8 0 0 0 16 8c0-4.42-3.58-8-8-8z"/></svg>')
DL_ICON = ('<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">'
           '<path d="M8 1.5v9M4 7l4 4 4-4M2 14.5h12"/></svg>')

MCP_JSON = """{
  <span class="s">"mcpServers"</span>: {
    <span class="s">"chip555"</span>: {
      <span class="s">"command"</span>: "C:\\\\Users\\\\<USER>\\\\AppData\\\\Local\\\\Programs\\\\Chip555\\\\chip555.exe",
      <span class="s">"args"</span>: ["mcp"]
    }
  }
}"""
CLAUDE_CODE = 'claude mcp add chip555 -- "C:\\Users\\<USER>\\AppData\\Local\\Programs\\Chip555\\chip555.exe" mcp'

PENDRIVE_SVG = """<svg viewBox="0 0 640 420" role="img" aria-label="{aria}" style="font-family:Barlow,sans-serif">
  <rect width="640" height="420" fill="#0B0C0D"/>
  <path stroke="#1A1C1F" d="M0 60h640M0 120h640M0 180h640M0 240h640M0 300h640M0 360h640M80 0v420M160 0v420M240 0v420M320 0v420M400 0v420M480 0v420M560 0v420"/>
  <g transform="translate(56 96)">
    <rect x="0" y="40" width="62" height="34" fill="#26282C" stroke="#8C9096" stroke-width="2"/>
    <rect x="12" y="50" width="10" height="6" fill="#8C9096"/><rect x="40" y="50" width="10" height="6" fill="#8C9096"/>
    <rect x="62" y="22" width="150" height="70" fill="#1C3054" stroke="#8FA8D6" stroke-width="2"/>
    <rect x="212" y="30" width="16" height="54" fill="#1C3054" stroke="#8FA8D6" stroke-width="2"/>
    <circle cx="190" cy="57" r="5" fill="#F26B1D"/>
    <text x="80" y="64" fill="#F2F2F0" font-size="20" font-weight="600" letter-spacing="1">CHIP555</text>
  </g>
  <g font-size="17" fill="#C9CCD0">
    <text x="330" y="96" fill="#8C9096" font-size="13" letter-spacing="2">E:\\ USB</text>
    <text x="330" y="132">Chip555\\</text>
    <rect x="322" y="148" width="262" height="36" fill="#E1251B"/>
    <text x="334" y="172" fill="#FFFFFF" font-weight="600">&#9654;  {run}</text>
    <text x="330" y="216">{reports}\\</text>
    <text x="352" y="248" fill="#8FA8D6">{index}</text>
    <text x="352" y="278">{f1}</text>
    <text x="352" y="308">{f2}</text>
  </g>
  <g font-size="14" letter-spacing="2" font-weight="600">
    <text x="56" y="250" fill="#F2F2F0">{l1}</text>
    <text x="56" y="276" fill="#8C9096">{l2}</text>
    <text x="56" y="298" fill="#8C9096">{l3}</text>
  </g>
</svg>"""

T = {
"es": dict(
  lang="es", other="en/index.html", other_label="EN", other_aria="Read in English", base="",
  title="Chip555 — Revisa tu placa de KiCad antes de mandarla a fabricar",
  desc="Chip555 es un programa de código abierto que revisa esquemáticos y placas de KiCad y encuentra los errores que cuestan una placa, antes de fabricarla.",
  nav=["Qué revisa", "Cifras", "Instalar", "Para IA", "GitHub"],
  eyebrow="Código abierto <b>·</b> Windows <b>·</b> KiCad 6 a 10",
  h1="Revisa tu placa de KiCad antes de mandarla a <em>fabricar.</em>",
  lead="Chip555 lee tu esquemático o tu PCB y encuentra los errores que cuestan una placa: un RESET flotante, un diodo al revés, un I2C sin pull-ups. Cada aviso dice de dónde sale y qué hacer.",
  b1="Descargar para Windows", b2="Contribuir en GitHub",
  meta="v1.0 · Windows 10 y 11 · Sin GPU, sin IA, sin conexión",
  gif_alt="Chip555 en el editor de placas de KiCad: clic en el botón, aparecen los hallazgos y al tocar uno se selecciona el componente",
  gif_cap='Placa demo: <a href="https://github.com/Hanqaqa/Easyduino">Easyduino Nano</a> de Hanqaqa (CERN-OHL-P-2.0), con un pin de GND pasado a +5V a propósito.',
  stats=[("98", " %", "de los errores sembrados, detectados"), ("0,08", "", "falsas alarmas confirmadas por placa"),
         ("122", "", "placas reales de código abierto medidas"), ("0", "", "datos que salen de tu PC")],
  stats_note='Método, límites y resultados en el <a href="{repo}/blob/main/docs/Chip555_Validation_Report.pdf">informe de validación</a> (en inglés).',
  s1_k="01 — Qué revisa", s1_h="Los errores que te cuestan una placa.",
  s1_p="Reglas escritas a partir de errores que placas reales llegaron a fabricar. Sin IA en la revisión: el mismo diseño siempre da el mismo resultado.",
  checks=[
    ("Polaridad", "Diodos al revés", "Diodos de protección, de reset y P-MOSFET contra inversión de polaridad montados al revés."),
    ("Pines críticos", "RESET y alimentación sueltos", "Pines de RESET, BOOT o de alimentación flotantes; masa conectada a una alimentación y al revés."),
    ("Buses", "I2C sin pull-up", "SDA y SCL sin resistencia de pull-up, o con un valor que no sirve para el bus."),
    ("Reguladores", "Capacitor de salida de los LDO", "Salida de regulador sin capacitor, o con menos capacidad de la que pide su datasheet."),
    ("Conectores", "USB-C", "CC en los pads equivocados, y diferencia de largo del par D+/D− en placas de alta velocidad."),
    ("Tensiones", "Divisores de regulador", "El divisor de realimentación no da la tensión del riel. Chips alimentados por encima de su máximo absoluto."),
    ("Evidencia", "La página del datasheet", "Cada aviso dice de dónde sale y, si encuentra el datasheet, muestra la página con el texto resaltado."),
    ("Símbolos", "Tu símbolo contra el oficial", "Pin por pin contra la librería de KiCad: nombres y tipos eléctricos, aunque tu símbolo diga passive."),
    ("KiCad", "Más el ERC y el DRC de KiCad", "Corre el ERC y el DRC del propio KiCad (8 o posterior) en el mismo informe, sin repetir lo que ya explica."),
  ],
  levels=[("t-c", "CONFIRMADO", "lo prueban las conexiones"), ("t-p", "PROBABLE", "revísalo o explica por qué está bien"), ("t-i", "INFO", "para tener en cuenta")],
  s2_k="02 — Cómo se usa", s2_h="Donde ya trabajas.",
  s2_p="Desde KiCad, desde la terminal o desde un pendrive. El informe queda junto a tu proyecto.",
  f=[
    ("Informe", "Un informe que se puede trabajar.",
     "Un solo archivo HTML que funciona sin conexión. Termina con un veredicto de una línea.",
     ["Filtrar por nivel y buscar por referencia o red", "Marcar cada hallazgo como mirado, con barra de progreso",
      "Clic en una página del datasheet para ampliarla", "También en .md, para versionarlo con tu proyecto"],
     "img", "assets/img/informe.webp", "Informe interactivo de Chip555 con hallazgos CONFIRMADO y PROBABLE, filtros y buscador", 1400, 916),
    ("KiCad", "Un botón dentro de KiCad.",
     "El instalador agrega «Revisar con Chip555» al editor de placas de KiCad 7 a 10, y lo quita al desinstalar.",
     ["Clic en un hallazgo y el componente queda seleccionado en la placa", "No hace falta Python ni configurar nada",
      "Desde el esquemático, con la lista de materiales de KiCad"],
     "img", "assets/img/kicad-es.webp", "Ventana de Chip555 sobre el editor de placas de KiCad con un hallazgo seleccionado", 960, 625),
    ("Portátil", "Modo pendrive.",
     "Descomprime la versión portátil en un pendrive y en cualquier PC haz doble clic en «Revisar todo»: busca los proyectos de KiCad, los revisa todos y abre un índice.",
     ["No se instala nada", "Nada se escribe fuera del pendrive", "Los informes quedan en el pendrive"],
     "svg", None, "Pendrive con Chip555 y la carpeta de informes", 0, 0),
  ],
  pend=dict(aria="Pendrive con Chip555: Revisar todo e informes", run="Revisar todo", reports="informes", index="indice.html",
            f1="placa-sensor_revision.html", f2="fuente-5v_revision.html", l1="SIN INSTALAR", l2="NADA SE ESCRIBE", l3="FUERA DEL PENDRIVE"),
  s3_k="03 — Para agentes de IA", s3_h="Que tu agente revise antes de decir «listo».",
  s3_p="<code>chip555 mcp</code> es un servidor MCP local para Claude, Cursor o cualquier generador de placas. Corre en tu PC, sin conexión, y es determinista: el mismo diseño, la misma respuesta.",
  tools=[("review_kicad_project", "Un proyecto de KiCad en disco"), ("review_design", "Un circuito en JSON, sin archivos de KiCad"),
         ("check_symbol", "El pinout de un chip antes de usarlo"), ("trace_net", "Adónde va una red, o en qué red está un pin")],
  code1="Claude Desktop y Cursor", code2="Claude Code", copy="Copiar", copied="Copiado",
  hint="<code>chip555 mcp --config</code> imprime este bloque con las rutas de tu PC.",
  s4_k="04 — Instalar", s4_h="Tres pasos.",
  s4_p="Para Windows 10 y 11. No necesitas Python ni una GPU.",
  steps=[("Descarga", 'Baja <code>Chip555-instalador-&lt;versión&gt;.exe</code> de la <a href="{rel}">última versión</a> en GitHub.'),
         ("Instala", "Ábrelo y elige el idioma. El instalador agrega el botón de Chip555 a KiCad."),
         ("Revisa", "Abre tu placa en KiCad y toca <strong>Revisar con Chip555</strong>. O arrastra el archivo sobre el programa.")],
  note="<strong>Windows puede avisarte.</strong> El instalador todavía no está firmado, así que SmartScreen puede mostrar «Windows protegió tu PC». Toca <strong>Más información → Ejecutar de todas formas</strong>. El código está en GitHub para que lo revises.",
  alt='¿Prefieres el código? <code>git clone {repo}</code> · <code>pip install -r requirements.txt</code> · <code>python chip555.py plugin</code>',
  s5_k="05 — Contribuir", s5_h="No hace falta programar.",
  s5_p="Cada falsa alarma que deja de aparecer y cada error real que aprende a detectar le ahorra una placa a alguien.",
  contrib=[("5 min", "Reporta una falsa alarma", "O un error que Chip555 no vio. Lo más útil es el diseño, o las redes y pines involucrados.", REPO + "/issues/new/choose", "Abrir un issue"),
           ("10 min", "Revisa una Chip Card", "Compara una card con su datasheet. Dos revisiones de personas distintas la marcan como verificada.", PACKS, "Ver Chip555-packs"),
           ("20 min", "Traduce", "Revisa la traducción del informe y del instalador: portugués, francés, alemán, ruso, chino o japonés.", REPO + "/blob/main/docs/TRADUCCIONES.md", "Ver traducciones")],
  foot="Chip555 es software libre bajo licencia MIT. Las Chip Cards, CC BY 4.0. Los datasheets son de sus fabricantes y no se redistribuyen. Hecho en San Luis, Argentina, por Tomás Arancibia.",
  foot_links=[("GitHub", REPO), ("Changelog", REPO + "/blob/main/CHANGELOG.md"), ("Licencia", REPO + "/blob/main/LICENSE"), ("Informe de validación", REPO + "/blob/main/docs/Chip555_Validation_Report.pdf")],
),
"en": dict(
  lang="en", other="../index.html", other_label="ES", other_aria="Leer en español", base="../",
  title="Chip555 — Check your KiCad board before you send it to fab",
  desc="Chip555 is an open-source program that checks KiCad schematics and boards and finds the mistakes that cost you a board, before you order it.",
  nav=["What it checks", "Numbers", "Install", "For AI", "GitHub"],
  eyebrow="Open source <b>·</b> Windows <b>·</b> KiCad 6 to 10",
  h1="Check your KiCad board before you send it to <em>fab.</em>",
  lead="Chip555 reads your schematic or PCB and finds the mistakes that cost a board: a floating RESET, a reversed diode, an I2C bus with no pull-ups. Every finding says where it comes from and what to do.",
  b1="Download for Windows", b2="Contribute on GitHub",
  meta="v1.0 · Windows 10 and 11 · No GPU, no AI, works offline",
  gif_alt="Chip555 in the KiCad PCB editor: click the button, the findings appear, and clicking one selects the part",
  gif_cap='Demo board: <a href="https://github.com/Hanqaqa/Easyduino">Easyduino Nano</a> by Hanqaqa (CERN-OHL-P-2.0), with one GND pin moved to +5V on purpose.',
  stats=[("98", "%", "of seeded errors detected"), ("0.08", "", "confirmed false alarms per board"),
         ("122", "", "real open-source boards measured"), ("0", "", "bytes of your design leave your PC")],
  stats_note='Method, limits and results in the <a href="{repo}/blob/main/docs/Chip555_Validation_Report.pdf">validation report</a>.',
  s1_k="01 — What it checks", s1_h="The mistakes that cost you a board.",
  s1_p="Rules written from mistakes that real boards were actually manufactured with. No AI in the review: the same design always gets the same answer.",
  checks=[
    ("Polarity", "Reversed diodes", "Protection and reset diodes, and reverse-polarity P-MOSFETs, installed backwards."),
    ("Critical pins", "Floating RESET and power pins", "RESET, BOOT or supply pins left floating; ground tied to a supply and the other way round."),
    ("Buses", "I2C with no pull-ups", "SDA and SCL with no pull-up resistor, or with a value that does not suit the bus."),
    ("Regulators", "LDO output capacitor", "Regulator output with no capacitor, or with less capacitance than its datasheet asks for."),
    ("Connectors", "USB-C", "CC on the wrong pads, and D+/D− length mismatch on boards that can run High Speed."),
    ("Voltages", "Regulator dividers", "Feedback divider that does not give the rail's voltage. Chips powered above their absolute maximum."),
    ("Evidence", "The datasheet page", "Every finding says where it comes from and, when the datasheet is found, shows the page with the text highlighted."),
    ("Symbols", "Your symbol vs. the official one", "Pin by pin against the KiCad library: names and electrical types, even when your symbol says passive."),
    ("KiCad", "Plus KiCad's ERC and DRC", "Runs KiCad's own ERC and DRC (8 or later) in the same report, without repeating what it already explains."),
  ],
  levels=[("t-c", "CONFIRMED", "the connections prove it"), ("t-p", "LIKELY", "check it, or explain why it is fine"), ("t-i", "INFO", "worth knowing")],
  s2_k="02 — How you use it", s2_h="Right where you work.",
  s2_p="From KiCad, from the command line or from a USB drive. The report is saved next to your project.",
  f=[
    ("Report", "A report you can work through.",
     "One HTML file that works offline. It ends with a one-line verdict.",
     ["Filter by level, search by reference or net", "Tick off each finding, with a progress bar",
      "Click a datasheet page to zoom in", "Also as .md, to version it with your project"],
     "img", "assets/img/informe.webp", "Chip555 interactive report with CONFIRMED and LIKELY findings, filters and search", 1400, 916),
    ("KiCad", "A button inside KiCad.",
     "The installer adds “Check with Chip555” to the PCB editor of KiCad 7 to 10, and removes it on uninstall.",
     ["Click a finding and the part is selected on the board", "No Python, nothing to configure",
      "From the schematic, through KiCad's bill of materials"],
     "img", "assets/img/kicad-en.webp", "Chip555 window over the KiCad PCB editor with one finding selected", 960, 625),
    ("Portable", "USB drive mode.",
     "Unzip the portable version onto a USB drive and, on any PC, double-click “Revisar todo” (check all): it finds every KiCad project, checks them all and opens an index.",
     ["Nothing is installed", "Nothing is written outside the drive", "Reports stay on the drive"],
     "svg", None, "USB drive with Chip555 and the reports folder", 0, 0),
  ],
  pend=dict(aria="USB drive with Chip555: Check all and reports", run="Revisar todo", reports="reports", index="index.html",
            f1="sensor-board_review.html", f2="5v-supply_review.html", l1="NO INSTALL", l2="NOTHING WRITTEN", l3="OUTSIDE THE DRIVE"),
  s3_k="03 — For AI agents", s3_h="Have your agent check before it says “done”.",
  s3_p="<code>chip555 mcp</code> is a local MCP server for Claude, Cursor or any board generator. It runs on your PC, offline, and it is deterministic: same design, same answer.",
  tools=[("review_kicad_project", "A KiCad project on disk"), ("review_design", "A circuit as JSON, without KiCad files"),
         ("check_symbol", "A chip's pinout before you use it"), ("trace_net", "Where a net goes, or which net a pin is on")],
  code1="Claude Desktop and Cursor", code2="Claude Code", copy="Copy", copied="Copied",
  hint="<code>chip555 mcp --config</code> prints this block with your PC's paths.",
  s4_k="04 — Install", s4_h="Three steps.",
  s4_p="For Windows 10 and 11. No Python or GPU needed.",
  steps=[("Download", 'Get <code>Chip555-instalador-&lt;version&gt;.exe</code> from the <a href="{rel}">latest release</a> on GitHub.'),
         ("Install", "Run it and pick your language. The installer adds the Chip555 button to KiCad."),
         ("Check", "Open your board in KiCad and click <strong>Check with Chip555</strong>. Or drop the file onto the program.")],
  note="<strong>Windows may warn you.</strong> The installer is not signed yet, so SmartScreen may show “Windows protected your PC”. Click <strong>More info → Run anyway</strong>. The source is on GitHub for you to review.",
  alt='Prefer the source? <code>git clone {repo}</code> · <code>pip install -r requirements.txt</code> · <code>python chip555.py plugin</code>',
  s5_k="05 — Contribute", s5_h="No coding needed.",
  s5_p="Every false alarm it stops raising and every real mistake it learns to catch saves someone a board.",
  contrib=[("5 min", "Report a false alarm", "Or a mistake Chip555 missed. The design helps most, or the nets and pins involved.", REPO + "/issues/new/choose", "Open an issue"),
           ("10 min", "Review a Chip Card", "Compare a card with its datasheet. Two reviews by different people mark it as verified.", PACKS, "See Chip555-packs"),
           ("20 min", "Translate", "Review the report and installer translation: Portuguese, French, German, Russian, Chinese or Japanese.", REPO + "/blob/main/docs/TRADUCCIONES.md", "See translations")],
  foot="Chip555 is free software under the MIT license. Chip Cards are CC BY 4.0. Datasheets belong to their manufacturers and are not redistributed. Made in San Luis, Argentina, by Tomás Arancibia.",
  foot_links=[("GitHub", REPO), ("Changelog", REPO + "/blob/main/CHANGELOG.md"), ("License", REPO + "/blob/main/LICENSE"), ("Validation report", REPO + "/blob/main/docs/Chip555_Validation_Report.pdf")],
),
}

IDS = ["que-revisa", "cifras", "instalar", "ia"]


def page(t):
    b = t["base"]
    nav = "".join(f'<li><a href="#{i}">{n}</a></li>' for i, n in zip(IDS, t["nav"][:4]))
    nav += f'<li><a href="{REPO}">{t["nav"][4]}</a></li>'
    stats = "".join(f'<div class="stat"><div class="n">{n}<small>{u}</small></div><p>{l}</p></div>' for n, u, l in t["stats"])
    checks = "".join(f'<div class="check{" kicad" if i == 8 else ""}"><div class="k">{i+1:02d} · {k.upper()}</div><h3>{h}</h3><p>{p}</p></div>'
                     for i, (k, h, p) in enumerate(t["checks"]))
    levels = "".join(f'<span><span class="tag {c}">{n}</span>{d}</span>' for c, n, d in t["levels"])
    feats = ""
    for k, h, p, items, kind, src, alt, w, hh in t["f"]:
        li = "".join(f"<li>{x}</li>" for x in items)
        pic = (f'<img src="{b}{src}" alt="{alt}" width="{w}" height="{hh}" loading="lazy" decoding="async">' if kind == "img"
               else PENDRIVE_SVG.format(**t["pend"]))
        feats += f'<div class="feature"><div class="txt"><div class="label">{k}</div><h3>{h}</h3><p>{p}</p><ul>{li}</ul></div><div class="pic">{pic}</div></div>'
    tools = "".join(f"<div><code>{c}</code><span>{d}</span></div>" for c, d in t["tools"])
    steps = "".join(f'<div class="step"><div class="num">{i+1}</div><h3>{h}</h3><p>{p.format(rel=RELEASE)}</p></div>' for i, (h, p) in enumerate(t["steps"]))
    contrib = "".join(f'<a class="card" href="{u}"><div class="label">{tm}</div><h3>{h}</h3><p>{p}</p><span class="go">{go} →</span></a>'
                      for tm, h, p, u, go in t["contrib"])
    flinks = "".join(f'<a href="{u}">{n}</a>' for n, u in t["foot_links"])
    lang = t["lang"]
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
<meta name="theme-color" content="#050505">
<link rel="icon" href="{b}assets/img/logo.svg" type="image/svg+xml">
<link rel="alternate" hreflang="es" href="{SITE}">
<link rel="alternate" hreflang="en" href="{SITE}en/">
<link rel="canonical" href="{SITE}{"" if lang == "es" else "en/"}">
<meta property="og:url" content="{SITE}{"" if lang == "es" else "en/"}">
<meta property="og:title" content="{t["title"]}">
<meta property="og:description" content="{t["desc"]}">
<meta property="og:image" content="{SITE}assets/img/kicad-{lang}.webp">
<link rel="preload" href="{b}assets/fonts/archivo-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{b}assets/fonts/archivo-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{b}assets/style.css">
</head>
<body>

<header class="nav"><div class="wrap">
  <a class="logo" href="#top" aria-label="Chip555"><img src="{b}assets/img/logo.svg" alt="" width="26" height="26">Chip555</a>
  <ul>{nav}</ul>
  <a class="lang" href="{t["other"]}" hreflang="{"en" if lang == "es" else "es"}" aria-label="{t["other_aria"]}">{t["other_label"]}</a>
</div></header>

<main id="top">
<section class="hero"><div class="wrap">
  <div class="label">{t["eyebrow"]}</div>
  <h1>{t["h1"]}</h1>
  <p class="lead">{t["lead"]}</p>
  <div class="btns">
    <a class="btn btn-red" href="{RELEASE}">{DL_ICON}{t["b1"]}</a>
    <a class="btn btn-ghost" href="{REPO}">{GH_ICON}{t["b2"]}</a>
  </div>
  <p class="meta">{t["meta"]}</p>
  <figure class="shot">
    <img src="{b}assets/img/chip555-kicad-{lang}.gif" alt="{t["gif_alt"]}" width="960" height="625" fetchpriority="high">
  </figure>
  <p class="cap">{t["gif_cap"]}</p>

  <div class="stats" id="cifras">{stats}</div>
  <p class="stats-note">{t["stats_note"].format(repo=REPO)}</p>
</div></section>

<section class="block" id="que-revisa"><div class="wrap">
  <div class="head"><div><div class="label">{t["s1_k"]}</div><h2>{t["s1_h"]}</h2></div><p>{t["s1_p"]}</p></div>
  <div class="checks">{checks}</div>
  <div class="levels">{levels}</div>
</div></section>

<section class="block"><div class="wrap">
  <div class="head"><div><div class="label">{t["s2_k"]}</div><h2>{t["s2_h"]}</h2></div><p>{t["s2_p"]}</p></div>
  <div class="features">{feats}</div>
</div></section>

<section class="block" id="ia"><div class="wrap">
  <div class="ai">
    <div>
      <div class="label">{t["s3_k"]}</div>
      <h2 class="h2">{t["s3_h"]}</h2>
      <p>{t["s3_p"]}</p>
      <div class="tools">{tools}</div>
    </div>
    <div>
      <div class="code"><div class="code-bar"><span class="label">{t["code1"]}</span><button class="copy" type="button" data-copy="c1">{t["copy"]}</button></div><pre id="c1">{MCP_JSON.replace("<USER>", "&lt;tu-usuario&gt;" if lang == "es" else "&lt;you&gt;")}</pre></div>
      <div class="code"><div class="code-bar"><span class="label">{t["code2"]}</span><button class="copy" type="button" data-copy="c2">{t["copy"]}</button></div><pre id="c2">{CLAUDE_CODE.replace("<USER>", "&lt;tu-usuario&gt;" if lang == "es" else "&lt;you&gt;")}</pre></div>
      <p class="hint">{t["hint"]}</p>
    </div>
  </div>
</div></section>

<section class="block" id="instalar"><div class="wrap">
  <div class="head"><div><div class="label">{t["s4_k"]}</div><h2>{t["s4_h"]}</h2></div><p>{t["s4_p"]}</p></div>
  <div class="steps">{steps}</div>
  <div class="note">{t["note"]}</div>
  <p class="alt">{t["alt"].format(repo=REPO)}</p>
  <div class="btns" style="margin-top:28px"><a class="btn btn-red" href="{RELEASE}">{DL_ICON}{t["b1"]}</a></div>
</div></section>

<section class="block" id="contribuir"><div class="wrap">
  <div class="head"><div><div class="label">{t["s5_k"]}</div><h2>{t["s5_h"]}</h2></div><p>{t["s5_p"]}</p></div>
  <div class="contrib">{contrib}</div>
</div></section>
</main>

<footer><div class="wrap">
  <div><a class="logo" href="#top"><img src="{b}assets/img/logo.svg" alt="" width="26" height="26">Chip555</a><p style="margin-top:14px">{t["foot"]}</p></div>
  <nav>{flinks}</nav>
</div></footer>

<script>
document.querySelectorAll('.copy').forEach(function(b){{
  b.addEventListener('click',function(){{
    var txt=document.getElementById(b.dataset.copy).innerText;
    var done=function(){{b.textContent='{t["copied"]}';b.classList.add('ok');setTimeout(function(){{b.textContent='{t["copy"]}';b.classList.remove('ok')}},1600)}};
    if(navigator.clipboard){{navigator.clipboard.writeText(txt).then(done,function(){{}})}}
  }});
}});
</script>
</body>
</html>
"""


if __name__ == "__main__":
    root = Path(__file__).parent
    (root / "index.html").write_text(page(T["es"]), encoding="utf-8")
    (root / "en").mkdir(exist_ok=True)
    (root / "en" / "index.html").write_text(page(T["en"]), encoding="utf-8")
    print("ok: index.html, en/index.html")
