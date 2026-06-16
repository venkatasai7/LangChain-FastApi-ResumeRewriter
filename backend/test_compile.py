from app.file_manager import (
    create_job_folder,
    save_latex_file,
    compile_pdf
)

latex = r"""
\documentclass{article}
\begin{document}

Hello Resume Builder

\end{document}
"""

folder = create_job_folder(
    "TestCompany",
    "TestRole"
)

tex_file = save_latex_file(
    folder,
    latex
)

compile_pdf(tex_file)

print("PDF Generated")