from pathlib import Path
import hashlib
import json
import platform
import shutil
import subprocess
import sys
import tempfile
import datetime
import re

from exportar_html import exportar_html

import nbformat
import pandas as pd
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "código" / "trabalho_ML.ipynb"
def snapshot(path):
    return {p.relative_to(path).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in path.rglob("*") if p.is_file()}
def run():
    start = datetime.datetime.now(datetime.timezone.utc).isoformat()
    manifest = json.loads((ROOT / "código" / "manifesto_fontes.json").read_text(encoding="utf-8"))
    expected = {f["ficheiro_original"]: f["sha256"] for f in manifest}
    assert len(expected) == 51 and snapshot(ROOT / "dados") == expected
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        shutil.copytree(ROOT / "dados", work / "dados")
        shutil.copytree(ROOT / "código", work / "código")
        assert not (work / "resultados").exists()
        nb = nbformat.read(work / "código" / NOTEBOOK.name, as_version=4)
        NotebookClient(nb, timeout=3600, kernel_name="python3",
                       resources={"metadata": {"path": str(work / "código")}}).execute()
        # Confirmar que os gráficos foram gerados pelas células durante esta execução.
        assert not any(
            re.search(r"!\[[^\]]*\]\(", c.source) or c.get("attachments")
            for c in nb.cells if c.cell_type == "markdown"
        ), "Foram encontradas imagens importadas em Markdown."
        figuras_esperadas = {"etapa-02-07": 1, "etapa-02-10": 1, "etapa-02-13": 1, "etapa-02-17": 1, "etapa-02-21": 1, "etapa-03-03": 1, "etapa-03-07": 1, "etapa-03-10": 2, "etapa-03-13": 1, "etapa-03-15": 1, "etapa-04-01": 2, "etapa-04-07": 1, "etapa-04-13": 1, "etapa-04-19": 1, "etapa-05-06": 1, "etapa-05-08": 1, "etapa-05-10": 1, "etapa-05-14": 1, "etapa-05-17": 1, "etapa-06-14": 1, "etapa-06-20": 1, "etapa-06-24": 1}
        imagens_por_celula = {
            c.id: sum("image/png" in o.get("data", {}) for o in c.get("outputs", []))
            for c in nb.cells if c.cell_type == "code"
        }
        for cid, quantidade in figuras_esperadas.items():
            assert imagens_por_celula.get(cid, 0) == quantidade, (
                f"Célula {cid}: esperadas {quantidade} figuras geradas, "
                f"obtidas {imagens_por_celula.get(cid, 0)}."
            )
        assert sum(imagens_por_celula.values()) == 24
        assert not any(
            re.search(r"Image\s*\(\s*filename\s*=|\bimread\s*\(", c.source)
            for c in nb.cells if c.cell_type == "code"
        ), "O notebook ainda importa imagens de ficheiros."
        print(f"Figuras geradas diretamente: {sum(imagens_por_celula.values())}.")
        assert snapshot(work / "dados") == expected
        assert snapshot(ROOT / "dados") == expected
        assert (work / "resultados" / "dados_reconstruidos" / "painel_indicadores.csv").is_file()
        # Comparison against the independently preserved pre-reorganization reference.
        ref = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "resultados" / "dados_reconstruidos"
        for name in ("painel_indicadores.csv", "dados_brutos_mensais.csv", "dados_brutos_anuais.csv"):
            actual = pd.read_csv(work / "resultados" / "dados_reconstruidos" / name)
            reference = pd.read_csv(ref / name)
            pd.testing.assert_frame_equal(actual, reference, rtol=1e-10, atol=1e-10)
        # Compare core results before publishing, with tolerance for platform differences.
        for rel in ("tabelas/04_modelos/01_coeficientes.csv",
                    "tabelas/04_modelos/16_r2_parcial.csv",
                    "tabelas/06_sarima/09_metricas_teste.csv"):
            actual = pd.read_csv(work / "resultados" / rel)
            reference = pd.read_csv(ROOT / "resultados" / rel)
            pd.testing.assert_frame_equal(actual, reference, rtol=1e-4, atol=1e-6)
        outputs = work / "resultados"
        # Exportar o HTML a partir dos outputs produzidos nesta execução.
        exportar_html(nb, outputs / "trabalho_ML.html", sum(imagens_por_celula.values()))
        nbformat.write(nb, NOTEBOOK)
        (outputs / "verificacao_execucao.json").write_text(json.dumps({
            "estado": "concluido", "inicio_utc": start,
            "fim_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "python": platform.python_version(),
            "fontes_verificadas": len(expected), "originais_inalterados": True,
            "executado_sem_resultados_previos": True, "comparacao_csv": "conforme",
            "comparacao_resultados_principais": "conforme",
            "notebook": "código/trabalho_ML.ipynb",
            "sha256_notebook": hashlib.sha256(NOTEBOOK.read_bytes()).hexdigest(),
            "celulas_codigo": sum(c.cell_type == "code" for c in nb.cells),
            "graficos_gerados_no_notebook": sum(imagens_por_celula.values()),
            "imagens_importadas": 0,
            "html_autonomo_graficos": True,
            "erros": 0
        }, ensure_ascii=False, indent=2), encoding="utf-8")
        # Atualizar os resultados sem apagar outros ficheiros do entregável.
        shutil.copytree(outputs, ROOT / "resultados", dirs_exist_ok=True)
    print("Validação concluída.")

if __name__ == "__main__":
    run()
