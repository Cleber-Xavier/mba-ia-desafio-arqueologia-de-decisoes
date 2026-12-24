"""Confere as ADRs de docs/adrs/ contra o git e as fontes. Só leitura.

Uso, na raiz do repositório: python docs/adrs/mapeamento/verificar_adrs.py
Sai com código 0 se não houver erro. Não avalia motivos: isso é revisão humana.
"""
import re
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

PASTA = Path("docs/adrs")
STATUS = {"Proposed", "Accepted", "Rejected", "Deprecated", "Superseded"}
SECOES = ["## Contexto", "## Opções consideradas", "## Decisão", "## Consequências",
          "### Positivas", "### Negativas", "## Evidências"]
PARES = {"supersedes": "superseded by", "superseded by": "supersedes",
         "amends": "amended by", "amended by": "amends", "relates to": "relates to"}
# Citados nas ADRs sem serem arquivos do repositório
NAO_SAO_ARQUIVOS = {"tymon/jwt-auth", "storage/app/anexos", "storage/framework/sessions"}


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True, encoding="utf-8")


def normal(texto):
    return re.sub(r"[\s`*>]+", " ", texto).lower().strip(" .,;:")


rastros = [*Path("contexto").rglob("*.md"), Path("docs/ARQUITETURA.md"),
           *Path("docs/postmortems").glob("*.md")]
bruto = " ".join(p.read_text(encoding="utf-8") for p in rastros)
fontes = normal(bruto + " " + git("log", "-p", "--format=%s", "683762f").stdout)

erros, relacoes, datas = [], {}, []
totais = {"hashes": 0, "caminhos": 0, "citações": 0, "Needs Input": 0}
arquivos = sorted(PASTA.glob("ADR-*.md"))

if not 8 <= len(arquivos) <= 16:
    erros.append(f"quantidade fora da faixa: {len(arquivos)}")

for i, arq in enumerate(arquivos, 1):
    t = arq.read_text(encoding="utf-8")
    num = arq.name[4:7]

    def erro(msg, n=num):
        erros.append(f"ADR-{n}: {msg}")

    if not re.fullmatch(r"ADR-\d{3}-[a-z0-9]+(-[a-z0-9]+)*\.md", arq.name) or int(num) != i:
        erro(f"nome ou numeração: {arq.name}")
    if not t.startswith(f"# ADR-{num}: "):
        erro("título não traz o número")
    st = re.search(r"\*\*Status:\*\* (.+)", t)
    if not st or st[1].strip() not in STATUS:
        erro("status inválido")
    for s in SECOES:
        if s not in t:
            erro(f"falta a seção {s}")

    hashes = set(re.findall(r"`([0-9a-f]{7,40})`", t))
    commits = set()
    for h in hashes:
        if git("cat-file", "-e", h).returncode or git("merge-base", "--is-ancestor", h, "HEAD").returncode:
            erro(f"hash fora do histórico: {h}")
        else:
            commits.add(git("log", "-1", "--date=short", "--format=%ad", h).stdout.strip())
    for h, d in re.findall(r"`([0-9a-f]{7})`[ ,(]{1,3}(20\d\d-\d\d-\d\d)", t):
        real = git("log", "-1", "--date=short", "--format=%ad", h).stdout.strip()
        if real != d:
            erro(f"{h} é de {real}, não de {d}")

    caminhos = set(re.findall(r"`([\w.\-]+(?:/[\w.\-]+)+)`", t)) - NAO_SAO_ARQUIVOS
    for c in caminhos:
        if not git("log", "HEAD", "--oneline", "--", c).stdout:
            erro(f"caminho sem histórico: {c}")
        elif not Path(c).exists() and not any(c in l and "só no histórico" in l for l in t.splitlines()):
            erro(f"caminho fora do HEAD sem aviso: {c}")
    if not hashes or not caminhos:
        erro("falta hash ou caminho")

    dt = re.search(r"\*\*Data:\*\* (\d{4}-\d\d-\d\d)", t)
    if not dt:
        erro("data ausente ou fora do formato")
    else:
        datas.append(dt[1])
        if dt[1] not in commits and dt[1] not in bruto:
            erro("data não coincide com commit nem rastro")

    citacoes = re.findall(r'"([^"\n]{5,})"', t)
    for q in citacoes:
        if normal(q) not in fontes:
            erro(f'citação não encontrada: "{q}"')
    for link in re.findall(r"\]\(([^)#]+\.md)", t):
        if not (PASTA / link).exists():
            erro(f"link quebrado: {link}")

    cab = t.split("## Contexto")[0]
    relacoes[num] = set(re.findall(
        r"(supersedes|superseded by|amends|amended by|depends on|relates to) \[ADR-(\d{3})\]", cab))
    if (st and st[1].strip() == "Superseded") != any(r == "superseded by" for r, _ in relacoes[num]):
        erro("status Superseded e relação não combinam")
    totais["hashes"] += len(hashes)
    totais["caminhos"] += len(caminhos)
    totais["citações"] += len(citacoes)
    totais["Needs Input"] += t.count("Needs Input")

if datas != sorted(datas):
    erros.append("numeração fora da ordem das datas")
for a, rels in relacoes.items():
    for r, b in rels:
        if r in PARES and (PARES[r], a) not in relacoes.get(b, set()):
            erros.append(f"ADR-{a} {r} ADR-{b}: falta o lado da ADR-{b}")

print(f"{len(arquivos)} ADRs | " + " | ".join(f"{k}: {v}" for k, v in totais.items()))
for a, rels in relacoes.items():
    for r, b in sorted(rels):
        print(f"  ADR-{a} {r} ADR-{b}")
print("\n".join(erros) if erros else "Nenhum erro.")
sys.exit(1 if erros else 0)
