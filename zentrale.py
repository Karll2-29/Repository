"""Baut zentrale.html aus .claude/agents und projekte/. Nach Änderungen daran neu ausführen: python3 zentrale.py"""
import json, pathlib, re

root = pathlib.Path(__file__).parent
BEREICHE = {
    "Schule": "mathe-physik-tutor maschinentechnik-tutor pruefungs-trainer lern-planer sprach-coach latex-schreiber praesentations-coach",
    "Werkstatt": "cad-konstrukteur druck-berater elektronik-bastler projekt-planer einkaufs-scout",
    "Leben & Content": "finanz-berater bewerbungs-helfer content-creator marketing-spezialist",
    "Code": "entwickler problemloeser tester reviewer doku-schreiber sucher",
}
bereich = {name: b for b, namen in BEREICHE.items() for name in namen.split()}

agents = []
for f in sorted((root / ".claude/agents").glob("*.md")):
    kopf = f.read_text(encoding="utf-8").split("---")[1]
    m = dict(re.findall(r"^(\w+): *(.*)$", kopf, re.M))
    agents.append({"name": m["name"], "info": m["description"], "model": m["model"],
                   "bereich": bereich.get(m["name"], "Sonstiges")})
assert agents, "keine Agents gefunden"

projekte = []
for f in sorted((root / "projekte").glob("*.md")):
    text = f.read_text(encoding="utf-8")
    titel = re.search(r"^# (.+)$", text, re.M)[1]
    team = re.search(r"^Agents: *(.+)$", text, re.M)[1]
    unbekannt = set(team.split(", ")) - {a["name"] for a in agents}
    assert not unbekannt, f"{f.name}: unbekannte Agents {unbekannt}"
    projekte.append({"datei": f"projekte/{f.name}", "name": titel, "team": team})

HTML = """<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Kommandozentrale</title>
<meta name="claude:search" content="Kommandozentrale für Claude-Code-Agents. Aufgabe eintippen, Agent wählen und eine neue Sitzung starten oder den Auftrag kopieren.">
<style>
:root{color-scheme:light dark;--a:#d97757;--l:#8884}
body{font:15px/1.4 system-ui,sans-serif;max-width:960px;margin:auto;padding:16px}
h1{font-size:1.4rem}h2{font-size:.8rem;text-transform:uppercase;opacity:.6;margin:20px 0 8px}
textarea{width:100%;box-sizing:border-box;font:inherit;padding:10px;border:1px solid var(--l);border-radius:8px}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:8px}
button,a.b{font:inherit;color:inherit;background:none;border:1px solid var(--l);border-radius:8px;padding:10px;text-align:left;cursor:pointer;text-decoration:none}
button[aria-pressed=true]{border-color:var(--a);box-shadow:0 0 0 1px var(--a)}
small{display:block;opacity:.65}
.bar{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}
</style></head><body>
<h1>Kommandozentrale</h1>
<label for="t">Auftrag</label>
<textarea id="t" rows="4" placeholder="Was soll erledigt werden?"></textarea>
<div class="bar">
<a class="b" id="go" target="_blank" rel="noopener">In Claude Code starten ↗</a>
<button id="cp">Auftrag kopieren</button><span id="st" role="status"></span>
</div>
<pre id="out" style="white-space:pre-wrap;opacity:.7"></pre>
<h2>Projekte</h2><div class="g" id="proj"></div>
<h2>Agents</h2>
<div id="list"></div>
<script>
const AGENTS=__AGENTS__;
const PROJEKTE=__PROJEKTE__;
let sel="",pro="";
const $=i=>document.getElementById(i);
function el(tag,text,parent){const e=document.createElement(tag);e.textContent=text;parent.append(e);return e}
function prompt_(){const t=$("t").value.trim();const p=PROJEKTE.find(p=>p.datei===pro);
  return t&&((p?`Projekt ${p.name} (lies ${p.datei} und halte die Datei aktuell). `:"")+(sel?`Nutze den Agent ${sel}: ${t}`:`Wähle den passenden Agent und erledige: ${t}`))}
function update(){
  const p=prompt_();$("out").textContent=p;$("st").textContent="";
  $("go").href="https://claude.ai/code?repo=Karll2-29/Repository&prompt="+encodeURIComponent(p);
  document.querySelectorAll("[data-a]").forEach(b=>b.setAttribute("aria-pressed",b.dataset.a===sel));
  document.querySelectorAll("[data-p]").forEach(b=>b.setAttribute("aria-pressed",b.dataset.p===pro));
}
function card(name,label,info,parent){
  const b=el("button",label,parent);b.dataset.a=name;el("small",info,b);
  b.onclick=()=>{sel=name;update()};
}
card("","Automatisch","Die Zentrale wählt selbst",$("list"));
for(const g of new Set(AGENTS.map(a=>a.bereich))){
  el("h2",g,$("list"));const d=el("div","",$("list"));d.className="g";
  for(const a of AGENTS.filter(a=>a.bereich===g))card(a.name,a.name,a.info+" · "+a.model,d);
}
for(const p of PROJEKTE){
  const b=el("button",p.name,$("proj"));b.dataset.p=p.datei;el("small",p.team,b);
  b.onclick=()=>{pro=pro===p.datei?"":p.datei;update()};
}
$("t").oninput=update;
$("cp").onclick=async()=>{
  const p=prompt_();if(!p)return $("st").textContent="Erst einen Auftrag eingeben.";
  try{await navigator.clipboard.writeText(p);$("st").textContent="Kopiert."}catch{$("st").textContent="Bitte den Text unten markieren und kopieren."}
};
const start=d=>{$("t").value=d.t||"";sel=d.a||"";pro=d.p||"";update()};
window.claude?.hot?.snapshot(()=>({t:$("t").value,a:sel,p:pro}));
window.claude?.hot?.ready?window.claude.hot.ready(start):start(window.claude?.hot?.data??{});
</script></body></html>
"""
def js(x):
    return json.dumps(x, ensure_ascii=False).replace("<", "\\u003c")


(root / "zentrale.html").write_text(HTML.replace("__AGENTS__", js(agents)).replace("__PROJEKTE__", js(projekte)), encoding="utf-8")
print(len(agents), "Agents;", sum(a["bereich"] == "Sonstiges" for a in agents), "ohne Bereich")
