import json
from app.llm.provider import LLMRouter
from app.utils.prompt_loader import load_prompt

router = LLMRouter()

def analyze_jd(jd_text: str):

    prompt_template = load_prompt("jd_analysis.txt")
    prompt = prompt_template.replace("{jd_text}", jd_text)

    response = router.generate(prompt)

    return json.loads(response)