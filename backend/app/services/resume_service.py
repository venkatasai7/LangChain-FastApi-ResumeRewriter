from app.llm.provider import LLMRouter
from app.utils.prompt_loader import load_prompt
import json


def generate_resume(jd_json: dict):

    prompt_template = load_prompt("resume_rewrite.txt")

    prompt = prompt_template.replace(
        "{{JD_JSON}}",
        json.dumps(jd_json)
    )

    latex = LLMRouter().generate(prompt)

    return latex