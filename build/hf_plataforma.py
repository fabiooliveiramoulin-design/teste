# Página "Plataforma" (plataforma.html): motores do RAPP, Agentes, Gêmeo digital, Passaporte da Fazenda,
# culturas atendidas e gestão do dia a dia. Sem valores, sem nomes de clientes; funcionalidades em desenvolvimento.
import sys
_m = sys.modules["__main__"]
Page, shell, feats, card = _m.Page, _m.shell, _m.feats, _m.card

MOTORES = [
    (("Motor de Protocolos", "Motor de Protocolos", "Protocol Engine"),
     ("Cada certificação vira um modelo dentro do RAPP. Sensores, documentos e checklists com foto comprovam item por item, e o auditor consulta tudo num portal só de leitura.",
      "Cada certificación se convierte en un modelo dentro del RAPP. Sensores, documentos y listas con foto comprueban ítem por ítem, y el auditor consulta todo en un portal de solo lectura.",
      "Each certification becomes a model inside RAPP. Sensors, documents and photo checklists prove item by item, and the auditor reviews everything in a read-only portal.")),
    (("Motor de Origem", "Motor de Origen", "Origin Engine"),
     ("Polígono de cada talhão, imagens de satélite desde 2020 e um dossiê por lote, pronto para o comprador que exige produto livre de desmatamento.",
      "Polígono de cada lote, imágenes satelitales desde 2020 y un legajo por partida, listo para el comprador que exige producto libre de deforestación.",
      "Each field's polygon, satellite images since 2020 and a dossier per lot, ready for buyers that require deforestation-free produce.")),
    (("Catálogo de Culturas", "Catálogo de Cultivos", "Crop Catalogue"),
     ("Fases, necessidade de água, pragas e janelas de cada cultura. Uma cultura nova é configuração, não um sistema novo.",
      "Fases, necesidad de agua, plagas y ventanas de cada cultivo. Un cultivo nuevo es configuración, no un sistema nuevo.",
      "Stages, water needs, pests and windows for each crop. A new crop is configuration, not a new system.")),
    (("Motor de Recursos", "Motor de Recursos", "Resource Engine"),
     ("Água, energia, fertilizantes e defensivos medidos contra o limite da licença e do protocolo. O alerta chega antes de estourar a outorga.",
      "Agua, energía, fertilizantes y fitosanitarios medidos contra el límite del permiso y del protocolo. La alerta llega antes de superar la concesión de agua.",
      "Water, energy, fertiliser and crop protection measured against permit and protocol limits. The alert comes before the water licence is exceeded.")),
    (("Motor de Ativos", "Motor de Activos", "Asset Engine"),
     ("A assinatura de funcionamento do RAPP em qualquer equipamento: pivô, bomba, colhedora, algodoeira, secador, câmara fria.",
      "La firma de funcionamiento del RAPP en cualquier equipo: pivote, bomba, cosechadora, desmotadora, secadora, cámara fría.",
      "RAPP's operating signature on any equipment: pivot, pump, harvester, cotton gin, dryer, cold room.")),
    (("Motor de Pós-colheita e Lotes", "Motor de Poscosecha y Partidas", "Post-harvest and Lot Engine"),
     ("Beneficiamento, secagem, embalagem e armazenagem, com cada lote ligado ao talhão de onde veio.",
      "Procesamiento, secado, empaque y almacenamiento, con cada partida vinculada al lote de origen.",
      "Processing, drying, packing and storage, with every lot tied to the field it came from.")),
    (("Motor Animal", "Motor Animal", "Livestock Engine"),
     ("Identificação individual, saúde, reprodução e trânsito do rebanho, com a origem de cada animal.",
      "Identificación individual, salud, reproducción y tránsito del rodeo, con el origen de cada animal.",
      "Individual identification, health, reproduction and movement of the herd, with each animal's origin.")),
    (("Motor de Clima e Carbono", "Motor de Clima y Carbono", "Climate and Carbon Engine"),
     ("Inventário de emissões por safra e medição pronta para verificação independente.",
      "Inventario de emisiones por zafra y medición lista para verificación independiente.",
      "Emissions inventory per season and measurement ready for independent verification.")),
]


def plataforma():
    pg = Page()
    title = pg.title("Plataforma — Help Farm", "Plataforma — Help Farm", "Platform — Help Farm")
    th = "".join(pg.t(*h, "th") for h in [("Motor", "Motor", "Engine"), ("O que entrega", "Qué entrega", "What it delivers")])
    trs = "".join("<tr>%s%s</tr>" % (pg.t(*a, "td"), pg.t(*b, "td")) for a, b in MOTORES)
    body = f'''
<div class="hero sub hfsub">
  <div class="wrap">
    <p class="crumb"><a href="./">Help Farm</a> / {pg.t("Plataforma", "Plataforma", "Platform")}</p>
    {pg.t("O sistema operacional de desempenho e conformidade da fazenda.", "El sistema operativo de desempeño y cumplimiento del establecimiento.", "The farm's operating system for performance and compliance.", "h1")}
    {pg.t("O RAPP prevê o problema, comprova a conformidade e transforma a fazenda em um ativo verificado para quem compra, financia e segura. Uma única plataforma para qualquer cultura.", "El RAPP prevé el problema, comprueba el cumplimiento y convierte el establecimiento en un activo verificado para quien compra, financia y asegura. Una sola plataforma para cualquier cultivo.", "RAPP foresees the problem, proves compliance and turns the farm into a verified asset for buyers, lenders and insurers. One platform for any crop.", "p", "lead")}
  </div>
</div>
<section>
  <div class="wrap">
    <div class="head">{pg.t("Motores do RAPP", "Motores del RAPP", "RAPP engines", "span", "eyebrow")}{pg.t("Oito motores, um único cérebro.", "Ocho motores, un solo cerebro.", "Eight engines, one brain.", "h2")}</div>
    {pg.t("Todas as medições, documentos e registros de campo são cruzados e analisados no RAPP, a IA exclusiva do Help Farm. Cada motor é uma visão do mesmo cérebro, configurada por cultura, protocolo e país.", "Todas las mediciones, documentos y registros de campo se cruzan y analizan en el RAPP, la IA exclusiva de Help Farm. Cada motor es una vista del mismo cerebro, configurada por cultivo, protocolo y país.", "Every measurement, document and field record is cross-checked and analysed in RAPP, Help Farm's exclusive AI. Each engine is a view of the same brain, configured by crop, protocol and country.", "p", "lead")}
    <div class="tablewrap"><table class="hft"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>
  </div>
</section>
<section class="soft">
  <div class="wrap">
    <div class="head">{pg.t("À frente com o RAPP", "Por delante con el RAPP", "Ahead with RAPP", "span", "eyebrow")}{pg.t("O sistema não só avisa: ele age, simula e comprova.", "El sistema no solo avisa: actúa, simula y comprueba.", "The system does not just warn: it acts, simulates and proves.", "h2")}</div>
    <div class="g g3">
      {card(pg, ("Agentes RAPP", "Assistentes que abrem a ordem de serviço, ajustam a irrigação e cobram a pendência da auditoria. Falam com a equipe por WhatsApp e voz. A fazenda define o que a IA faz sozinha, o que prepara para confirmação e o que só uma pessoa decide."), ("Agentes RAPP", "Asistentes que abren la orden de servicio, ajustan el riego y reclaman el pendiente de la auditoría. Hablan con el equipo por WhatsApp y voz. El establecimiento define qué hace la IA sola, qué prepara para confirmación y qué decide solo una persona."), ("RAPP Agents", "Assistants that open the work order, adjust irrigation and chase the audit item. They talk to the team over WhatsApp and voice. The farm sets what the AI does alone, what it prepares for confirmation and what only a person decides."))}
      {card(pg, ("Gêmeo digital da fazenda", "Antes de decidir, simule: plantar mais cedo, mudar a lâmina de água, trocar a cultivar. O gêmeo usa a assinatura real de cada talhão e mostra produtividade, água, energia e custo de cada cenário."), ("Gemelo digital del establecimiento", "Antes de decidir, simule: sembrar antes, cambiar la lámina de agua, cambiar el cultivar. El gemelo usa la firma real de cada lote y muestra rendimiento, agua, energía y costo de cada escenario."), ("Digital twin of the farm", "Before deciding, simulate: plant earlier, change the water depth, switch variety. The twin uses each field's real signature and shows yield, water, energy and cost for every scenario."))}
      {card(pg, ("Passaporte da Fazenda", "Um pacote único de dados verificados: conformidade, origem, água, carbono e desempenho. A fazenda escolhe o que o banco, a seguradora, a trading e a certificadora veem, e até quando.", ), ("Pasaporte del Establecimiento", "Un paquete único de datos verificados: cumplimiento, origen, agua, carbono y desempeño. El establecimiento elige qué ven el banco, la aseguradora, el comprador y la certificadora, y hasta cuándo."), ("Farm Passport", "A single package of verified data: compliance, origin, water, carbon and performance. The farm chooses what the bank, insurer, trader and certifier see, and until when."))}
    </div>
    {pg.t("O selo de origem ouro, prata e bronze passa a ser calculado pelo Passaporte, com dados verificados.", "El sello de origen oro, plata y bronce pasa a calcularse por el Pasaporte, con datos verificados.", "The gold, silver and bronze origin seal is calculated from the Passport, on verified data.", "p", "note")}
  </div>
</section>
<section class="dark">
  <div class="wrap">
    <div class="head">{pg.t("Qualquer cultura", "Cualquier cultivo", "Any crop", "span", "eyebrow")}{pg.t("Uma fazenda com várias culturas usa um só sistema.", "Un establecimiento con varios cultivos usa un solo sistema.", "A farm with several crops uses a single system.", "h2")}</div>
    <div class="g g4 steps">
      <div class="step">{pg.t("Grãos e fibras", "Granos y fibras", "Grains and fibres", "h3")}{pg.t("Soja, milho, algodão e arroz irrigado: origem do lote, água na outorga, algodoeira e fardos rastreados.", "Soja, maíz, algodón y arroz bajo riego: origen de la partida, agua dentro de la concesión, desmotadora y fardos rastreados.", "Soy, maize, cotton and irrigated rice: lot origin, water within the licence, gin and traced bales.", "p")}</div>
      <div class="step">{pg.t("Café e cana", "Café y caña", "Coffee and sugarcane", "h3")}{pg.t("Secagem, armazenagem e moagem acompanhadas pelo Motor de Ativos; origem e protocolos de sustentabilidade no mesmo lugar.", "Secado, almacenamiento y molienda seguidos por el Motor de Activos; origen y protocolos de sostenibilidad en el mismo lugar.", "Drying, storage and milling followed by the Asset Engine; origin and sustainability protocols in one place.", "p")}</div>
      <div class="step">{pg.t("Frutas e hortaliças", "Frutas y hortalizas", "Fruit and vegetables", "h3")}{pg.t("Boas práticas para exportação, embalagem e cadeia fria, com o lote ligado ao talhão.", "Buenas prácticas para exportación, empaque y cadena de frío, con la partida vinculada al lote.", "Good practice for export, packing and cold chain, with the lot tied to the field.", "p")}</div>
      <div class="step">{pg.t("Pecuária e florestas", "Ganadería y forestación", "Livestock and forestry", "h3")}{pg.t("Identificação individual, saúde do rebanho e origem comprovada de gado, madeira, cacau e borracha.", "Identificación individual, salud del rodeo y origen comprobado de ganado, madera, cacao y caucho.", "Individual identification, herd health and proven origin for cattle, timber, cocoa and rubber.", "p")}</div>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="head">{pg.t("Gestão do dia a dia", "Gestión del día a día", "Day-to-day management", "span", "eyebrow")}{pg.t("O que o mercado já oferece, com a causa de cada desvio.", "Lo que el mercado ya ofrece, con la causa de cada desvío.", "What the market already offers, plus the cause of every deviation.", "h2")}</div>
    {feats(pg, [
        (("Planejamento de safra e custo por talhão", "orçado e realizado, com a explicação do RAPP ao lado do número"), ("Planificación de zafra y costo por lote", "presupuestado y realizado, con la explicación del RAPP junto al número"), ("Season planning and cost per field", "budget and actual, with RAPP's explanation next to the number")),
        (("Caderno de campo, receituário e estoque", "pronto para auditoria, sem digitar duas vezes"), ("Cuaderno de campo, recetario y stock", "listo para auditoría, sin cargar dos veces"), ("Field log, prescriptions and stock", "audit-ready, with no double entry")),
        (("Frota e operações", "o que cada máquina fez, onde e em quanto tempo"), ("Flota y operaciones", "qué hizo cada máquina, dónde y en cuánto tiempo"), ("Fleet and operations", "what each machine did, where and how long it took")),
        (("Mapas e zonas de manejo", "vigor por satélite e drone, com aplicação em taxa variável"), ("Mapas y zonas de manejo", "vigor por satélite y dron, con aplicación en dosis variable"), ("Maps and management zones", "vigour from satellite and drone, with variable-rate application")),
        (("Ligação com o sistema de gestão da fazenda", "notas, estoque e centros de custo vêm do sistema que a fazenda já usa"), ("Conexión con el sistema de gestión", "comprobantes, stock y centros de costo vienen del sistema que el establecimiento ya usa"), ("Link to the farm's management system", "invoices, stock and cost centres come from the system the farm already uses")),
    ])}
    {pg.t("O Help Farm não certifica: prepara a fazenda para a auditoria da certificadora. Plataforma em desenvolvimento; as funções desta página entram por etapas e as datas são previsões.", "Help Farm no certifica: prepara el establecimiento para la auditoría de la certificadora. Plataforma en desarrollo; las funciones de esta página entran por etapas y las fechas son previsiones.", "Help Farm does not certify: it prepares the farm for the certifier's audit. Platform in development; the features on this page arrive in stages and dates are forecasts.", "p", "note")}
  </div>
</section>
'''
    shell(pg, "plataforma.html", title, body, "Motores do RAPP, Agentes, gêmeo digital e Passaporte da Fazenda: uma plataforma para qualquer cultura.")
