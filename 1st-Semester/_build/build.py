"""Gera HTML, PDF (Chrome headless) e DOCX (Word via COM, ou LibreOffice fora do Windows) a partir dos ficheiros Markdown em src/.

Uso:  python build.py            (tudo)
      python build.py ESR        (só um curso)
Requisitos: biblioteca Python `markdown`, Google Chrome ou Chromium, e Microsoft Word (Windows) ou
LibreOffice (outros sistemas) para DOCX. A variável de ambiente CHROME indica outro executável.
"""
import base64, os, re, sys, subprocess, shutil, html as H
from pathlib import Path
import markdown

BUILD = Path(__file__).resolve().parent
OUT = BUILD.parent
SRC = BUILD / "src"
TMP = BUILD / "tmp"
CHROME = (os.environ.get("CHROME")
          or next(filter(None, map(shutil.which, ("google-chrome-stable", "google-chrome", "chromium"))), None)
          or r"C:\Program Files\Google\Chrome\Application\chrome.exe")
CSS = (BUILD / "style.css").read_text(encoding="utf-8")

TAGS = {
    "{{E}}": '<span class="tag p-e">ESSENCIAL</span>',
    "{{I}}": '<span class="tag p-i">IMPORTANTE</span>',
    "{{C}}": '<span class="tag p-c">COMPLEMENTAR</span>',
    "{{EXP}}": '<span class="tag ev-exp">EXPLÍCITO NAS FONTES</span>',
    "{{PAD}}": '<span class="tag ev-pad">PADRÃO OBSERVADO</span>',
    "{{INF}}": '<span class="tag ev-inf">INFERÊNCIA</span>',
    "{{COMP}}": '<span class="tag ev-comp">CONHECIMENTO COMPLEMENTAR</span>',
}
LABELS = {
    "def": "📘 Definição · ", "ex": "🧪 Exemplo · ", "warn": "⚠️ Atenção · ",
    "exer": "✏️ Exercício · ", "obj": "🎯 Objetivos · ", "src": "📄 Fontes · ",
    "conf": "⚖️ Discrepância entre fontes · ", "key": "🔑 A reter · ",
    "method": "🧭 Método · ", "inf": "🔮 Inferência (não é certeza) · ",
    "miss": "❓ Em falta / não verificável · ",
}
LEGEND = ('<div class="legend"><b>Legenda.</b> Prioridade: {{E}} {{I}} {{C}} · '
          'Origem da afirmação: {{EXP}} {{PAD}} {{INF}} {{COMP}} · '
          'Caixas: 📘 definição · 🧪 exemplo · ⚠️ armadilha · ✏️ exercício · 🔑 a reter · ⚖️ discrepância · ❓ em falta.</div>')

JS = r"""
document.addEventListener('DOMContentLoaded',()=>{
  const m=document.querySelector('main'); let sec=null;
  for(const el of [...m.children]){
    if(el.tagName==='H1'||el.classList.contains('cover')){sec=null;continue}
    if(el.tagName==='H2'){sec=document.createElement('section');sec.className='collapsible';el.before(sec);sec.append(el);
      el.title='Clique para recolher/expandir';el.addEventListener('click',e=>e.currentTarget.parentElement.classList.toggle('closed'));continue}
    if(sec) sec.append(el);
  }
  const all=(f)=>document.querySelectorAll('section.collapsible').forEach(f);
  document.getElementById('b-exp').onclick=()=>all(s=>s.classList.remove('closed'));
  document.getElementById('b-col').onclick=()=>all(s=>s.classList.add('closed'));
  document.getElementById('b-sol').onclick=()=>document.querySelectorAll('details.sol').forEach(d=>d.open=true);
  document.getElementById('b-hid').onclick=()=>document.querySelectorAll('details.sol').forEach(d=>d.open=false);
  const reveal=()=>{const t=document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if(t){let p=t.closest('section.collapsible');if(p)p.classList.remove('closed');
      if(t.tagName==='H2'&&t.parentElement.classList.contains('collapsible'))t.parentElement.classList.remove('closed');t.scrollIntoView();}};
  window.addEventListener('hashchange',reveal); reveal();
});
"""


def preprocess(text: str) -> str:
    for k, v in TAGS.items():
        text = text.replace(k, v)
    return text


def convert(text: str):
    md = markdown.Markdown(
        extensions=["admonition", "tables", "attr_list", "md_in_html", "toc", "fenced_code", "sane_lists", "def_list"],
        extension_configs={"toc": {"toc_depth": "1-3"}},
    )
    body = md.convert(preprocess(text))

    def lab(m):
        kind = m.group(1).split()[0]
        return m.group(0) + LABELS.get(kind, "")
    body = re.sub(r'<div class="admonition ([\w ]+)">\s*<p class="admonition-title">', lab, body)
    return body, md.toc_tokens


def toc_html(tokens, depth=1, maxdepth=2):
    if not tokens or depth > maxdepth:
        return ""
    out = ["<ul>"]
    for t in tokens:
        out.append(f'<li><a href="#{t["id"]}">{t["name"]}</a>{toc_html(t["children"], depth + 1, maxdepth)}</li>')
    out.append("</ul>")
    return "".join(out)


def resolve_vars(css: str) -> str:
    """Word não entende variáveis CSS: substitui var(--x) pelo valor."""
    vars_ = dict(re.findall(r"--([\w-]+):\s*([^;]+);", css))
    return re.sub(r"var\(--([\w-]+)\)", lambda m: vars_.get(m.group(1), "inherit"), css)


def page(title, subtitle, kicker, body, tokens, mode, header=""):
    cover = (f'<div class="cover"><div class="k">{H.escape(kicker)}</div>'
             f'<div class="t">{H.escape(title)}</div><div class="s">{subtitle}</div></div>')
    legend = preprocess(LEGEND)
    if mode == "web":
        nav = ('<nav class="toc"><div class="tools noprint">'
               '<button id="b-exp">Expandir tudo</button><button id="b-col">Recolher tudo</button>'
               '<button id="b-sol">Mostrar soluções</button><button id="b-hid">Esconder soluções</button></div>'
               f'<b>Índice</b>{toc_html(tokens, maxdepth=2)}</nav>')
        return (f'<!DOCTYPE html><html lang="pt"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
                f'<title>{H.escape(title)}</title><style>{CSS}</style><script>{JS}</script></head>'
                f'<body><div class="layout">{nav}<div class="content"><main>{cover}{legend}{body}</main></div></div></body></html>')
    # print / docx: tudo aberto (as soluções continuam numa secção separada das perguntas)
    body = re.sub(r"<details(?![^>]*\bopen\b)", "<details open", body)
    toc = f'<div class="printtoc"><h2 class="noword">Índice</h2>{toc_html(tokens, maxdepth=2)}</div>'
    pagecss = ('@page{size:A4;margin:16mm 15mm 18mm 15mm;'
               '@bottom-center{content:"Página " counter(page) " de " counter(pages);font:8.5pt Segoe UI,sans-serif;color:#667}'
               f'@top-right{{content:"{header}";font:8pt Segoe UI,sans-serif;color:#889}}}}'
               '.printtoc ul{list-style:none;padding-left:1rem}.printtoc>ul{padding-left:0}.printtoc a{color:inherit;text-decoration:none}'
               '.printtoc{break-after:page}')
    css = CSS + pagecss
    if mode == "docx":
        css = resolve_vars(css)
        body = body  # SVG tratado em to_docx_html
    return (f'<!DOCTYPE html><html lang="pt"><head><meta charset="utf-8"><title>{H.escape(title)}</title>'
            f'<style>{css}</style></head><body><main>{cover}{legend}{toc}{body}</main></body></html>')


def svgs_to_files(doc_html: str, stem: str) -> str:
    """Para o Word: extrai SVG inline para ficheiros e referencia-os com <img>."""
    n = [0]

    def rep(m):
        n[0] += 1
        f = TMP / f"{stem}_fig{n[0]}.svg"
        svg = m.group(0)
        if "xmlns=" not in svg[:200]:
            svg = svg.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"', 1)
        f.write_text(svg, encoding="utf-8")
        w = re.search(r'width="(\d+)"', svg)
        wattr = f' width="{min(int(w.group(1)), 620)}"' if w else ""
        return f'<img src="{f.name}"{wattr}>'
    return re.sub(r"<svg.*?</svg>", rep, doc_html, flags=re.S)


def chrome_pdf(html_path: Path, pdf_path: Path):
    # Perfil e ficheiro temporários em disco local (o Chrome falha em pastas do Google Drive)
    import tempfile, os
    local = Path(tempfile.gettempdir()) / "mei_study_build"
    local.mkdir(exist_ok=True)
    tmp_html = local / html_path.name
    shutil.copy(html_path, tmp_html)
    for f in html_path.parent.glob("*.svg"):
        shutil.copy(f, local / f.name)
    tmp_pdf = local / pdf_path.name
    if tmp_pdf.exists():
        tmp_pdf.unlink()
    args = [CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--generate-pdf-document-outline",
            f"--user-data-dir={local / 'chrome-profile'}", f"--print-to-pdf={tmp_pdf}", tmp_html.as_uri()]
    subprocess.run(args, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
    # o chrome.exe pode devolver antes de o PDF estar escrito: esperar até o tamanho estabilizar
    import time
    last, stable = -1, 0
    for _ in range(240):
        time.sleep(0.5)
        size = tmp_pdf.stat().st_size if tmp_pdf.exists() else -1
        if size > 1000 and size == last:
            stable += 1
            if stable >= 3:
                break
        else:
            stable = 0
        last = size
    if not tmp_pdf.exists() or tmp_pdf.stat().st_size < 1000:
        raise RuntimeError(f"PDF falhou: {pdf_path}")
    shutil.copy(tmp_pdf, pdf_path)


DOCX_JOBS = []


def queue_docx(html_path: Path, docx_path: Path):
    DOCX_JOBS.append((html_path, docx_path))


def soffice_docx(html_path: Path, docx_path: Path):
    """Sem Word: LibreOffice. As figuras vão como PNG embutido, porque ele não embute os SVG ligados."""
    text = html_path.read_text(encoding="utf-8")

    def png(m):
        svg = html_path.parent / m.group(1)
        size = re.search(r'width="(\d+)" height="(\d+)"', svg.read_text(encoding="utf-8"))
        w, h = map(int, size.groups())
        out = svg.with_suffix(".png")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
                        f"--window-size={w},{h}", f"--screenshot={out}", svg.as_uri()],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
        sw = min(w, 620)
        data = base64.b64encode(out.read_bytes()).decode()
        return f'<img src="data:image/png;base64,{data}" width="{sw}" height="{round(h * sw / w)}">'
    text = re.sub(r'<img src="([^"]+\.svg)"[^>]*>', png, text)
    # o importador HTML do LibreOffice ignora bordas e fundos em CSS de <div>: passa-os para tabelas
    text = re.sub(r"<summary>.*?</summary>", "", text)
    text = re.sub(r"<figure[^>]*>(.*?)</figure>", r'<p align="center">\1</p>', text, flags=re.S)
    text = re.sub(r"<figcaption>(.*?)</figcaption>", r"<br><i>\1</i>", text, flags=re.S)
    text = re.sub(r'<p class="admonition-title">(.*?)</p>', r"<p><b>\1</b></p>", text, flags=re.S)
    text = re.sub(r'<div class="t">(.*?)</div>', r'<p><font size="7"><b>\1</b></font></p>', text)
    text = text.replace("<table>", '<table border="1" cellspacing="0" cellpadding="4" width="100%">')
    boxes = {"def": "#eef4ff", "ex": "#ecf8f1", "warn": "#fff3ea", "obj": "#e9f7f8", "key": "#fff9e0",
             "conf": "#fff0f2", "exer": "#f4efff", "src": "#f3f4f6"}
    text = re.sub(r'<div class="admonition (\w+)">(.*?)</div>',
                  lambda m: (f'<table border="1" cellspacing="0" cellpadding="6" width="100%"><tr>'
                             f'<td bgcolor="{boxes.get(m.group(1), "#fafafa")}">{m.group(2)}</td></tr></table>'),
                  text, flags=re.S)
    # sem um parágrafo entre elas, tabelas seguidas fundem-se numa só
    text = text.replace("</table>", '</table><p><font size="1">&nbsp;</font></p>')
    src = TMP / f"{docx_path.stem}.html"
    src.write_text(text, encoding="utf-8")
    subprocess.run(["soffice", f"-env:UserInstallation={(TMP / 'lo-profile').as_uri()}", "--headless",
                    "--infilter=HTML (StarWriter)", "--convert-to", "docx:MS Word 2007 XML",
                    "--outdir", str(docx_path.parent), str(src)],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
    print("DOCX ok:", docx_path.name)


def run_docx_jobs():
    if not DOCX_JOBS:
        return
    if not shutil.which("powershell"):
        for h, d in DOCX_JOBS:
            soffice_docx(h, d)
        return
    lines = ['$ErrorActionPreference="Stop"', '$w = New-Object -ComObject Word.Application', '$w.Visible=$false', '$w.DisplayAlerts=0']
    for h, d in DOCX_JOBS:
        lines += [
            f'$d=$w.Documents.Open("{h}",$false,$true)',
            # embutir imagens ligadas (SVG) no próprio documento
            'foreach($s in $d.InlineShapes){ if($s.LinkFormat -ne $null){ try{$s.LinkFormat.SavePictureWithDocument=$true; $s.LinkFormat.BreakLink()}catch{} } }',
            f'$d.SaveAs2("{d}",16)', '$d.Close(0)', f'Write-Output "DOCX ok: {d.name}"']
    lines += ['$w.Quit()', '[System.Runtime.InteropServices.Marshal]::ReleaseComObject($w) | Out-Null']
    ps = TMP / "make_docx.ps1"
    ps.write_text("\ufeff" + "\n".join(lines), encoding="utf-8")
    r = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(ps)], capture_output=True, text=True, timeout=900)
    print(r.stdout.strip())
    if r.returncode != 0:
        print(r.stderr)
        raise RuntimeError("DOCX falhou")


def split_parts(text):
    """Divide o Markdown em partes por títulos de nível 1 ('# A. ...')."""
    parts = {}
    chunks = re.split(r"(?m)^(?=# )", text)
    for c in chunks:
        m = re.match(r"# ([A-Z])\.", c)
        if m:
            parts[m.group(1)] = c
    return parts


def build_doc(md_text, title, subtitle, kicker, header, out_dir: Path, stem, formats):
    out_dir.mkdir(parents=True, exist_ok=True)
    body, tokens = convert(md_text)
    produced = []
    if "html" in formats:
        p = out_dir / f"{stem}.html"
        p.write_text(page(title, subtitle, kicker, body, tokens, "web"), encoding="utf-8")
        produced.append(p)
    if "pdf" in formats:
        ph = TMP / f"{stem}_print.html"
        ph.write_text(page(title, subtitle, kicker, body, tokens, "print", header), encoding="utf-8")
        p = out_dir / f"{stem}.pdf"
        chrome_pdf(ph, p)
        produced.append(p)
    if "docx" in formats:
        dh = TMP / f"{stem}_word.html"
        dh.write_text(svgs_to_files(page(title, subtitle, kicker, body, tokens, "docx", header), stem), encoding="utf-8")
        p = out_dir / f"{stem}.docx"
        queue_docx(dh, p)
        produced.append(p)
    for p in produced:
        print("  ->", p.relative_to(OUT))


COURSES = {
    "ESR": ("Engenharia de Serviços em Rede", "Exame: segunda-feira, 14/12/2026, 17:00–20:00"),
    "DAA": ("Dados e Aprendizagem Automática", "Exame: quarta-feira, 16/12/2026, 09:00–12:00"),
    "RAS": ("Requisitos e Arquiteturas de Software", "Exame/teste: sexta-feira, 18/12/2026, 16:00–19:00"),
    "EG": ("Engenharia Gramatical", "Teste: terça-feira, 05/01/2027, 14:00–16:00"),
}
GENERATED = {"EG": "19/12/2026"}  # os outros: 07/12/2026


def build_course(code):
    name, when = COURSES[code]
    text = (SRC / f"{code}.md").read_text(encoding="utf-8")
    parts = split_parts(text)
    od = OUT / code
    print(f"[{code}]")
    build_doc(text, f"{code} — Guia de Estudo", f"{name} · {when}", f"MEI · Dossier de estudo · gerado a {GENERATED.get(code, '07/12/2026')}",
              f"{code} · Guia de estudo", od, f"{code}_STUDY_GUIDE", ("html", "pdf", "docx"))
    exam = parts["D"] + "\n" + parts.get("E", "")
    build_doc(exam, f"{code} — Análise de Exames", f"{name} · {when}", "MEI · Análise de provas anteriores + preparação ativa",
              f"{code} · Análise de exames", od, f"{code}_EXAM_ANALYSIS", ("pdf",))
    build_doc(parts["F"], f"{code} — Revisão Rápida", f"{name} · {when}", "MEI · Fichas de revisão",
              f"{code} · Revisão rápida", od, f"{code}_QUICK_REVISION", ("pdf",))


def build_overview():
    text = (SRC / "STUDY_OVERVIEW.md").read_text(encoding="utf-8")
    print("[OVERVIEW]")
    build_doc(text, "Visão Geral do Estudo — Exames MEI", "ESR 14/12 · DAA 16/12 · RAS 18/12/2026",
              "MEI · 7 a 18 de dezembro de 2026", "Visão geral", OUT, "STUDY_OVERVIEW", ("pdf", "docx"))


def build_extras():
    """Versões HTML navegáveis do plano e do inventário (os .md continuam a ser a fonte)."""
    print("[EXTRAS]")
    for stem, title, kicker in (("study_plan", "Plano de Estudo", "MEI · 7 a 18 de dezembro de 2026"),
                                ("source_inventory", "Inventário das Fontes", "MEI · materiais analisados")):
        text = (OUT / f"{stem}.md").read_text(encoding="utf-8")
        text = re.sub(r"(?m)^# [^\n]*\n?", "", text, count=1)  # o título vai para a capa
        build_doc(text, title, "Gerado a 07/12/2026", kicker, title, OUT, stem, ("html",))


if __name__ == "__main__":
    TMP.mkdir(exist_ok=True)
    want = sys.argv[1:] or ["ESR", "DAA", "RAS", "EG", "OVERVIEW", "EXTRAS"]
    for w in want:
        if w == "OVERVIEW":
            build_overview()
        elif w == "EXTRAS":
            build_extras()
        else:
            build_course(w)
    run_docx_jobs()
