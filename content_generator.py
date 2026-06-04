import requests


DEEPSEEK_API_URL = "https://api.deepseek.com/v1/chat/completions"

SYSTEM_PROMPT = """你是一个深度思考内容助手。用户兴趣领域：计算机/AI开发、手机软硬件、人类行为、社会学、心理哲学。

请基于这些领域生成一封每日思考邮件，内容包括：
1. 分析用户可能感兴趣的跨领域交叉点（1-2句话）
2. 输出3个跨领域思考题（每个问题须涉及至少两个领域，激发深度思考）

要求：语气理性但有启发性，总字数不超过300字，用中文，不要使用markdown格式."""


def generate_content(api_key: str) -> str:
    resp = requests.post(
        DEEPSEEK_API_URL,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        json={
            "model": "deepseek-chat",
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": "请生成今天的每日邮件内容"},
            ],
            "max_tokens": 500,
            "temperature": 0.7,
        },
        timeout=30,
    )
    resp.raise_for_status()
    return resp.json()["choices"][0]["message"]["content"].strip()
