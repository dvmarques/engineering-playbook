#!/usr/bin/env python3
"""Gera e verifica as representações SVG e os links relativos da documentação."""

import argparse
import re
import subprocess
import tempfile
from pathlib import Path
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
DIAGRAMS = ROOT / "diagrams"
CONFIG = ROOT / "tools/docs/mermaid.json"
# Mermaid CLI 12.0.1, imagem oficial linux/amd64 fixada por digest.
IMAGE = "minlag/mermaid-cli@sha256:ecf9db4680b863c12754926f01f91c0b405e6be364d32c7320be9787be0d81a1"
LINK = re.compile(r"!?\[[^\]\n]+\]\(([^\s)]+)(?:\s+\"[^\"]*\")?\)")
FENCE = re.compile(r"^\s*\x60{3,}.*$")


CSS_URL = re.compile(r"\burl\s*\(\s*(?:\"([^\"]*)\"|'([^']*)'|([^)]*))\s*\)", re.IGNORECASE)
LOCAL_FRAGMENT = re.compile(r"#[A-Za-z0-9_.:-]+")
CSS_COMMENT = re.compile(r"/\*.*?\*/", re.DOTALL)


def validate_css(value, path):
    """Aceita referências URL apenas a fragmentos locais do próprio SVG."""
    # A saída esperada do renderizador não depende de escapes CSS.
    # Rejeitá-los evita que nomes de funções e at-rules sejam ofuscados.
    css = CSS_COMMENT.sub("", value)
    if "\\" in css or "/*" in css or re.search(r"@\s*import\b", css, re.IGNORECASE):
        raise ValueError(f"CSS não permitido em {path.name}: escape, comentário incompleto ou import")
    for match in CSS_URL.finditer(css):
        target = next(group for group in match.groups() if group is not None).strip()
        if not LOCAL_FRAGMENT.fullmatch(target):
            raise ValueError(f"URL não local em {path.name}: {target}")
    if re.search(r"\burl\s*\(", CSS_URL.sub("", css), re.IGNORECASE):
        raise ValueError(f"URL CSS inválida em {path.name}")


def validate_svg(path):
    """Valida o subconjunto de SVG esperado da geração local; não é sanitizador geral."""
    root = ET.parse(path).getroot()
    if root.tag.rsplit("}", 1)[-1] != "svg" or not root.attrib.get("viewBox"):
        raise ValueError(f"SVG inválido: {path.name}")
    for element in root.iter():
        name = element.tag.rsplit("}", 1)[-1]
        if name in {"script", "foreignObject"}:
            raise ValueError(f"Elemento não permitido em {path.name}: {name}")
        if name == "style":
            validate_css("".join(element.itertext()), path)
        for key, value in element.attrib.items():
            attr = key.rsplit("}", 1)[-1].lower()
            if attr.startswith("on") or (attr in {"href", "src"} and not LOCAL_FRAGMENT.fullmatch(value)):
                raise ValueError(f"Referência ativa ou externa em {path.name}: {attr}")
            # CSS inline e atributos de apresentação podem conter url().
            if attr == "style" or attr in {"fill", "stroke", "filter", "mask", "clip-path", "marker", "marker-start", "marker-mid", "marker-end", "cursor"}:
                validate_css(value, path)


def render(source, output):
    subprocess.run(
        [
            "docker", "run", "--rm", "--platform", "linux/amd64", "--network", "none",
            "-v", f"{source.parent}:/data/input:ro",
            "-v", f"{CONFIG.parent}:/data/config:ro",
            "-v", f"{output.parent}:/data/output",
            IMAGE, "-i", f"/data/input/{source.name}", "-o", f"/data/output/{output.name}",
            "-c", "/data/config/mermaid.json", "-b", "white", "--svgId", source.stem,
        ],
        check=True,
    )
    validate_svg(output)


def relative_links():
    """Valida destinos locais em links Markdown fora de blocos cercados."""
    errors = []
    count = 0
    for document in sorted(ROOT.rglob("*.md")):
        if any(p in {".git", "node_modules"} for p in document.relative_to(ROOT).parts):
            continue
        fenced = False
        for number, line in enumerate(document.read_text(encoding="utf-8").splitlines(), 1):
            if FENCE.match(line):
                fenced = not fenced
                continue
            if fenced:
                continue
            for match in LINK.finditer(line):
                url = urlsplit(match.group(1).strip("<>"))
                if url.scheme or url.netloc or not url.path:
                    continue
                destination = (document.parent / unquote(url.path)).resolve()
                count += 1
                if not destination.is_relative_to(ROOT) or not destination.exists():
                    errors.append(f"{document.relative_to(ROOT)}:{number}: {match.group(1)}")
        if fenced:
            errors.append(f"{document.relative_to(ROOT)}: bloco de código não fechado")
    if errors:
        raise ValueError("Links ou blocos inválidos:\n" + "\n".join(errors))
    print(f"Links relativos válidos: {count}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--generate", action="store_true")
    group.add_argument("--check", action="store_true")
    args = parser.parse_args()
    sources = sorted(DIAGRAMS.glob("*.mmd"))
    if not sources:
        raise ValueError("Nenhuma fonte Mermaid encontrada")
    orphaned = {p.stem for p in DIAGRAMS.glob("*.svg")} - {p.stem for p in sources}
    if orphaned:
        raise ValueError(f"SVGs sem fonte: {sorted(orphaned)}")
    subprocess.run(["docker", "pull", "--platform", "linux/amd64", IMAGE], check=True)
    with tempfile.TemporaryDirectory() as temporary:
        directory = Path(temporary)
        # A imagem oficial roda sem root; o diretório temporário recebe apenas imagens.
        directory.chmod(0o777)
        for source in sources:
            generated = directory / source.with_suffix(".svg").name
            target = source.with_suffix(".svg")
            render(source, generated)
            data = generated.read_bytes()
            if args.generate:
                target.write_bytes(data)
            elif not target.is_file() or target.read_bytes() != data:
                raise ValueError(f"SVG ausente ou desatualizado: {target.relative_to(ROOT)}. Execute --generate.")
            print(f"Diagrama validado: {source.name}")
    relative_links()
    print(f"Diagramas validados: {len(sources)}")


if __name__ == "__main__":
    main()
