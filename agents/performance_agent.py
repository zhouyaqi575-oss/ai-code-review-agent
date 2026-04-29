from utils.llm import ask_llm


def analyze_performance(code):
    prompt = f'''
请分析以下代码的性能问题。

代码：
{code}

重点：
- 时间复杂度
- 重复计算
- 内存浪费
- 可优化结构
'''

    return ask_llm(prompt)
