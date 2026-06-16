import subprocess
from pathlib import Path

def generate_pdf(latex: str, output_dir: str = "outputs", filename: str = "resume"):
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    tex_path = Path(output_dir) / f"{filename}.tex"
    pdf_path = Path(output_dir) / f"{filename}.pdf"

    # write .tex
    tex_path.write_text(latex, encoding="utf-8")

    # run tectonic
    subprocess.run([
        "tectonic",
        str(tex_path),
        "--outdir",
        output_dir
    ], check=True)

    return str(pdf_path)