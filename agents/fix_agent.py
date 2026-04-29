from utils.llm import ask_llm


def generate_fix(code, reports):
    prompt = f'''
原始代码：
{code}

审查报告：
{reports}

请生成修复后的完整代码。
'''

    return ask_llm(prompt)
