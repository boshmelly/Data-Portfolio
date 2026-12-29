#!/usr/bin/env python3
"""Reusable director-view React Flow template generator.
Seed data below writes template.config.json per cluster on first run.
After that, edit template.config.json and re-run: config on disk wins.
All company names, owners, figures and flows are SYNTHETIC."""
import csv, io, json, pathlib
ROOT = pathlib.Path(__file__).parent

def N(id,title,sub,cat,x,y,kind,owner,purpose,basis,retention,evidence,decision):
    return dict(id=id,title=title,sub=sub,cat=cat,x=x,y=y,kind=kind,
        detail=dict(tag=cat.upper(),title=title,owner=owner,purpose=purpose,
        basis=basis,retention=retention,evidence=evidence,decision=decision))

SEED = [
 dict(slug="ai-processor-retention-governance", cluster="Cluster A",
  route="Personal fractional periodic support",
  title="Fractional privacy support. Director view",
  synthetic_company="Synthetic Example Health AI Ltd (synthetic company)",
  pain="Synthetic pain. Funding landed. Hiring and partner diligence rose. No named privacy owner holds rights, retention and evidence between board meetings.",
  why="Newly funded firms often need steady privacy ownership before they can justify a full time hire. This template shows that recurring route on one screen.",
  problem="Recurring privacy work has no owner. Rights deadlines, retention reviews and diligence answers restart from zero each month.",
  benefits=["Money saved. Senior cover is bought by the day instead of a full time salary before demand is proven.",
            "Risk reduced. Rights and retention dates have a named owner and a monthly check.",
            "Revenue protected. Partner diligence questions get one consistent evidence route.",
            "Admin reduced. One register replaces scattered inboxes and memory."],
  filters=dict(director="Director view",all="All detail",pain="Pain and risk",evidence="Evidence",rights="Rights and retention"),
  nodes=[
   N("funding","Synthetic funding round closed","Synthetic trigger. New hires and partners","pain",0,120,"pain","Board (synthetic owner)","Growth creates new personal data uses.","Confirm lawful basis per new use. Do not reuse an old basis by default.","Synthetic review at each funding milestone.","Board minute. New use list. Owner log.","Director decision. Fund recurring cover or accept named risk."),
   N("noowner","Synthetic gap. No privacy owner","Synthetic pain. Work sits with whoever is free","pain",300,120,"pain","Unassigned (synthetic gap)","Show where accountability breaks.","Accountability needs a named owner. A shared inbox is not ownership.","Synthetic gap stays open until owner is named.","Gap log. Escalation route.","Director decision. Name owner this month."),
   N("triage","Synthetic monthly triage","Fractional day. Rights, vendors, changes","evidence",600,0,"gate","Fractional privacy lead (synthetic)","Sort new uses, rights requests and vendor changes.","Lawful basis and Article 9 condition checked where special category data is involved.","Synthetic triage notes kept 24 months.","Triage log. Decision record.","Director decision. Approve stop conditions."),
   N("rights","Synthetic rights and SAR route","Synthetic clock. One month deadline","rights",600,240,"card","Fractional privacy lead (synthetic)","Collate, redact and answer rights requests on time.","UK GDPR rights route. Identity check proportionate to risk.","Synthetic case file deleted 12 months after closure.","SAR log. Redaction record. Response copy.","Director decision. Escalate complex cases early."),
   N("ropa","Synthetic ROPA upkeep","Synthetic register. Purpose, basis, recipient","evidence",900,0,"card","Fractional privacy lead (synthetic)","Keep processing records current as the firm grows.","Article 30 record fields. Role decided activity by activity.","Synthetic register reviewed monthly.","ROPA export. Change history.","Director decision. Sign monthly change summary."),
   N("retention","Synthetic retention sweep","Synthetic deletion queue","rights",900,240,"card","System owners (synthetic)","Delete or archive data past its retention rule.","Storage limitation. Legal hold overrides deletion.","Synthetic sweep monthly. Exceptions logged.","Deletion log. Exception approvals.","Director decision. Approve exceptions only."),
   N("diligence","Synthetic diligence pack","Synthetic evidence for partners","evidence",1200,120,"card","Fractional privacy lead (synthetic)","Answer partner and investor questions from one pack.","Transparency. Share evidence, never raw personal data.","Synthetic pack versioned monthly.","Pack index. Evidence links. Review date.","Director decision. Approve external sharing."),
   N("board","Synthetic board update","Synthetic one page. Risk, cost, next decision","director",1500,120,"gate","Fractional privacy lead (synthetic)","Give directors money, risk and decision in one page.","No legal advice claim. Escalate regulated questions.","Synthetic board note kept with minutes.","One page update. Action log.","Director decision. Continue, scale or hire.")],
  edges=[["funding","noowner"],["noowner","triage"],["triage","rights"],["triage","ropa"],["rights","retention"],["ropa","diligence"],["retention","diligence"],["diligence","board"]]),
 dict(slug="special-category-vulnerable-people", cluster="Cluster B",
  route="Business one-off project or audit build",
  title="One-off privacy build. Director view",
  synthetic_company="Synthetic Example Fintech Ltd (synthetic company)",
  pain="Synthetic pain. The public privacy notice is short, sections are thin and partner diligence keeps asking for a ROPA and transfer record that do not exist in one place.",
  why="Some funded firms do not need recurring cover. They need one fixed build with a clear end date and evidence they can reuse.",
  problem="A fixed privacy gap blocks diligence and sales. Nobody can show purpose, basis, recipient, country and retention in one route.",
  benefits=["Money saved. One fixed scope replaces repeated ad hoc answers to the same diligence questions.",
            "Revenue protected. Sales can show a controlled data route before contract signature.",
            "Risk reduced. Transfers and retention stop conditions are visible before go live.",
            "Decision improved. Directors see scope, exclusions and acceptance test before spend."],
  filters=dict(director="Director view",all="All detail",pain="Pain and risk",evidence="Evidence",build="Build steps"),
  nodes=[
   N("notice","Synthetic thin privacy notice","Synthetic signal. Short notice, thin sections","pain",0,120,"pain","Marketing owner (synthetic)","Flag a transparency gap to investigate. Length alone is not proof.","Transparency duties. Notice must match real processing.","Synthetic notice version kept with change log.","Notice review. Word and section count.","Director decision. Commission fixed build or accept risk."),
   N("scope","Synthetic fixed scope","Synthetic sprint. In scope and out of scope","build",300,120,"gate","Project lead (synthetic)","Lock deliverables, exclusions and acceptance test.","Scope set before lawful basis conclusions.","Synthetic scope signed before work starts.","Scope note. Exclusion list.","Director decision. Sign scope and price."),
   N("map","Synthetic data map","Synthetic sources, systems, recipients","build",600,0,"card","Project lead (synthetic)","Map where personal data starts, moves and ends.","Purpose and role checked per flow.","Synthetic map reviewed at handover.","Data map. System list. Owner list.","Director decision. Confirm owners."),
   N("ropa","Synthetic ROPA register","Synthetic rows. Basis and retention","evidence",600,240,"card","Project lead (synthetic)","Build the processing record diligence asks for.","Article 30 fields. Article 9 condition where needed.","Synthetic retention rule per row.","ROPA CSV. Review dates.","Director decision. Approve retention rules."),
   N("transfer","Synthetic transfer register","Synthetic country and route check","pain",900,0,"gate","Project lead (synthetic)","Test each international transfer route.","UK transfer route checked per recipient and data type.","Synthetic transfer record kept while route is live.","Transfer register. Risk assessment note.","Director decision. Stop unapproved routes."),
   N("noticefix","Synthetic notice rebuild","Synthetic sections matched to real flows","build",900,240,"card","Project lead (synthetic)","Rewrite notice from the map, not from a template alone.","Transparency. Plain language. Rights route included.","Synthetic notice versioned at publish.","Published notice. Change log.","Director decision. Approve publish."),
   N("evidence","Synthetic evidence pack","Synthetic handover pack","evidence",1200,120,"card","Project lead (synthetic)","Hand over registers, decisions and open items.","Evidence over assertion. Gaps labelled open.","Synthetic pack retained by client.","Pack index. Open decision log.","Director decision. Accept or list defects."),
   N("close","Synthetic project close","Synthetic end date. No open ended retainer","director",1500,120,"gate","Director sponsor (synthetic)","Close the build. Name the internal owner after handover.","Accountability transfers to named internal owner.","Synthetic close note kept with pack.","Close note. Owner handover.","Director decision. Close and assign owner.")],
  edges=[["notice","scope"],["scope","map"],["map","ropa"],["map","transfer"],["ropa","noticefix"],["transfer","evidence"],["noticefix","evidence"],["evidence","close"]]),
 dict(slug="privacy-notice-owner-transparency", cluster="Cluster C",
  route="Employ or contract opportunity",
  title="Privacy role scope. Director view",
  synthetic_company="Synthetic Example EdTech Ltd (synthetic company)",
  pain="Synthetic pain. Volume and sensitivity now justify a dedicated privacy hire or contractor. The advert mixes DPO duties, security and legal advice into one unclear role.",
  why="Some funded firms have outgrown fractional cover and one-off builds. This template scopes the hire so directors buy the right level first time.",
  problem="An unclear role scope hires the wrong level, mixes independence duties with delivery and leaves the first 90 days unmeasured.",
  benefits=["Money saved. Correct level and contract length avoid a failed hire and repeat recruitment fees.",
            "Risk reduced. DPO independence and escalation routes are set before start date.",
            "Revenue protected. A named owner unblocks partner diligence from week one.",
            "Decision improved. Directors judge the hire on a 90 day evidence plan, not activity."],
  filters=dict(director="Director view",all="All detail",pain="Pain and risk",evidence="Evidence",role="Role design"),
  nodes=[
   N("volume","Synthetic volume trigger","Synthetic signal. Rights and diligence rising","pain",0,120,"pain","Operations lead (synthetic)","Show why dedicated capacity is now needed.","Volume alone does not set lawful basis. It sets capacity.","Synthetic trigger reviewed quarterly.","Volume log. Diligence request log.","Director decision. Hire, contract or defer."),
   N("mixed","Synthetic mixed advert","Synthetic pain. DPO, legal and security in one role","pain",300,120,"pain","Hiring manager (synthetic)","Expose conflict and independence risk in scope.","DPO independence where a DPO is required or appointed.","Synthetic advert version kept with scope note.","Advert review. Conflict log.","Director decision. Split duties before advertising."),
   N("level","Synthetic level decision","Synthetic choice. Lead, manager or contractor","role",600,0,"gate","Director sponsor (synthetic)","Match seniority to risk, autonomy and budget.","Title must match duties. No inflated DPO claim.","Synthetic decision kept with business case.","Business case. Salary or day rate range.","Director decision. Approve level and budget."),
   N("duties","Synthetic duty split","Synthetic own, support and escalate lists","role",600,240,"card","Director sponsor (synthetic)","Separate own, support and escalate duties.","Legal advice and security ownership stay with qualified owners.","Synthetic duty list reviewed at probation.","Duty matrix. Escalation route.","Director decision. Sign duty split."),
   N("plan90","Synthetic first 90 days","Synthetic evidence plan","evidence",900,0,"card","New privacy lead (synthetic)","Deliver map, ROPA check and rights route first.","Prioritise lawful basis, rights and retention risks.","Synthetic plan reviewed at day 30, 60 and 90.","90 day plan. Evidence index.","Director decision. Judge evidence, not activity."),
   N("rights","Synthetic rights ownership","Synthetic SAR and complaints route","evidence",900,240,"card","New privacy lead (synthetic)","Own collation, redaction and deadline control.","UK GDPR rights route with proportionate identity checks.","Synthetic case files follow retention rule.","Rights log. Deadline report.","Director decision. Resource complex cases."),
   N("board","Synthetic board reporting","Synthetic monthly risk and cost page","director",1200,120,"card","New privacy lead (synthetic)","Report risk, cost and decisions to directors.","Independent escalation route preserved.","Synthetic reports kept with board minutes.","Board page. Action log.","Director decision. Act on escalations."),
   N("review","Synthetic hire review","Synthetic keep, extend or convert decision","director",1500,120,"gate","Director sponsor (synthetic)","Decide keep, extend contract or convert role.","Review against scope, not personality.","Synthetic review at contract midpoint.","Review note. Updated scope.","Director decision. Keep, extend or redesign.")],
  edges=[["volume","mixed"],["mixed","level"],["level","duties"],["duties","plan90"],["duties","rights"],["plan90","board"],["rights","board"],["board","review"]]),
]

CSS = """*{box-sizing:border-box}body{margin:0;font-family:Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#07111f;color:#eef4ff}
header{padding:22px 28px 10px}h1{margin:0 0 8px;font-size:clamp(26px,4vw,44px)}p{line-height:1.55}.sub{max-width:980px;color:#c7d5ea}
.badge{display:inline-block;padding:5px 10px;border:1px solid #f5c542;color:#ffe08a;border-radius:999px;font-weight:700;font-size:13px}
.toolbar{display:flex;gap:8px;flex-wrap:wrap;padding:12px 28px}.toolbar button{background:#12233d;color:#fff;border:1px solid #33527d;border-radius:999px;padding:9px 14px;cursor:pointer;font-weight:650}
.toolbar button.active{background:#f5c542;color:#111;border-color:#f5c542}
.layout{display:grid;grid-template-columns:minmax(0,1fr) 360px;gap:14px;padding:0 18px 18px}.flow{height:72vh;min-height:560px;background:#0b1830;border:1px solid #244166;border-radius:18px;overflow:hidden}
.panel{background:#0d1c34;border:1px solid #244166;border-radius:18px;padding:20px;overflow:auto;max-height:72vh}.panel h2{margin-top:0}.panel dt{font-weight:800;color:#ffe08a;margin-top:14px}.panel dd{margin:4px 0 0;color:#dbe7f7;line-height:1.5}
.card{background:#fff;color:#10203a;border:2px solid #7fb0ff;border-radius:14px;padding:12px 14px;width:230px;box-shadow:0 10px 28px rgba(0,0,0,.28)}
.card b{display:block;font-size:16px;line-height:1.25}.card span{display:block;margin-top:6px;font-size:13px;line-height:1.35;color:#405672}.tag{display:inline-block!important;background:#e8f0ff;border-radius:999px;padding:3px 8px;font-weight:750;color:#174a8b!important}
.pain{border-color:#f5c542;background:#fff8df}.gate{border-color:#ff8a65;background:#fff1ec}
footer{padding:0 28px 28px;color:#c7d5ea}a{color:#8fc1ff}
.evidence{margin:0 18px 18px;background:#fff8df;color:#10203a;border:2px solid #f5c542;border-radius:18px;padding:20px}.evidence h2{margin:0 0 8px}.evidence ul{margin:10px 0;padding-left:22px}.evidence li{margin:10px 0;line-height:1.5}.evidence a{color:#0645ad;font-weight:750}.evidence .boundary{font-weight:700}
@media(max-width:900px){.layout{grid-template-columns:1fr}.flow{height:62vh}.panel{max-height:none}}"""

def html(cfg):
    data = json.dumps(cfg)
    evidence_items = ''.join(f'<li><a href="{u}" target="_blank" rel="noopener noreferrer">{t}</a>. {d}</li>' for t,u,d in ICO_EVIDENCE.get(cfg['slug'],[]))
    return f"""<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{cfg['title']} | Synthetic template</title>
<meta name="description" content="Synthetic reusable React Flow director view. {cfg['route']}. All companies, owners and figures synthetic.">
<link rel="stylesheet" href="https://esm.sh/@xyflow/react@12.3.6/dist/style.css">
<style>{CSS}</style></head><body>
<header><span class="badge">SYNTHETIC TEMPLATE. {cfg['cluster'].upper()}</span><h1>{cfg['title']}</h1>
<p class="sub">{cfg['synthetic_company']}. Route. {cfg['route']}. Every workflow, owner, system and figure is invented and labelled synthetic. This is not work for a real company and not an audit.</p>
<p class="sub"><strong>{cfg['pain']}</strong></p>
<p class="sub">Director view is the default filter. It shows pain, decision gates and board outcome only. Switch filters for evidence and detail. Click any card for owner, basis, retention, evidence and the director decision.</p></header>
<section class="evidence" aria-label="Public ICO consequence evidence"><h2>Public ICO consequence evidence</h2><p>Real public regulatory outcomes. Open each ICO source to verify the consequence.</p><ul>{evidence_items}</ul><p class="boundary">Enforcement is public. Reputation effect is not measured here. Donor or sponsor withdrawal is not claimed without organisation-specific evidence.</p></section>
<div id="root"></div>
<footer>Synthetic template. Problem solved. {cfg['problem']}</footer>
<script type="importmap">{{"imports":{{"react":"https://esm.sh/react@18.3.1","react-dom":"https://esm.sh/react-dom@18.3.1","react-dom/client":"https://esm.sh/react-dom@18.3.1/client","@xyflow/react":"https://esm.sh/@xyflow/react@12.3.6?deps=react@18.3.1,react-dom@18.3.1"}}}}</script>
<script type="module">
import React,{{useMemo,useState}} from 'react';
import {{createRoot}} from 'react-dom/client';
import {{ReactFlow,Background,Controls,MiniMap,Handle,Position}} from '@xyflow/react';
const h=React.createElement;
const CFG={data};
const details=Object.fromEntries(CFG.nodes.map(n=>[n.id,n.detail]));
function Card({{data}}){{
 return h('div',{{className:'card '+(data.kind||''),role:'button','aria-label':data.title}},
  h(Handle,{{type:'target',position:Position.Left}}),
  h('span',{{className:'tag'}},data.cat),h('b',null,data.title),h('span',null,data.sub),
  h(Handle,{{type:'source',position:Position.Right}}));
}}
const types={{card:Card}};
const baseNodes=CFG.nodes.map(n=>({{id:n.id,type:'card',position:{{x:n.x,y:n.y}},data:n}}));
const baseEdges=CFG.edges.map(([s,t])=>({{id:s+'-'+t,source:s,target:t,animated:true,style:{{stroke:'#8fc1ff',strokeWidth:2}}}}));
function visible(n,cat){{
 if(cat==='all')return true;
 if(cat==='director')return n.kind==='pain'||n.kind==='gate'||n.cat==='director';
 return n.cat===cat;
}}
function App(){{
 const [cat,setCat]=useState('director');
 const [sel,setSel]=useState(CFG.nodes[0].id);
 const nodes=useMemo(()=>baseNodes.map(n=>({{...n,style:{{opacity:visible(n.data,cat)?1:.14}}}})),[cat]);
 const edges=useMemo(()=>baseEdges.map(e=>{{
   const s=CFG.nodes.find(n=>n.id===e.source),t=CFG.nodes.find(n=>n.id===e.target);
   return {{...e,style:{{...e.style,opacity:(visible(s,cat)&&visible(t,cat))?1:.08}}}};
 }}),[cat]);
 const d=details[sel];
 return h(React.Fragment,null,
  h('nav',{{className:'toolbar','aria-label':'Director view filters'}},
   Object.entries(CFG.filters).map(([k,v])=>h('button',{{key:k,className:cat===k?'active':'','aria-pressed':cat===k,onClick:()=>setCat(k)}},v))),
  h('main',{{className:'layout'}},
   h('section',{{className:'flow','aria-label':'Interactive synthetic director view'}},
    h(ReactFlow,{{nodes,edges,nodeTypes:types,fitView:true,minZoom:.25,maxZoom:1.6,onNodeClick:(_,n)=>setSel(n.id)}},
     h(Background,{{gap:22,color:'#244166'}}),h(Controls,null),h(MiniMap,{{pannable:true,zoomable:true}}))),
   h('aside',{{className:'panel'}},h('span',{{className:'badge'}},d.tag),h('h2',null,d.title),h('dl',null,
    h('dt',null,'Synthetic owner'),h('dd',null,d.owner),
    h('dt',null,'Purpose'),h('dd',null,d.purpose),
    h('dt',null,'Lawful basis and control test'),h('dd',null,d.basis),
    h('dt',null,'Retention'),h('dd',null,d.retention),
    h('dt',null,'Evidence to hold'),h('dd',null,d.evidence),
    h('dt',null,'Director decision'),h('dd',null,d.decision)),
    h('p',null,'Synthetic detail. Click any card. Director view filters detail down to pain, gates and outcome.'))));
}}
createRoot(document.getElementById('root')).render(h(App));
</script></body></html>
"""

ICO_EVIDENCE = {
 "ai-processor-retention-governance": [
  ("Advanced Computer Software ICO fine","https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2025/03/software-provider-fined-3m-following-2022-ransomware-attack/","ICO fined Advanced £3,076,320 after a 2022 ransomware attack put 79,404 people at risk and expressly raised public trust in safe handling of medical records."),
  ("Capita ICO fine","https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2025/10/capita-fined-14m-for-data-breach-affecting-over-6m-people","ICO fined Capita £14 million for a data breach affecting 6.6 million people and expressly cited harm to wider public trust."),
  ("Serco Leisure ICO order","https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2024/02/ico-orders-serco-leisure-to-stop-using-facial-recognition-technology","ICO ordered Serco Leisure to stop using facial recognition technology to monitor staff attendance."),
  ("Snap My AI ICO investigation","https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2024/05/ico-warns-organisations-must-not-ignore-data-protection-risks-as-it-concludes-snap-my-ai-chatbot-investigation","ICO concluded its Snap My AI investigation and warned organisations not to ignore data protection risks in AI chatbots.")],
 "special-category-vulnerable-people": [
  ("Central YMCA ICO reprimand","https://ico.org.uk/media2/migrated/4029419/central-ymca-reprimand.pdf","Central YMCA CC disclosure inferred HIV status for 166 people. ICO considered £300,000, reduced the value to £7,500 and issued a reprimand."),
  ("NHS Highland ICO reprimand","https://ico.org.uk/media2/migrated/4024678/nhs-highland-reprimand-20230314.pdf","ICO reprimanded NHS Highland after visible email addresses could identify 37 people as likely accessing HIV services. ICO considered a £35,000 penalty and did not impose one."),
  ("TikTok ICO fine","https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2026/09/tiktok-withdraws-two-appeals-in-children-s-privacy-action-and-accepts-127m-fine","TikTok withdrew appeals and accepted a £12.7 million ICO fine for children privacy breaches. ICO linked the action to public trust in digital services.")],
 "privacy-notice-owner-transparency": [
  ("Experian ICO investigation","https://ico.org.uk/media2/migrated/2618470/investigation-into-data-protection-compliance-in-the-direct-marketing-data-broking-sector.pdf","ICO investigated direct marketing data broking and issued Experian an enforcement notice over transparency and lawful basis failings."),
  ("Grindr ICO reprimand","https://ico.org.uk/media2/migrated/4023128/grindr-reprimand.pdf","ICO reprimanded Grindr over its privacy information and transparency."),
  ("Scottish Government and NHS NSS ICO reprimand","https://ico.org.uk/media2/ojaaev2o/sg-nhs-nss-reprimand-20220224.pdf","ICO reprimanded the Scottish Government and NHS National Services Scotland over transparency for the NHS Scotland Covid Status App.")],
}

def readme(cfg):
    bens="\n".join("- "+b for b in cfg["benefits"])
    ico="\n".join(f"- [{t}]({u}). {d}" for t,u,d in ICO_EVIDENCE.get(cfg["slug"],[]))
    return f"""# {cfg['title']}

{cfg['cluster']}. {cfg['route']}. {cfg['synthetic_company']}.

## Why built

{cfg['why']}

## Problem solved

{cfg['problem']}

## Business benefits

{bens}

## Synthetic information

Synthetic at point of use. The company, owners, workflows, systems, retention periods and every figure in this template are invented and labelled synthetic. No real company, client, patient, customer or employee data is used. This is not an audit and proves nothing about any real firm.

## Truth boundaries

This template shows structure and decision flow. It does not prove legal compliance for any real firm. Hands-on proof behind this portfolio is FOI, EIR, SAR collation and redaction and LIA assessments. ROPA and privacy notice work is shown as a portfolio build, not claimed as prior hands-on delivery. DPIA is support only. No AIGP, ISO/IEC 42001, ISO Lead Auditor or CIPP/E certification is claimed. No CDMP or PMP certification claimed. No DPO appointment is claimed.

## ICO consequence evidence

{ico}

Enforcement is public. Reputation effect is not measured here. Donor or sponsor withdrawal is not claimed without organisation-specific evidence.

## Success test

Open `index.html`. Pass condition. Director view loads by default and dims detail cards. Each filter button changes which cards stay bright. Clicking any card updates the side panel with synthetic owner, purpose, basis test, retention, evidence and director decision. A reviewer can name the pain, the decision gate and the board outcome within two minutes.

## How to reuse

1. Copy this folder.
2. Edit `template.config.json`. Replace synthetic company, pain, nodes, edges and filters. Keep synthetic labels until real evidence replaces them.
3. Run `python3 ../../build_templates.py` from this template folder. The script sits in `projects/funded-company-templates/build_templates.py` in GitHub and in the local staging root to regenerate `index.html`, this README structure and `synthetic-register.csv`.
4. Check the success test before sharing.

Files. `index.html` director view. `template.config.json` reusable data. `synthetic-register.csv` synthetic register rows. `README.md` this file.

## Problem solved

{cfg['problem']} This synthetic {cfg['cluster']} template solves it with one director view, filters that hide detail until asked and a click through evidence panel for every step.
"""

def register(cfg):
    out=io.StringIO(); w=csv.writer(out)
    w.writerow(["synthetic_id","cluster","route","synthetic_step","filter","synthetic_owner","purpose","basis_or_control_test","retention_synthetic","evidence_to_hold","director_decision","data_status"])
    for i,n in enumerate(cfg["nodes"],1):
        d=n["detail"]
        w.writerow([f"SYN-{i:03d}",cfg["cluster"],cfg["route"],n["title"],n["cat"],d["owner"],d["purpose"],d["basis"],d["retention"],d["evidence"],d["decision"],"SYNTHETIC"])
    return out.getvalue()

def main():
    for seed in SEED:
        folder=ROOT/"templates"/seed["slug"]; folder.mkdir(parents=True,exist_ok=True)
        cfg_path=folder/"template.config.json"
        cfg=json.loads(cfg_path.read_text()) if cfg_path.exists() else seed
        cfg_path.write_text(json.dumps(cfg,indent=2)+"\n")
        (folder/"index.html").write_text(html(cfg))
        (folder/"README.md").write_text(readme(cfg))
        (folder/"synthetic-register.csv").write_text(register(cfg))
        print(folder.name, len(cfg["nodes"]),"nodes",len(cfg["edges"]),"edges",len(cfg["filters"]),"filters")
if __name__=="__main__": main()
