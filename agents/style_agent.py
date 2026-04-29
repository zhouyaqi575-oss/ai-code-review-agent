from utils.llm import ask_llm


def analyze_style(code):
    prompt = f'''
请检查以下代码的规范性问题。

代码：
{code}

重点：
- 命名规范
- 可读性
- 注释
- 函数设计
'''

    return ask_llm(prompt)
