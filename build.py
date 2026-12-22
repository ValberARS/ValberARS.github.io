"""Generates the static site (index.html + projects/*.html). Edit the data below, then run: python build.py"""
from html import escape as e
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).parent
URL = "https://valberars.github.io/"

P = [
 dict(n="01", slug="one-governed-number", area="End to end", title="One governed number, from data to Teams",
  lead="An on-premises SQL Server, Dataverse apps, Power BI, Teams approvals and an AI agent, all reading the same numbers.",
  stack=["Microsoft Fabric", "Power BI", "Power Apps", "Power Automate", "Copilot Studio"],
  problem="The dashboard says one thing, the approval email another, and a chatbot guesses a third. This project shows how to give every tool the same governed source.",
  built=["A medallion lakehouse on Microsoft Fabric, loaded by a metadata-driven framework through the on-premises data gateway, with Dataverse tables joined through Link to Fabric.",
   "Three Direct Lake semantic models that feed the Power BI reports, a Fabric App, a Power Apps request form and the approval flow.",
   "A Copilot Studio agent in Teams that answers sales questions by running curated DAX on the Power BI model."],
  facts=[("7/7", "Gold totals equal to the source"), ("12/12", "deploy gates where DAX equals SQL"), ("$4,739,822", "available budget, the same in the app and in Power BI")],
  shots=[("02", "The app shows $4,739,822 available for the cost center before the request is submitted."), ("04", "Power BI shows the same $4,739,822 for cost center CC-110."), ("03", "The Teams approval card carries its own budget snapshot."), ("05", "The Copilot Studio agent answers with the dashboard number.")], cover="04"),
 dict(n="02", slug="fabric-medallion-lakehouse", area="Data engineering", title="Metadata-driven medallion lakehouse on Fabric",
  lead="75 tables and about 6 million rows, loaded by one generic pipeline and reconciled to the source.",
  stack=["Microsoft Fabric", "Spark SQL", "Python", "SQL Server", "On-premises gateway"],
  problem="Two on-premises databases had to reach Microsoft Fabric without a hand-built pipeline per table, without write access to the source, and with proof that every layer still matches it.",
  built=["One control table declares every target: source query, connection, keys, load wave and weight. A new source table is a new row, not a new pipeline.",
   "A notebook runs each wave in parallel, heaviest tables first, and logs every load.",
   "Silver and Gold are versioned Spark SQL files, one per entity. Gold is a Kimball star schema with stable hashed keys and unknown members.",
   "Credential hashes and technical logs are catalogued but never loaded."],
  facts=[("75/75", "Bronze tables equal to the source"), ("0", "orphan keys in Silver"), ("123", "metadata rows drive every load")],
  shots=[("02", "Architecture view generated from the versioned repository."), ("03", "One metadata table drives every load, wave by wave."), ("04", "Every layer reconciled to the source with zero difference."), ("05", "Source catalogue: 79 tables across seven domains.")], cover="02"),
 dict(n="04", slug="power-bi-tested-against-sql", area="Power BI", title="Power BI semantic models tested against SQL",
  lead="Three Direct Lake models and their reports, built as code and checked on every deploy.",
  stack=["Power BI", "DAX", "Direct Lake", "TMDL", "PBIR"],
  problem="A report loses trust when someone changes a measure and nobody notices it no longer matches the database. Here the check happens before each release.",
  built=["Semantic models defined as code, with business names, descriptions, formats and hidden keys.",
   "Generated reports with KPIs, a dynamic DAX message per page and actual vs previous year, compared like for like when the year is partial.",
   "A deploy gate: every measure must evaluate, and DAX totals by year and territory must equal SQL on the Gold layer."],
  facts=[("81", "DAX measures in 3 models"), ("12/12", "deploy gates passed"), ("74/74", "binding checks across reports, apps and flows")],
  shots=[("02", "Sales overview: actual vs previous year, like for like."), ("03", "Budget vs actual by cost center and fiscal year."), ("04", "Purchase requests and vendors on the same model."), ("05", "Gold columns mapped to business names in each model.")], cover="02"),
 dict(n="08", slug="ibcs-month-end-close", area="Finance", title="IBCS month-end close pack in Power BI",
  lead="A five-page closing report for a CFO office, with every variance coloured by its business impact.",
  stack=["Power BI", "DAX", "IBCS 2.0", "Financial reporting"],
  problem="Closing reports often mix colours and notations until actual, plan and forecast look alike. The IBCS standard gives each one a fixed visual meaning.",
  built=["Five pages: cover, overview, P&L, full-year forecast and branches.",
   "Actual, previous year, plan and forecast told apart by notation, with variances on the chart labels.",
   "P&L measures with presentation sign, cumulative subtotals and SVG variance pins, using native visuals only.",
   "Automated layout, reconciliation and IBCS checks."],
  facts=[("5", "pages, from cover to branches"), ("4", "scenarios: actual, previous year, plan, forecast"), ("100%", "native Power BI visuals")],
  shots=[("02", "Gross profit for the month and the year, with a previous year to actual bridge."), ("03", "Income statement vs previous year and plan, with a calculation waterfall."), ("04", "Any P&L line by month, actual and forecast vs plan."), ("05", "Branches on a shared scale, with a variance ranking."), ("01", "Cover with month selector and clickable page cards.")], cover="02",
  note="Company and data are fictitious."),
 dict(n="07", slug="copilot-studio-sales-agent", area="AI agent", title="A Teams agent that answers with dashboard numbers",
  lead="A Copilot Studio agent that runs curated DAX instead of estimating.",
  stack=["Copilot Studio", "Teams", "Power Automate", "Power BI", "DAX"],
  problem="Most chat assistants answer from documents and estimate the figures. A sales manager needs the same number the dashboard shows.",
  built=["Strict instructions: numbers come only from tools, never from memory.",
   "Two agent flows run fixed DAX templates on the Power BI model, one for KPIs and one for ranked breakdowns. User text only enters as escaped string literals.",
   "A metric glossary generated from the model, a dashboard FAQ and a sample policy give cited answers.",
   "Email summaries are sent only after the user confirms."],
  facts=[("13/13", "DAX templates checked against SQL"), ("$43.6M", "2013 net sales, the same as the dashboard"), ("2", "query tools, no estimating")],
  shots=[("02", "The agent answers 2013 net sales: $43.6M, up 30.1%."), ("03", "The same $43.6M and +30.1% in the Power BI report."), ("04", "The agent flow returns the exact total from the model."), ("05", "Country growth in the Fabric App matches the agent.")], cover="02"),
 dict(n="03", slug="fabric-sales-app", area="Fabric App", title="A sales app that matches the Power BI report",
  lead="Commercial Sales Pulse, a React app on Fabric that reads the semantic model directly.",
  stack=["Fabric Apps", "React", "TypeScript", "DAX"],
  problem="An app gives more freedom than a report page, but it usually brings a second copy of the data and, sooner or later, different numbers.",
  built=["Every chart is a DAX query that reuses the model's own measures, through a read-only delegated connector.",
   "Four pages share one selection of year, territory, category and country that cross-filters every visual.",
   "Insights written from the query results, a map by city, an ABC curve and a price, volume and mix bridge."],
  facts=[("4", "pages sharing one selection"), ("0", "copies of the data, 0 secrets in the code"), ("$43,622,479", "2013 net sales, equal to SQL")],
  shots=[("02", "Overview with KPIs and insights written from the data."), ("03", "Sales by city, linked to the country selection."), ("04", "ABC curve and classes for the selected year."), ("05", "Price, volume and mix bridge from $33.5M to $43.6M.")], cover="03"),
 dict(n="05", slug="power-apps-purchase-requests", area="Power Apps", title="Purchase requests with a live budget check",
  lead="Requesters see what is left in the budget, and who must approve, before they submit.",
  stack=["Power Apps", "Dataverse", "Power BI", "React"],
  problem="When requesters cannot see the remaining budget, approvers spend time on requests that should never have been sent, and finance learns about overruns too late.",
  built=["A Power Apps code app on Dataverse with cost centers, budgets and numbered purchase requests.",
   "A live panel with budget, actual spend, commitments and what is left after the request. Actual spend comes from Power BI with the same DAX the approval flow uses.",
   "A preview of the approval route by amount, plus drafts and a list with every decision."],
  facts=[("Same DAX", "in the app and in the approval flow"), ("3", "approval levels previewed before submitting"), ("3", "Dataverse tables")],
  shots=[("02", "New request with the live budget panel."), ("03", "Route preview: a $75,000 request goes up to the CFO."), ("04", "My requests: status, budget check and decisions.")], cover="02"),
 dict(n="06", slug="power-automate-approvals", area="Power Automate", title="Tiered Teams approvals with budget checks",
  lead="A flow that checks the budget on its own and routes each request to the right approvers.",
  stack=["Power Automate", "Teams", "Adaptive Cards", "Dataverse", "Power BI"],
  problem="Approvals by email have no consistent rules: small requests wait for senior approvers, large ones skip them, and nobody checks the budget at that moment.",
  built=["The flow repeats the budget check independently of the app and saves a snapshot on the request.",
   "Sequential Teams cards: the cost center owner up to $5,000, the finance director up to $50,000, and the CFO above that or whenever the request is over budget.",
   "Limits and approvers live in environment variables, so they change without editing the flow.",
   "The first rejection ends the chain, and the requester is notified."],
  facts=[("3", "approval tiers by amount"), ("4/4", "test scenarios ended as expected"), ("1", "rejection ends the chain")],
  shots=[("02", "Run view: budget, commitments and actual spend read in parallel."), ("03", "Snapshot saved, approval chain, requester notified."), ("05", "The approval card in Teams."), ("04", "An over-budget request stopped before reaching the CFO.")], cover="04"),
]

GH = "https://github.com/ValberARS/"
PLATFORM = GH + "fabric-medallion-platform"
CODE = {"01": PLATFORM, "02": PLATFORM + "/tree/main/framework", "03": PLATFORM + "/tree/main/apps/commercial-sales-app",
        "04": PLATFORM + "/tree/main/framework/bi_factory", "05": PLATFORM + "/tree/main/power-platform/purchase-requests/app",
        "06": PLATFORM + "/tree/main/power-platform/purchase-requests", "07": PLATFORM + "/tree/main/power-platform/sales-insights-agent",
        "08": GH + "power-bi-ibcs-month-end-close"}

# second link, for projects that also have a standalone repository
EXTRA = {"04": (GH + "power-bi-dax-equals-sql", "Use the DAX and SQL checker")}


def extra(p):
    return '<a class="link" href="%s">%s</a>' % EXTRA[p["n"]] if p["n"] in EXTRA else ""


def img(p, k, eager=False, base="", alt=""):
    f = f"img/{p['n']}-{k}.webp"
    w, h = Image.open(ROOT / f).size
    return f'<img src="{base}{f}" width="{w}" height="{h}" alt="{e(alt)}"' + ("" if eager else ' loading="lazy"') + ">"

def page(title, desc, body, path, base="", cls=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{URL}{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{URL}{path}">
<meta property="og:image" content="{URL}assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{base}assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600;700;800&display=swap">
<link rel="stylesheet" href="{base}assets/style.css">
</head>
<body{cls and f' class="{cls}"'}>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><a class="brand" href="{base or './'}">Valber Subtil</a>
<nav aria-label="Main"><a href="{base or './'}#projects">Projects</a><a href="{base or './'}#about">About</a><a href="https://github.com/ValberARS">GitHub</a></nav></header>
<main id="main">
{body}
</main>
<footer><p>Valber Subtil, Data Architect and Senior Power BI Architect</p>
<p><a href="https://github.com/ValberARS">GitHub</a></p></footer>
</body>
</html>
"""

def tags(p): return '<ul class="tags">' + "".join(f"<li>{e(s)}</li>" for s in p["stack"]) + "</ul>"

def card(p, big=False):
    return f"""<article class="card{' big' if big else ''}"><a href="projects/{p['slug']}.html">
<div class="shot">{img(p, p['cover'])}</div>
<div class="txt"><p class="area">{e(p['area'])}</p><h3>{e(p['title'])}</h3><p>{e(p['lead'])}</p>{tags(p)}</div></a></article>"""

match = [("SQL Server", "the source"), ("Power BI", "the report"), ("Fabric App", "the sales app"), ("Copilot Studio", "the agent's query")]
home = f"""<section class="hero"><div class="wrap">
<div class="hi"><h1>Hi, I'm Valber.<br>I make sure your numbers match.</h1>
<p class="lead">I came to data from accounting, so I don't trust a dashboard until it reconciles with the source. I design Power BI, Microsoft Fabric, Power Platform and AI solutions that all give the same answer.</p>
<p class="cta"><a class="btn" href="#projects">See my projects</a><a class="link" href="https://github.com/ValberARS">See the code on GitHub</a></p></div>
<img class="me" src="assets/valber.webp" width="1000" height="1381" alt="Valber Subtil, arms crossed, wearing a black T-shirt" fetchpriority="high">
</div></section>
<section class="match"><div class="wrap"><h2>One sales figure, read in four places</h2>
<dl>{''.join(f'<div><dd>$43,622,479</dd><dt>{a}<span>{b}</span></dt></div>' for a, b in match)}</dl>
<p>2013 net sales in my end-to-end project. <a href="projects/{P[0]['slug']}.html">See how I built it</a></p></div></section>
<section id="projects" class="wrap projects"><h2>What I have been building</h2>
<p class="intro">Working solutions I built and tested on Microsoft sample databases or fictitious data, so everything here can be shown in full. No client data is used.</p>
<div class="grid">{card(P[0], True)}{''.join(card(p) for p in P[1:])}</div></section>
<section id="about" class="about"><div class="wrap"><div><h2>Accounting first, then data</h2>
<p>My degree is in Accounting, from Universidade de Caxias do Sul in the south of Brazil. It taught me to ask where a number comes from before asking how to chart it. I started with Power BI in 2015 and later added an MBA in Digital Transformation and Leadership.</p>
<p>Teaching is a big part of my path: I have trained more than 1,000 professionals. I have also led more than 50 projects and cross-functional teams, including work as CTO and Head of Data.</p>
<p>Today I am based in Florianópolis, Brazil, and work as an independent consultant at Start BIAI.</p></div>
<div><h2>How I work</h2><ol class="how"><li><strong>Start from the business question.</strong> The technology comes after we agree on what the number means.</li>
<li><strong>Reconcile before you see it.</strong> I compare each layer with the source and keep the evidence next to the code.</li>
<li><strong>Define it once.</strong> Reports, apps, approvals and agents read the same measure, so nobody has to argue about which one is right.</li></ol>
<p class="up">On Upwork I am Top Rated Plus with a 100% Job Success Score.</p></div>
</div></section>"""
(ROOT / "index.html").write_text(page("Valber Subtil, Power BI and Microsoft Fabric portfolio",
    "Portfolio of Valber Subtil, data architect: Power BI, Microsoft Fabric, Power Platform and Copilot Studio projects where every number matches the source.", home, "", cls="home"), encoding="utf-8", newline="\n")

(ROOT / "projects").mkdir(exist_ok=True)
for i, p in enumerate(P):
    nx = P[(i + 1) % len(P)]
    body = f"""<section class="phead"><div class="wrap"><p class="area">{e(p['area'])}</p><h1>{e(p['title'])}</h1><p class="lead">{e(p['lead'])}</p>{tags(p)}<p class="cta"><a class="btn" href="{CODE[p['n']]}">See the code on GitHub</a>{extra(p)}</p></div></section>
<div class="wrap"><dl class="facts row">{''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in p['facts'])}</dl>
<div class="story"><section><h2>The problem</h2><p>{e(p['problem'])}</p></section>
<section><h2>What I built</h2><ul>{''.join(f'<li>{e(b)}</li>' for b in p['built'])}</ul></section></div>
<section class="gallery"><h2>On screen</h2>{''.join(f'<figure><a href="../img/{p["n"]}-{k}.webp" aria-label="Open full size: {e(c)}">{img(p, k, j == 0, "../", c)}</a><figcaption>{e(c)}</figcaption></figure>' for j, (k, c) in enumerate(p['shots']))}</section>
<p class="note">{e(p.get('note', 'Built on Microsoft sample databases. Names of people were blurred in the screenshots.'))}</p></div>
<a class="next" href="{nx['slug']}.html"><span class="wrap"><span>Next project</span><strong>{e(nx['title'])}</strong></span></a>"""
    path = f"projects/{p['slug']}.html"
    (ROOT / path).write_text(page(f"{p['title']} | Valber Subtil", p["lead"], body, path, "../"), encoding="utf-8", newline="\n")

(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"<url><loc>{URL}{x}</loc></url>\n" for x in [""] + [f"projects/{p['slug']}.html" for p in P]) + "</urlset>\n", encoding="utf-8", newline="\n")
used = {f"{p['n']}-{k}.webp" for p in P for k in [p["cover"], *(s[0] for s in p["shots"])]}
print("unused images:", sorted(f.name for f in (ROOT / "img").glob("*.webp") if f.name not in used))
