from agents.bug_agent import analyze_bug
from agents.style_agent import analyze_style
from agents.performance_agent import analyze_performance
from agents.fix_agent import generate_fix
from agents.validation_agent import validate_fix


class Coordinator:

    def run(self, code):

        print("开始 Bug 分析...")
        bug_report = analyze_bug(code)

        print("开始代码规范分析...")
        style_report = analyze_style(code)

        print("开始性能分析...")
        perf_report = analyze_performance(code)

        reports = f'''
BUG REPORT:
{bug_report}

STYLE REPORT:
{style_report}

PERFORMANCE REPORT:
{perf_report}
'''

        print("生成修复代码...")
        fixed_code = generate_fix(code, reports)

        print("验证修复结果...")
        validation = validate_fix(code, fixed_code)

        return {
            "bug_report": bug_report,
            "style_report": style_report,
            "performance_report": perf_report,
            "fixed_code": fixed_code,
            "validation": validation
        }
