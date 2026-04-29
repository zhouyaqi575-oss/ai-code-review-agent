from utils.llm import ask_llm


def validate_fix(old_code, new_code):
    prompt = f'''
请验证修复后的代码是否解决问题。

原始代码：
{old_code}

修复后代码：
{new_code}

请分析：
1. 是否修复成功
2. 是否引入新问题
3. 最终建议
'''

    return ask_llm(prompt)
