from utils.llm import ask_llm


def analyze_bug(code):
    prompt = f'''
请分析以下代码中的潜在 Bug。

代码：
{code}

请输出：
1. Bug 位置
2. Bug 原因
3. 修复建议
'''

    return ask_llm(prompt)
