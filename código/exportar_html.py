"""Exportar o notebook executado para HTML com figuras incorporadas."""
from pathlib import Path

from bs4 import BeautifulSoup
from nbconvert import HTMLExporter


def exportar_html(nb, destino, graficos_esperados):
    # A exportação utiliza exclusivamente os outputs do notebook em memória.
    exporter = HTMLExporter(template_name="lab")
    html, _ = exporter.from_notebook_node(nb)
    soup = BeautifulSoup(html, "html.parser")
    imagens = soup.find_all("img")
    assert len(imagens) == graficos_esperados, (
        f"Esperados {graficos_esperados} gráficos, obtidos {len(imagens)}."
    )
    assert all(
        img.get("src", "").startswith("data:image/png;base64,") for img in imagens
    ), "O HTML contém imagens que dependem de ficheiros externos."

    # Manter código e diagnósticos complementares recolhíveis.
    for cell in soup.select(".jp-CodeCell"):
        inp = cell.select_one(".jp-Cell-inputWrapper")
        if inp is not None:
            details = soup.new_tag("details", attrs={"class": "codigo"})
            summary = soup.new_tag("summary")
            summary.string = "Código Python"
            inp.wrap(details)
            details.insert(0, summary)
        if "tag_output-complementar" in cell.get("class", []):
            out = cell.select_one(".jp-Cell-outputWrapper")
            if out is not None and not out.find("img"):
                details = soup.new_tag("details", attrs={"class": "complementar"})
                summary = soup.new_tag("summary")
                summary.string = "Resultados detalhados"
                out.wrap(details)
                details.insert(0, summary)

    style = soup.new_tag("style")
    style.string = (
        "details{margin:8px 0;} summary{cursor:pointer;padding:7px;}"
        "img{max-width:100%;height:auto;} .jp-Notebook{max-width:1150px;margin:auto;}"
        "@media print{details.codigo{display:none;}}"
    )
    soup.head.append(style)
    destino = Path(destino)
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(str(soup), encoding="utf-8")
