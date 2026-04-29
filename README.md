# AI Code Review Agent

一个基于 LLM + 多 Agent 架构的 AI 代码审查系统。

## 功能

- Bug 分析
- 代码规范检查
- 性能分析
- 自动修复建议
- 修复验证

## 启动方式

```bash
pip install -r requirements.txt
uvicorn app:app --reload
```

## API

POST `/review`

```json
{
  "code": "def add(a,b): return a+b"
}
```

## 环境变量

请设置：

```bash
OPENAI_API_KEY=your_api_key
```
