"""Author's check of synthesis.md, framework.md and extended abstract 4.2-4.3 (2 Dec 2026).

  python slr/synthesis/check.py          -> tool at http://127.0.0.1:8767
  python slr/synthesis/check.py verify   -> quotes not found in the full text, items without quotes

Items:      slr/synthesis/check/items.json (plus one item per sentence of extended abstract 4.2-4.3)
Quotes:     slr/synthesis/check/quotes/*.json  {item_id: [{"key", "q", "why"}]}; page found by script
Decisions:  slr/synthesis/check/decisions.csv (append-only; last row per item wins)
"""
import csv, datetime, glob, json, os, re, sys, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
CK = os.path.join(HERE, "check")
FT = os.path.join(ROOT, "slr", "fulltext")
XDIR = os.path.join(ROOT, "slr", "extraction")
DEC = os.path.join(CK, "decisions.csv")
EA = os.path.join(ROOT, "doc", "extended-abstract.md")
BIB = {"macedoPromptProcessProcess2026": "sb-00012", "agarwalSpecDrivenDevelopmentPrescribed2026": "rayyan-800485926",
       "tkachukSpecificationDrivenDevelopmentStructured2026": "sb-00016", "takedaExecutionControlHarness2026": "rayyan-800486641",
       "taghaviSpecKitAgents2026": "rayyan-800485910", "smekalCanYourAI2026": "rayyan-800486416",
       "hillSpecificationArtifactsOpenSource2026": "sb-00029", "gloaguenEvaluatingAGENTSmdAre2026": "rayyan-800485907",
       "grynetsSpecificationPortabilityLLM2026": "rayyan-800485925", "hartmanIntroducingConsortSpecFirst2026": "sb-00013"}
EA_REC = {"Independent evaluations": "Frase nova. Nota: Taghavi é independente do Spec Kit mas avalia também a sua própria extensão (Spec Kit Agents). Confirma nas citações que os três estudos são independentes (não construíram a ferramenta) e que o efeito é pequeno, nulo ou misto.",
          "They differ in how long": "ATENÇÃO: a divisão spec-first vs spec-anchored vem do Hartman (sb-00013), mas a frase cita Macedo e Böckeler; e Macedo diz que o Spec Kit trata a spec como fonte de verdade (mais anchored). Recomendo citar Hartman e escrever 'Spec Kit and Kiro are mostly read as spec-first'.",
          "Third-party tools are described": "ATENÇÃO: no Takeda, o Spec Kit é o baseline e recebeu a spec inteira num só input. Se não contar como fluxo completo, fica só um estudo revisto por pares (Tkachuk). Decide em conjunto com o item rq1-c.",
          "Human review points differ": "As citações vêm de uma tabela da Agarwal cujas colunas ficam baralhadas no texto extraído: confirma no PDF.",
          "No included study compares": "É a lacuna que vais defender. Tem de coincidir com a formulação da RQ4 §5 (item rq4-gap)."}


def read(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def norm(s):  # same as slr/review.py
    return " ".join(re.sub(r"\W+", " ", re.sub(r"-\n(?=[a-z])", "", s)).lower().split())


PAGES = {}


def find(key, q):
    """Page (1-based) where the quote occurs, or None."""
    if key not in PAGES:
        p = os.path.join(FT, key + ".txt")
        PAGES[key] = [norm(x) for x in open(p, encoding="utf-8", errors="replace").read().split("\f")] if os.path.exists(p) else []
    n = norm(q)
    if not n:
        return None
    for i, pg in enumerate(PAGES[key]):
        if n in pg:
            return i + 1
    whole = " ".join(PAGES[key])  # quote spanning a page break
    return 0 if n in whole else None


def ea_items():
    out, part = [], None
    for line in open(EA, encoding="utf-8").read().split("\n"):
        if line.startswith("## 4.2"):
            part = "resumo alargado 4.2"
        elif line.startswith("## 4.3"):
            part = "resumo alargado 4.3"
        elif line.startswith("#"):
            part = None
        elif part and line.strip() and not line.startswith("<!--"):
            keys = [BIB[k] for k in re.findall(r"@(\w+)", line) if k in BIB]
            rec = next((v for k, v in EA_REC.items() if line.startswith(k)), "Confirmar número e formulação (fonte: synthesis.md).")
            out.append({"id": "ea-%s-%02d" % (part[-3:], len(out) + 1), "part": part, "title": line[:70] + ("…" if len(line) > 70 else ""),
                        "text": line, "keys": keys, "rec": rec, "opts": ["Confirmo", "Corrigir (nota)"]})
    return out


def studies():
    return {r["key"]: r for r in read(os.path.join(HERE, "studies.csv"))}


def ref(s):
    return "%s (%s)" % (s["first_author"], s["year"]) if s else "?"


def cite(text, S):
    return re.sub(r"(rayyan-\d+|sb-\d+)", lambda m: ref(S.get(m.group(1))), text)


def quotes():
    Q = {}
    for f in sorted(glob.glob(os.path.join(CK, "quotes", "*.json"))):
        for iid, qs in json.load(open(f, encoding="utf-8")).items():
            Q.setdefault(iid, []).extend(qs)
    return Q


def items():
    S, Q = studies(), quotes()
    dec = {d["id"]: d for d in read(DEC)}
    out = []
    for it in json.load(open(os.path.join(CK, "items.json"), encoding="utf-8")) + ea_items():
        qs = []
        for q in Q.get(it["id"], []):
            pg = find(q["key"], q["q"])
            if pg is None:
                continue  # never show a quote that is not in the full text
            s = S.get(q["key"], {})
            qs.append({"key": q["key"], "q": q["q"], "why": q.get("why", ""), "page": pg, "ref": ref(s), "title": s.get("title", ""),
                       "pr": s.get("peer_reviewed", ""), "score": s.get("score", "")})
        out.append(dict(it, text=cite(it["text"], S), title=cite(it["title"], S), rec=cite(it["rec"], S), quotes=qs,
                        refs=[{"key": k, "ref": ref(S.get(k)), "title": S.get(k, {}).get("title", "")} for k in it["keys"]],
                        dec=dec.get(it["id"])))
    return out


def verify():
    S, Q = studies(), quotes()
    ids = {it["id"]: it for it in json.load(open(os.path.join(CK, "items.json"), encoding="utf-8")) + ea_items()}
    bad = [(i, q["key"], q["q"][:80]) for i, qs in Q.items() for q in qs if find(q["key"], q["q"]) is None]
    for b in bad:
        print("NOT FOUND", *b)
    print("unknown item ids:", sorted(set(Q) - set(ids)) or "none")
    print("items with keys but no quote:", [i for i, it in ids.items() if it["keys"] and not Q.get(i)] or "none")
    print("quotes:", sum(map(len, Q.values())), "not found:", len(bad))
    assert all(q["key"] in S for qs in Q.values() for q in qs), "quote with unknown study key"


def study(key):
    rows = {}
    for n in range(1, 5):
        rows["RQ%d" % n] = next((r for r in read(os.path.join(HERE, "coding-rq%d.csv" % n)) if r["key"] == key), None)
    p = os.path.join(XDIR, key + ".json")
    x = json.load(open(p, encoding="utf-8"))["fields"] if os.path.exists(p) else []
    return {"study": studies().get(key), "coding": rows, "fields": [{"f": f["f"], "v": f["v"], "p": f.get("p", "")} for f in x]}


def decide(d):
    if not d.get("id") or not (d.get("choice") or d.get("note")):
        raise ValueError("decision without id or content")
    new = not os.path.exists(DEC)
    with open(DEC, "a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["time", "id", "choice", "note"])
        w.writerow([datetime.datetime.now().isoformat(timespec="seconds"), d["id"], d.get("choice", ""), d.get("note", "")])


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send(self, body, ctype="application/json", code=200):
        b = body if isinstance(body, bytes) else body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype + ("" if isinstance(body, bytes) else "; charset=utf-8"))
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        u = urlparse(self.path)
        key = os.path.basename(parse_qs(u.query).get("key", [""])[0])
        if u.path == "/":
            self.send(PAGE, "text/html")
        elif u.path == "/items":
            self.send(json.dumps(items()))
        elif u.path == "/studies":
            self.send(json.dumps([{"key": k, "ref": ref(s), "title": s["title"]} for k, s in studies().items()]))
        elif u.path == "/study":
            self.send(json.dumps(study(key)))
        elif u.path == "/pdf":
            f = os.path.join(FT, key + ".pdf")
            if not os.path.exists(f):
                return self.send("PDF not in slr/fulltext/", "text/plain", 404)
            self.send(open(f, "rb").read(), "application/pdf")
        else:
            self.send("{}", code=404)

    def do_POST(self):
        try:
            decide(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
            self.send('{"ok": true}')
        except Exception as e:  # never half-save silently: the page shows the error
            self.send(json.dumps({"ok": False, "error": str(e)}), code=400)


PAGE = r"""<!doctype html><html lang="pt"><head><meta charset="utf-8"><title>Verificação da síntese</title>
<style>
body{font:16px/1.5 system-ui,sans-serif;margin:0;background:#fafafa;color:#222}
#wrap{display:flex;min-height:100vh}#nav{width:300px;flex:none;border-right:1px solid #ddd;background:#fff;overflow-y:auto;height:100vh;position:sticky;top:0;font-size:13px}
#nav h3{font-size:12px;text-transform:uppercase;color:#777;margin:12px 10px 4px}#nav a{display:block;padding:3px 10px;color:#222;text-decoration:none;border-left:4px solid transparent}
#nav a.on{background:#eef4ff;border-left-color:#36c}#nav a.done{color:#2a7a2a}#nav a.done:before{content:"✓ "}
#main{flex:1;max-width:900px;padding:16px 24px}.tabs button{font-size:14px;padding:6px 12px;margin-right:6px}
.meta{font-size:13px;color:#666}.box{background:#fff;border:1px solid #ddd;border-radius:8px;padding:10px 14px;margin:12px 0}
.text{white-space:pre-wrap;background:#f4f4f4;padding:8px;border-radius:4px}.rec{background:#eef6ff;padding:8px;border-radius:4px}
.q{margin:10px 0;padding-left:10px;border-left:3px solid #e6d9a0}.q q{display:block;font-style:italic;background:#fffbe6;padding:4px 8px}
button{font-size:14px;padding:5px 10px;margin:6px 6px 0 0;cursor:pointer}button.sel{background:#2a7a2a;color:#fff}
textarea{width:100%;font:14px/1.4 system-ui;box-sizing:border-box}table{border-collapse:collapse;font-size:13px;width:100%}td{border-top:1px solid #eee;padding:3px 6px;vertical-align:top}td:first-child{color:#555;width:160px}
input[type=search]{width:100%;font-size:15px;padding:6px;box-sizing:border-box}.hit{cursor:pointer;padding:3px 0;border-bottom:1px solid #eee;font-size:14px}.hit:hover{background:#eef4ff}
</style></head><body><div id="wrap"><div id="nav"></div><div id="main">
<div class="tabs"><button id="t1">Itens</button><button id="t2">Estudos (amostragem)</button> <span class="meta" id="counts"></span></div>
<div id="v1"></div><div id="v2" style="display:none"><p class="meta">Procura por autor ou título; mostra as linhas de codificação RQ1–RQ4 e a extração com páginas.</p><input type="search" id="s" placeholder="ex.: Hill, Spec Kit"><div id="hits"></div><div id="st"></div></div>
</div></div>
<script>
const $=id=>document.getElementById(id);
const esc=s=>String(s??"").replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const pdf=(k,p)=>"/pdf?key="+encodeURIComponent(k)+(p?"#page="+p:"");
let I=[],i=0,S=[];
async function load(keep){I=await (await fetch("/items")).json();if(!keep)i=Math.max(0,I.findIndex(x=>!x.dec));nav();show();}
function nav(){let h="",part="";I.forEach((x,j)=>{if(x.part!==part){part=x.part;h+=`<h3>${esc(part)}</h3>`;}
  h+=`<a href="#" data-j="${j}" class="${j===i?"on":""} ${x.dec?"done":""}">${esc(x.title)}</a>`;});$("nav").innerHTML=h;
  $("nav").querySelectorAll("a").forEach(a=>a.onclick=e=>{e.preventDefault();i=+a.dataset.j;nav();show();});
  $("counts").textContent=`${I.filter(x=>x.dec).length} de ${I.length} decididos`;}
function show(){const x=I[i],d=x.dec;
  $("v1").innerHTML=`<div class="meta">${esc(x.part)} · item ${i+1} de ${I.length}</div><h2>${esc(x.title)}</h2>
  <div class="text">${esc(x.text)}</div>
  ${x.refs.length?`<div class="meta" style="margin-top:6px">Estudos: ${x.refs.map(r=>`<span title="${esc(r.title)}">${esc(r.ref)}</span>`).join("; ")}</div>`:""}
  <div class="box"><b>Citações dos textos integrais</b>${x.quotes.length?x.quotes.map(q=>`<div class="q"><b>${esc(q.ref)}</b>, <i>${esc(q.title)}</i> <span class="meta">(${q.pr==="yes"?"revisto por pares":"preprint"}, score ${esc(q.score)})</span>
    <q>${esc(q.q)}</q><span class="meta">${esc(q.why)} · <a href="${pdf(q.key,q.page)}" target="_blank">abrir PDF${q.page?" na pág. "+q.page:""}</a></span></div>`).join(""):'<p class="meta">Sem citações (decisão de método ou número da síntese).</p>'}</div>
  <div class="rec"><b>Recomendação:</b> ${esc(x.rec)}</div>
  <div class="box"><b>A tua decisão</b>${d?`<div class="meta">gravado: ${esc(d.choice)}${d.note?" · nota: "+esc(d.note):""} (${esc(d.time)})</div>`:""}
   <div>${x.opts.map(o=>`<button class="${d&&d.choice===o?"sel":""}" data-o="${esc(o)}">${esc(o)}</button>`).join("")}</div>
   <div class="meta" style="margin-top:8px">Nota (opcional; obrigatória nas opções "(nota)"):</div><textarea id="note" rows="3">${esc(d?d.note:"")}</textarea>
   <button id="prev">← anterior</button><button id="next">seguinte →</button><button id="nextopen">próximo por decidir</button></div>`;
  $("v1").querySelectorAll("button[data-o]").forEach(b=>b.onclick=()=>decide(b.dataset.o));
  $("prev").onclick=()=>go(i-1);$("next").onclick=()=>go(i+1);
  $("nextopen").onclick=()=>{const n=I.findIndex((y,j)=>j>i&&!y.dec);if(n<0)alert("Não há mais itens por decidir a seguir a este.");else go(n);};}
function go(n){if(n>=0&&n<I.length){i=n;nav();show();scrollTo(0,0);}}
async function decide(o){const note=$("note").value.trim();if(o.includes("(nota")&&!note){alert("Escreve a nota primeiro.");return;}
  const r=await fetch("/decide",{method:"POST",body:JSON.stringify({id:I[i].id,choice:o,note})});
  if(!r.ok){alert("ERRO ao gravar: "+((await r.json()).error||"")+". Não avances.");return;}
  await load(true);const n=I.findIndex((y,j)=>j>i&&!y.dec);if(n>=0)go(n);}
$("t1").onclick=()=>{$("v1").style.display="";$("v2").style.display="none";};
$("t2").onclick=async()=>{$("v1").style.display="none";$("v2").style.display="";if(!S.length)S=await (await fetch("/studies")).json();};
$("s").oninput=()=>{const t=$("s").value.toLowerCase();$("hits").innerHTML=t.length<2?"":S.filter(s=>(s.ref+" "+s.title).toLowerCase().includes(t)).slice(0,30)
  .map(s=>`<div class="hit" data-k="${esc(s.key)}"><b>${esc(s.ref)}</b> ${esc(s.title)}</div>`).join("");
  $("hits").querySelectorAll(".hit").forEach(h=>h.onclick=()=>study(h.dataset.k));};
async function study(k){const r=await (await fetch("/study?key="+encodeURIComponent(k))).json(),s=r.study||{};
  $("st").innerHTML=`<div class="box"><h3>${esc(s.first_author)} (${esc(s.year)}), ${esc(s.title)}</h3><div class="meta">${s.peer_reviewed==="yes"?"revisto por pares":"preprint"} · score ${esc(s.score)} · <a href="${pdf(k)}" target="_blank">abrir PDF</a></div>
  ${Object.entries(r.coding).map(([n,row])=>row?`<h4>${n}</h4><table>${Object.entries(row).filter(([c])=>c!=="key").map(([c,v])=>`<tr><td>${esc(c)}</td><td>${esc(v)}</td></tr>`).join("")}</table>`:"").join("")}
  <details><summary>Extração (campos e páginas)</summary><table>${r.fields.map(f=>`<tr><td>${esc(f.f)}</td><td>${esc(f.v)} <span class="meta">p. ${esc(f.p)}</span></td></tr>`).join("")}</table></details></div>`;}
load();
</script></body></html>"""

if __name__ == "__main__":
    if sys.argv[1:] == ["verify"]:
        verify()
    else:
        srv = ThreadingHTTPServer(("127.0.0.1", 8767), H)
        print("Synthesis check at http://127.0.0.1:8767  (Ctrl+C to stop; decisions in", DEC + ")")
        webbrowser.open("http://127.0.0.1:8767")
        srv.serve_forever()
