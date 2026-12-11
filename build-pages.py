#!/usr/bin/env python3
"""Generate Yantrific service and industry pages from the data below.
Run from the repo root:  python3 build-pages.py
Edit copy here, not in the generated HTML files."""
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).parent / "site"

SERVICES = [
    dict(slug="ai-strategy-roadmapping", n="01", t1="AI Strategy &", t2="Roadmapping.", short="AI Strategy & Roadmapping",
         sub="Turn ambiguity into a funded, phased plan. We help leadership teams identify where AI actually moves the needle, then build the roadmap to get there.",
         caps=[("AI Opportunity Audit", "Map your data, workflows, and competitive landscape to find the highest-impact AI use cases across your organisation."),
               ("Build-vs-Buy Analysis", "Evaluate whether to build custom models, fine-tune open-source, or buy SaaS. We lay out total cost, timeline, and risk for each path."),
               ("Use-Case Prioritisation", "Score each opportunity by business impact, technical feasibility, and implementation effort. You get a ranked, board-ready backlog."),
               ("KPI-Backed Roadmap", "Every initiative has a clear success metric, budget estimate, and ownership plan. No vague promises, no unfunded mandates.")],
         outs=["Board-ready presentation with prioritised AI opportunities and investment cases",
               "Phased implementation roadmap with resource and budget estimates",
               "Clear build-vs-buy recommendations with risk analysis for each use case"]),
    dict(slug="custom-ai-genai-development", n="02", t1="Custom AI &", t2="GenAI Development.", short="Custom AI & GenAI",
         sub="Purpose-built models fine-tuned on your data, deployed in your environment. From fine-tuned LLMs to computer vision pipelines that ship.",
         caps=[("Fine-Tuned LLMs", "Customise open-source models (Llama, Mistral, Qwen) on your domain data. Better accuracy, lower cost, full data control."),
               ("Retrieval-Augmented Generation", "Ground LLM outputs in your documents, databases, and APIs. Eliminate hallucinations and cite every source."),
               ("Computer Vision", "Object detection, document digitisation, and visual inspection models for manufacturing, healthcare, and logistics."),
               ("Predictive Models", "Time-series forecasting, anomaly detection, and recommendation engines powered by your historical data.")],
         outs=["Custom AI models achieving >90% accuracy on your domain-specific tasks",
               "Fully documented API with monitoring, logging, and version control",
               "Deployment to your cloud (AWS, GCP, Azure) or on-premise infrastructure"]),
    dict(slug="agentic-systems", n="03", t1="Agentic", t2="Systems.", short="Agentic Systems",
         sub="Autonomous, bounded AI agents that execute real workflows. Designed for production, with human oversight built into every step.",
         caps=[("Workflow Agents", "Agents that plan, execute and verify multi-step business processes: lead enrichment, claims processing, compliance checks."),
               ("Human-in-the-Loop", "Every agent has guardrails, escalation paths and approval gates. Humans stay in control where it matters."),
               ("Tool Use & Integration", "Agents call your APIs, query databases, send emails and update your CRM. They work inside your existing stack."),
               ("Observability & Monitoring", "Every agent action is logged and auditable. Dashboards for cost, latency, success rate and error analysis.")],
         stats=[("70", "%+", "of routine workflow steps handled by agents without human intervention."),
                ("100", "%", "of agent decisions in a full audit trail, with review checkpoints."),
                (None, "↓", "Measurable reduction in processing time and operational error rates.")]),
    dict(slug="data-ai-infrastructure", n="04", t1="Data & AI", t2="Infrastructure.", short="Data & AI Infrastructure",
         sub="The data layer your AI deserves. Pipelines, vector stores, and MLOps so your models run reliably and cost-efficiently at scale.",
         caps=[("Data Pipelines", "Batch and streaming pipelines that clean, transform, and serve data to models. Built with Airflow, dbt, Kafka, or your stack."),
               ("Vector Databases", "Milvus, Pinecone, Qdrant, or Weaviate. Semantic search and retrieval infrastructure for RAG and similarity search."),
               ("MLOps & LLMOps", "Model registry, experiment tracking, A/B testing, and automated retraining. CI/CD for machine learning."),
               ("Monitoring & Observability", "Drift detection, performance dashboards, cost tracking, and alerting for every model in production.")],
         outs=["Production-grade data infrastructure purpose-built for AI workloads",
               "Automated model retraining and deployment pipeline with zero-downtime updates",
               "Real-time monitoring with drift detection and cost optimisation dashboards"]),
    dict(slug="responsible-ai-governance", n="05", t1="Responsible AI &", t2="Governance.", short="Responsible AI & Governance",
         sub="Ship AI with confidence. We build governance frameworks, audit models, and ensure regulatory alignment from day one.",
         caps=[("Model Evaluation", "Bias audits, robustness testing, fairness metrics, and performance benchmarking across demographic groups."),
               ("Explainability", "SHAP, LIME, and custom interpretability layers so stakeholders understand every model decision."),
               ("Regulatory Alignment", "GDPR, EU AI Act, and emerging Nepal/India data protection frameworks built into your AI pipeline from the start."),
               ("Governance Frameworks", "Policies, review boards, documentation standards, and incident response playbooks for AI operations.")],
         outs=["Model cards and bias audit reports for every model in production",
               "Governance playbook aligned with relevant regulatory requirements",
               "Explainability layer integrated into production systems for stakeholder trust"]),
    dict(slug="ai-enablement-operations", n="06", t1="AI Enablement &", t2="Operations.", short="AI Enablement & Operations",
         sub="Build your team's AI capability from the inside. Training, CoE setup, and ongoing support so you own the future.",
         caps=[("Team Training", "Structured upskilling programs: prompt engineering, RAG patterns, MLOps, and responsible AI. Tailored to your team's level."),
               ("Centre of Excellence", "Design and launch your internal AI CoE: operating model, toolchain, hiring profiles, and governance structure."),
               ("Production Support", "Monitoring, retraining, incident response, and performance optimisation for deployed AI systems."),
               ("Knowledge Transfer", "Documentation, runbooks, and pair-programming sessions so your team can operate independently after handover.")],
         outs=["Internal team trained to build, deploy, and maintain AI systems independently",
               "AI Centre of Excellence with defined operating model and governance processes",
               "Complete knowledge transfer with documentation, runbooks, and hands-on training"]),
]

INDUSTRIES = [
    dict(slug="financial-services", name="Financial Services", t1="Financial", t2="Services.",
         sub="AI for underwriting, fraud, compliance, and customer experience in banking, insurance, and fintech.",
         chal=["Legacy systems with fragmented data trapped across silos", "Increasing regulatory pressure (AML, KYC, Basel, IFRS)",
               "Rising fraud sophistication requiring real-time detection", "Customer expectations for instant, personalised service at scale"],
         help=[("Underwriting Assistants", "AI agents that gather, validate, and analyse risk data from multiple sources. Reduce manual underwriting effort by 60% or more."),
               ("Fraud Detection", "Real-time anomaly detection on transaction streams. Machine learning models that catch more fraud while reducing false positives."),
               ("Document Intelligence", "Automated processing of KYC documents, loan applications, and insurance claims. Extract, validate, and route in minutes instead of days."),
               ("Regulatory Compliance", "Monitoring agents that track regulatory changes and flag non-compliance in operations. Built-in audit trails for every decision.")],
         cases=[("Loan Processing Automation", "A Nepal-based lender reduced loan processing time from 5 days to 4 hours using document intelligence and underwriting agents, without adding headcount."),
                ("Claims Triage", "An insurance provider automated 80% of claims triage with a computer vision and NLP pipeline, cutting settlement times from weeks to days.")]),
    dict(slug="healthcare-pharma", name="Healthcare & Pharma", t1="Healthcare &", t2="Pharma.",
         sub="Clinical AI, medical documentation, and compliant deployments for hospitals, clinics, and life sciences organisations.",
         chal=["Clinician burnout from excessive documentation burden", "Fragmented patient data across unconnected health systems",
               "Strict regulatory requirements (HIPAA, data localisation, privacy)", "Need for accurate, fast medical summarisation and triage at scale"],
         help=[("Clinical Documentation", "Voice-to-text, automated summarisation, and structured note generation from consultations. Cut documentation time by 40%."),
               ("Patient Triage", "AI triage agents that assess symptom data and route patients to appropriate care levels based on urgency and specialty."),
               ("Medical Research", "Literature search, clinical trial matching, and evidence synthesis using RAG systems grounded in peer-reviewed sources."),
               ("Compliant AI Deployment", "Private, on-premise models that never expose patient data. Full audit logging and regulatory documentation included.")],
         cases=[("Clinical Documentation", "A hospital chain reduced clinician documentation time by 40% using our voice-to-notes AI, freeing 2+ hours per physician per day."),
                ("Diagnostics Automation", "A diagnostics lab automated report generation and anomaly flagging across 10,000+ daily reports with near-zero error rate.")]),
    dict(slug="manufacturing-logistics", name="Manufacturing & Logistics", t1="Manufacturing &", t2="Logistics.",
         sub="Predictive maintenance, supply chain optimisation, and quality control powered by AI for industrial operations.",
         chal=["Unplanned downtime costing millions in lost production output", "Complex, multi-tier supply chains with limited end-to-end visibility",
               "Quality control bottlenecks with slow, error-prone manual inspection", "Rising fuel and logistics costs squeezing already thin margins"],
         help=[("Predictive Maintenance", "Sensor data analysis to predict equipment failures before they happen. Reduce unplanned downtime by 50% and extend asset life."),
               ("Demand Forecasting", "ML models that predict demand across SKUs, seasons, and regions. Optimise inventory levels and reduce stockouts and overstock."),
               ("Routing Optimisation", "Real-time route planning accounting for traffic, weather, fuel costs, and delivery windows. Cut fuel costs by 15-20%."),
               ("Quality Control", "Computer vision inspection of products on assembly lines. Detect surface defects, dimensional errors, and assembly issues with >99% accuracy.")],
         cases=[("Route Optimisation", "A logistics company cut fuel costs by 18% and improved on-time delivery by 22% using our AI-driven route optimisation system."),
                ("Predictive Maintenance", "A manufacturer reduced unplanned downtime by 55% with predictive maintenance deployed across 200+ production machines.")]),
    dict(slug="retail-ecommerce", name="Retail & E-Commerce", t1="Retail &", t2="E-Commerce.",
         sub="Personalisation, catalogue intelligence, and AI shopping assistants that drive revenue and reduce operational costs.",
         chal=["Low conversion rates from generic, one-size-fits-all shopping experiences", "Manual catalogue management becoming impossible at scale",
               "High return rates from poor product information and fitment data", "Customer support teams overwhelmed by repetitive, high-volume inquiries"],
         help=[("Personalisation Engines", "Real-time product recommendations based on browsing behaviour, purchase history, and lookalike customer segments."),
               ("Catalogue Enrichment", "AI that auto-tags, categorises, and enriches product listings with attributes, descriptions, and SEO metadata."),
               ("AI Shopping Assistants", "Conversational agents that help customers find products, answer questions, compare options, and complete purchases."),
               ("Support Automation", "AI agents that handle returns, order status inquiries, and FAQ responses autonomously. Route only complex cases to humans.")],
         cases=[("Conversion Optimisation", "An e-commerce platform increased conversion by 32% and average order value by 18% using our AI recommendation engine."),
                ("Return Reduction", "A retailer reduced product return rates by 28% with AI-powered attribute enrichment and fitment recommendations.")]),
    dict(slug="legal-compliance", name="Legal & Compliance", t1="Legal &", t2="Compliance.",
         sub="Case law research, contract analysis, and regulatory monitoring powered by LLMs for law firms and corporate legal teams.",
         chal=["Hours wasted manually searching through case law and statutory materials", "High cost and slow turnaround of contract review and due diligence",
               "Rapidly changing regulations requiring constant manual monitoring", "Document-heavy workflows that drag down legal team productivity"],
         help=[("Legal Research", "Semantic search across case law, statutes, and commentary. Find relevant precedents and citations in seconds, not hours."),
               ("Contract Analysis", "AI that extracts clauses, identifies risks, and compares terms across hundreds of contracts simultaneously."),
               ("Compliance Monitoring", "Agents that track regulatory publications and flag changes relevant to your practice area or industry."),
               ("Document Automation", "Generate contracts, petitions, and legal memos from structured templates with AI-powered drafting assistance.")],
         cases=[("Contract Review", "A corporate legal team cut contract review time by 70% using our AI contract analysis pipeline across 500+ vendor agreements.")]),
    dict(slug="education-edtech", name="Education & EdTech", t1="Education &", t2="EdTech.",
         sub="Adaptive learning, assessment automation, and AI-powered educational tools for institutions and learning platforms.",
         chal=["One-size-fits-all curriculum not meeting individual student learning needs", "Teachers spending excessive time on grading and administrative work",
               "Limited ability to provide personalised feedback at scale", "Student engagement and retention challenges in online and hybrid learning"],
         help=[("Adaptive Learning", "AI that adjusts content difficulty, pacing, and learning style based on individual student performance and engagement patterns."),
               ("Assessment Automation", "Auto-grading for written responses, code submissions, and assignments with detailed, constructive feedback."),
               ("Content Generation", "Generate quizzes, lesson plans, study guides, and practice problems automatically from curriculum materials."),
               ("Administrative Workflows", "Automate admissions processing, scheduling, progress tracking, and parent communications end to end.")],
         cases=[("Learning Outcomes", "An EdTech platform improved student course completion rates by 45% using our adaptive learning engine for personalised pacing."),
                ("Grading Automation", "A university automated grading for 15,000+ student assignments per semester, cutting turnaround from 2 weeks to 24 hours.")]),
    dict(slug="tourism-hospitality", name="Tourism & Hospitality", t1="Tourism &", t2="Hospitality.",
         sub="AI concierge, multilingual support, and booking intelligence for hotels, travel companies, and destination marketers.",
         chal=["Multilingual customer service across diverse visitor demographics and languages", "Manual booking management with suboptimal dynamic pricing decisions",
               "Difficulty delivering personalised travel recommendations at scale", "Operational inefficiencies in housekeeping, F&B, and concierge services"],
         help=[("AI Concierge", "24/7 virtual concierge handling bookings, recommendations, local tips, and service requests in multiple languages and dialects."),
               ("Dynamic Pricing", "ML models that optimise room and package pricing based on demand, seasonality, local events, and competitor benchmarks."),
               ("Booking Intelligence", "Predict no-shows, optimise overbooking, and recommend upsells and cross-sells based on guest profiles and history."),
               ("Multilingual Support", "Real-time translation and culturally-aware AI responses for international guests across chat, email, and voice channels.")],
         cases=[("Direct Bookings", "A hotel group increased direct bookings by 25% and reduced OTA commission costs using our AI concierge and dynamic pricing engine."),
                ("Customer Service", "A travel agency automated 70% of customer inquiries with a multilingual AI support agent handling 8 languages simultaneously.")]),
    dict(slug="government-public-sector", name="Government & Public Sector", t1="Government &", t2="Public Sector.",
         sub="Service delivery automation, citizen chatbots, and policy intelligence for public institutions and government agencies.",
         chal=["Slow, manual service delivery with long citizen processing times", "Limited citizen access to information and services outside business hours",
               "Document-heavy administrative processes consuming staff productivity", "Need for transparency, auditability, and strict data security compliance"],
         help=[("Service Automation", "AI workflows for permit processing, license applications, tax filings, and benefit claims. Reduce processing time from weeks to days."),
               ("Citizen Chatbots", "Multilingual chatbots that answer questions, guide applicants through forms, and provide real-time status updates 24/7."),
               ("Document Processing", "Automated classification, extraction, and routing of forms, applications, and official correspondence across departments."),
               ("Policy Analysis", "AI that monitors policy documents, legislative changes, gazettes, and public consultation outcomes for relevant updates.")],
         cases=[("Permit Processing", "A municipal government reduced permit processing time from 45 days to 7 days using AI service automation agents across 12 departments."),
                ("Citizen Services", "A public agency deployed a multilingual citizen chatbot handling 85% of routine inquiries in 3 languages, freeing staff for complex cases.")]),
]

SITE = "https://yantrific.com"
BLURB = "AI strategy, engineering and governance for institutions that can't afford to get it wrong."
GOV_PATH = "/ai-governance-for-banks"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400..800&display=swap" rel="stylesheet">'
LOGO = ('<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1" y="1" width="22" height="22" rx="5" fill="#0b0b0c"/>'
        '<circle cx="12" cy="12" r="3.2" fill="#fff"/></svg>')
NAV = [("Services", "/#services"), ("Industries", "/#industries"), ("Approach", "/#approach"), ("AI Governance", GOV_PATH)]
AR = '<span class="ar">→</span>'


def meta(title, desc, path):
    url = SITE + path
    return f'''<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Yantrific">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITE}/og.png">'''


def header(current=""):
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a>' for t, h in NAV)
    return f'''<!-- HEADER (generated by build-pages.py) -->
<a class="skip" href="#main">Skip to content</a>
<header class="bar">
  <a class="logo" href="/" aria-label="Yantrific home">{LOGO}yantrific</a>
  <nav aria-label="Main">{links}</nav>
  <div class="end">
    <a class="btn" href="#contact">Start a project {AR}</a>
    <button class="burger" id="burger" aria-label="Open menu" aria-expanded="false" aria-controls="mnav"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 9h16M4 15h16"/></svg></button>
  </div>
</header>
<nav class="mnav" id="mnav" data-open="false" aria-label="Mobile">
  {links}
  <a class="btn" href="#contact">Start a project {AR}</a>
</nav>
<!-- /HEADER -->'''


def footer():
    sv = "".join(f'      <li><a href="/services/{x["slug"]}">{e(x["short"])}</a></li>\n' for x in SERVICES)
    ind = "".join(f'      <li><a href="/industries/{x["slug"]}">{e(x["name"])}</a></li>\n' for x in INDUSTRIES)
    return f'''<!-- FOOTER (generated by build-pages.py) -->
<footer class="ftr">
  <div class="ftr-grid">
    <div>
      <a class="logo" href="/">{LOGO}yantrific</a>
      <p>{e(BLURB)}</p>
      <p><a class="ln-link" href="mailto:contact@yantrific.com">contact@yantrific.com</a></p>
    </div>
    <div><h4>Services</h4><ul>
{sv}      <li><a href="{GOV_PATH}">AI Governance for Banks</a></li>
    </ul></div>
    <div><h4>Industries</h4><ul>
{ind}    </ul></div>
    <div><h4>Company</h4><ul>
      <li><a href="/#approach">Approach</a></li>
      <li><a href="/#faq">FAQ</a></li>
      <li><a href="/#contact">Contact</a></li>
    </ul></div>
  </div>
  <div class="ftr-bot"><span>© 2026 Yantrific. All rights reserved.</span><span>Jawlakhel, Lalitpur</span></div>
</footer>
<!-- /FOOTER -->'''


def shell(title, desc, body, mail_subject, path, current=""):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} · Yantrific</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#ffffff">
{meta(f"{title} · Yantrific", desc, path)}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{FONTS}
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/styles.css">
</head>
<body>

{header(current)}

<main id="main">
{body}
  <section class="cta" id="contact">
    <span class="label">Contact</span>
    <h2>Ready to <span>start?</span></h2>
    <p>Tell us about your project. We'll tell you honestly whether we can help and how we'd approach it.</p>
    <div class="acts">
      <a class="btn light" href="mailto:contact@yantrific.com?subject={mail_subject}">Email us {AR}</a>
      <a class="btn ghost-inv" href="/">Back to home</a>
    </div>
  </section>
</main>

{footer()}

<script src="/site.js"></script>
<script>YT.init();</script>
</body>
</html>
'''


def h1(a, b):
    return (f'<h1 aria-label="{e(a)} {e(b)}"><span class="ln" aria-hidden="true"><span>{e(a)}</span></span>'
            f'<span class="ln" aria-hidden="true"><span>{e(b)}</span></span></h1>')


def hero(crumbs, t1, t2, sub, glance_title, glance, second=("See outcomes", "#outcomes"), mark=""):
    trail = '<span>/</span>'.join(f'<a href="{h}">{e(t)}</a>' if h else f'<span>{e(t)}</span>' for t, h in crumbs)
    items = "".join(f"        <li>{e(a)}<span>0{k + 1}</span></li>\n" for k, a in enumerate(glance))
    return f'''  <section class="phero">
    <div>
      <nav class="crumbs label" aria-label="Breadcrumb">{mark}{trail}</nav>
      {h1(t1, t2)}
      <p class="sub">{e(sub)}</p>
      <div class="acts"><a class="btn" href="#contact">Get started {AR}</a><a class="btn ghost" href="{second[1]}">{second[0]}</a></div>
    </div>
    <aside class="glance">
      <span class="label">{glance_title}</span>
      <ol>
{items}      </ol>
    </aside>
  </section>
'''


def head(label, a, b="", sid="", lede=""):
    idattr = f' id="{sid}"' if sid else ""
    muted = f' <span class="muted">{e(b)}</span>' if b else ""
    lp = f'\n        <p class="lede rv">{e(lede)}</p>' if lede else ""
    return f'''
  <section class="sec"{idattr}>
    <div class="sec-head">
      <span class="label rv">{label}</span>
      <div>
        <h2 class="h2 rv">{e(a)}{muted}</h2>{lp}
      </div>
    </div>
'''


def cols(items, cls="c4", tag=None):  # cls: c2, c3 or c4, plus optional "wide"
    """items: list of (key, title, text). Title may be None."""
    out = ""
    for k, (key, t, d) in enumerate(items):
        dl = f' style="--dl:{(k % 4) * .08:.2f}s"' if k % 4 else ""
        title = f"<h3>{e(t)}</h3>" if t else ""
        out += f'      <div class="rv"{dl}><div class="k label"><span>{key}</span><span>{tag or ""}</span></div>{title}<p>{e(d)}</p></div>\n'
    return f'    <div class="cols {cls}">\n{out}    </div>\n'


def related(label, rows):
    body = "".join(f'      <a class="row rv" href="{h}">{mark}<h3>{e(t)}</h3>{AR}</a>\n' for h, mark, t in rows)
    return f'''
  <section class="sec">
    <div class="sec-head"><span class="label rv">{label}</span></div>
    <div class="index compact">
{body}    </div>
  </section>
'''


def spot():
    return f'''<!-- SPOT (generated by build-pages.py) -->
  <section class="sec">
    <a class="spot rv" href="{GOV_PATH}">
      <div><span class="label">For banks and payment firms</span><h2>Ready for NRB's AI guideline? <span>Our three-week sprint gets your board there.</span></h2></div>
      <span class="btn light">See the sprint {AR}</span>
    </a>
  </section>
<!-- /SPOT -->'''


def die(n):
    return f'<span data-die="{int(n)}"></span>'


def service_page(s):
    n = int(s["n"])
    body = hero([("Home", "/"), ("Services", "/#services"), (f"Service {s['n']}", "")], s["t1"], s["t2"], s["sub"],
                "Capabilities", [c[0] for c in s["caps"]], mark=die(n))
    body += head("Capabilities", "What we deliver", "under this engagement.")
    body += cols([(f"0{k + 1}", t, d) for k, (t, d) in enumerate(s["caps"])])
    body += "  </section>\n"
    body += head("Outcomes", "What you can expect", "by handover.", "outcomes")
    if "stats" in s:
        cells = ""
        for k, (to, suf, txt) in enumerate(s["stats"]):
            dl = f' style="--dl:{k * .08:.2f}s"' if k else ""
            cells += f'      <div class="rv"{dl}><div class="k label"><span>0{k + 1}</span><span></span></div><div class="num">{e((to or "") + suf)}</div><p>{e(txt)}</p></div>\n'
        body += f'    <div class="cols c3">\n{cells}    </div>\n'
    else:
        body += cols([(f"0{k + 1}", None, t) for k, t in enumerate(s["outs"])], "c3 wide")
    body += "  </section>\n"
    others = [x for x in SERVICES if x is not s][:3]
    body += related("Related services", [(f"/services/{x['slug']}", die(x["n"]), x["short"]) for x in others])
    return shell(s["short"], s["sub"], body,
                 s["short"].replace("&", "and").replace(" ", "%20"), f"/services/{s['slug']}")


def industry_page(i, idx):
    body = hero([("Home", "/"), ("Industries", "/#industries"), (i["name"], "")], i["t1"], i["t2"], i["sub"],
                "Where AI helps", [h[0] for h in i["help"]])
    body += head("The challenges", f"What makes {i['name']}", "hard.")
    body += cols([(f"0{k + 1}", None, c) for k, c in enumerate(i["chal"])], "c4 wide")
    body += "  </section>\n"
    body += head("How we help", f"AI for {i['name']}.")
    body += cols([(f"0{k + 1}", t, d) for k, (t, d) in enumerate(i["help"])])
    body += "  </section>\n"
    body += head("Results", "Outcomes from", "real engagements.", "outcomes")
    cases = "".join(
        f'      <div class="rv"{f" style=\"--dl:{k * .08:.2f}s\"" if k else ""}><span class="k label">Case 0{k + 1}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>\n'
        for k, (t, d) in enumerate(i["cases"]))
    body += f'    <div class="cases">\n{cases}    </div>\n  </section>\n'
    others = [INDUSTRIES[(idx + k) % len(INDUSTRIES)] for k in (1, 2, 3)]
    body += related("Other industries", [(f"/industries/{x['slug']}", f'<span class="n">0{INDUSTRIES.index(x) + 1}</span>', x["name"]) for x in others])
    return shell(i["name"], i["sub"], body, i["name"].replace("&", "and").replace(" ", "%20") + "%20enquiry", f"/industries/{i['slug']}")


def gov_page():
    body = hero([("Home", "/"), ("Services", "/#services"), ("AI governance", "")], "AI governance", "for banks and payment firms.",
                "Nepal Rastra Bank's draft AI guideline asks every licensed institution to approve, classify and report its AI. "
                "Our three-week sprint gets you ready, and shows you which AI is worth building next.",
                "What the draft asks", ["Board approval for AI", "An AI steering committee", "Risk classification", "Annual reporting to NRB"],
                second=("See the sprint", "#sprint"))
    body += head("The draft guideline", "What NRB is", "asking for.", lede=
                 "It covers commercial and development banks, finance companies, microfinance institutions, Nepal Infrastructure Bank, "
                 "and payment system operators and providers.")
    body += cols([(f"0{k + 1}", None, t) for k, t in enumerate([
        "Board approval before any AI system is built in-house or bought from a third party, with notice to NRB's Supervision Department.",
        "A dedicated AI steering committee to oversee how the institution uses AI.",
        "Every AI system classified by risk, with controls to match, including checks for bias.",
        "An annual report to NRB on the institution's AI activities."])], "c4 wide")
    body += '    <p class="fine rv">Based on the draft NRB published for consultation in December 2025. The final rules may differ. This page is not legal advice.</p>\n  </section>\n'
    body += head("Readiness check", "Can you answer", "these today?")
    body += cols([(f"0{k + 1}", None, t) for k, t in enumerate([
        "Do you have a list of every AI system you use, including AI inside vendor software?",
        "Has your board approved each one?",
        "Does each system have a named owner and a risk class?",
        "Can you explain how an AI system reached a decision about a customer?",
        "Do you test AI for errors and bias before launch and after?",
        "Could you write your annual AI report to NRB today?"])], "c3 wide")
    body += '    <p class="fine rv">If any answer is no, the sprint closes the gap.</p>\n  </section>\n'
    body += head("The readiness sprint", "What you get", "in three weeks.", "sprint")
    body += cols([(f"0{k + 1}", t, d) for k, (t, d) in enumerate([
        ("AI inventory", "Every AI system in use or planned, including vendor features and staff use of public AI tools."),
        ("Risk classification", "A risk class, an owner and the right controls for each system, in a register you can keep current."),
        ("Policy and committee", "An AI policy and a steering-committee charter written for your institution, ready for the board."),
        ("Board pack", "A board briefing, an approval template for new AI systems and a draft of your annual report to NRB."),
    ])])
    body += "  </section>\n"
    body += head("How it runs", "Three weeks,", "one board pack.")
    body += cols([("Week 1", "Inventory", "Interviews with business, risk, IT and compliance teams, and an inventory of AI in use and planned."),
                  ("Week 2", "Classify", "Risk classification, a gap analysis against the draft, and the policy and committee charter."),
                  ("Week 3", "Board pack", "The board pack, the reporting template and a ranked list of AI use cases worth building next.")], "c3")
    body += "  </section>\n"
    body += related("After the sprint", [("/services/responsible-ai-governance", die(5), "Responsible AI & Governance"),
                                         ("/services/agentic-systems", die(3), "Agentic Systems"),
                                         ("/industries/financial-services", '<span class="n">01</span>', "Financial Services")])
    return shell("AI Governance for Banks",
                 "Get ready for Nepal Rastra Bank's AI guideline: a three-week sprint covering AI inventory, risk classification, policy and a board pack.",
                 body, "AI%20governance%20sprint", GOV_PATH, current=GOV_PATH)


SPOT_ON = {"responsible-ai-governance", "financial-services"}
REL_MARK = '\n  <section class="sec">\n    <div class="sec-head"><span class="label rv">'


def with_spot(html, slug):
    if slug not in SPOT_ON:
        return html
    k = html.rindex(REL_MARK)
    return html[:k] + "\n  " + spot() + html[k:]


def splice(h, name, block):
    a = h.index(f"<!-- {name}")
    end = f"<!-- /{name} -->"
    b = h.index(end) + len(end)
    return h[:a] + block + h[b:]


# Cache-busting version for the stylesheet and script, from their contents
import hashlib
VER = hashlib.sha1((ROOT / "styles.css").read_bytes() + (ROOT / "site.js").read_bytes()).hexdigest()[:8]


def bust(html):
    import re
    return re.sub(r'/(styles\.css|site\.js)(\?v=[0-9a-f]+)?"', lambda m: f'/{m.group(1)}?v={VER}"', html)


(ROOT / "services").mkdir(exist_ok=True)
(ROOT / "industries").mkdir(exist_ok=True)
for s in SERVICES:
    (ROOT / "services" / f"{s['slug']}.html").write_text(bust(with_spot(service_page(s), s["slug"])))
for k, i in enumerate(INDUSTRIES):
    (ROOT / "industries" / f"{i['slug']}.html").write_text(bust(with_spot(industry_page(i, k), i["slug"])))
(ROOT / f"{GOV_PATH[1:]}.html").write_text(bust(gov_page()))
nf = shell("Page not found", "This page doesn't exist.", f'''  <section class="phero" style="min-height:50vh">
    <div>
      <span class="label crumbs">Error 404</span>
      {h1("Page not", "found.")}
      <p class="sub">That page doesn't exist, or it has moved.</p>
      <div class="acts"><a class="btn" href="/">Back to home {AR}</a></div>
    </div>
  </section>
''', "Website%20enquiry", "/404")
(ROOT / "404.html").write_text(bust(nf).replace('<link rel="canonical" href="https://yantrific.com/404">\n', '<meta name="robots" content="noindex">\n'))
home = ROOT / "index.html"
h = home.read_text()
h = splice(h, "HEADER", header())
h = splice(h, "FOOTER", footer())
h = splice(h, "SPOT", spot())
home.write_text(bust(h))
urls = ["/", GOV_PATH] + [f"/services/{x['slug']}" for x in SERVICES] + [f"/industries/{x['slug']}" for x in INDUSTRIES]
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
print(f"Built {len(SERVICES)} service pages, the AI governance page, {len(INDUSTRIES)} industry pages, homepage header and footer, sitemap and robots.txt.")
