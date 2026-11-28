# 审阅输出 JSON Schema（自 SKILL.md 拆出）

> 本文件是 SKILL.md 第 5.1 步（生成 JSON）的完整字段结构。原样搬移、未改内容；
> 修改脚本（generate_*_docx.py 等）字段时**必须同步修改本文件**，两边以本文件为单一事实源。


将审阅结果保存到 `/tmp/review_result.json`，格式：

```json
{
  "title": "《XX合同》审阅报告",
  "contract_type": "买卖合同",
  "contract_profile": {"buyer_type": "company", "funding": "self", "subject": ["goods"]},
  "applicable_laws": [
    {"law": "中华人民共和国民法典", "level": "法律", "scope": "全国", "key_articles": ["470"], "why": "合同基础规范"}
  ],
  "client_name": "委托人",
  "review_date": "2026-05-24",
  "reviewer": "审阅人",
  "summary": {
    "overall_risk": "中",
    "total_issues": 5,
    "red_count": 1,
    "orange_count": 2,
    "blue_count": 5,
    "green_count": 2,
    "signability": "修改后可签",
    "brief": "整体概况（2-3句）",
    "bottom_lines": ["底线1", "底线2"],
    "negotiable": ["可协商1"],
    "max_risk": "最不利情形",
    "litigation_trend": "类案裁判趋势"
  },
  "commercial_risks": [
    {"clause": "第X条", "issue": "无法条依据的商业风险（不得混入法律问题）", "suggestion": "建议"}
  ],
  "findings": [
    {
      "id": 1,
      "category": "red",
      "clause": "第X条",
      "title": "问题概括（15字内）",
      "original_text": "原条款原文",
      "description": "详细分析",
      "basis_type": "statute",
      "legal_basis": "《法律名称》第X条：条文要点（必须是现行有效条文）",
      "case_reference": "案例及要旨，多条用\\n分隔",
      "suggestion": "修改思路",
      "revised_text": "建议修改后的完整文本",
      "risk_level": "高",
      "urgency": "必须修改"
    }
  ]
}
```

**重要**：JSON 值内部必须使用 `「」` 引号，不能用 `""` 弯引号（会被转成 ASCII 引号导致 JSON 报错）。

