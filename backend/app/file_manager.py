from pathlib import Path
from datetime import datetime
import subprocess


OUTPUT_DIR = Path("outputs")


def create_job_folder(company: str, role: str):
    today = datetime.today().strftime("%Y-%m-%d")

    folder_name = f"{company} - {role} - {today}"

    job_folder = OUTPUT_DIR / folder_name

    job_folder.mkdir(parents=True, exist_ok=True)

    return job_folder


def save_latex_file(job_folder, latex_content):
    tex_file = job_folder / "resume.tex"

    tex_file.write_text(
        latex_content,
        encoding="utf-8"
    )

    return tex_file


def compile_pdf(tex_file):
    subprocess.run(
        [
            "tectonic",
            str(tex_file)
        ],
        check=True
    )