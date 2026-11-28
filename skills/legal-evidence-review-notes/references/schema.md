# 阅卷笔录输出 JSON Schema（自 SKILL.md 拆出）

> 本文件是 SKILL.md 第 5.1 步（生成 JSON）的完整字段结构。原样搬移、未改内容；
> 修改脚本（generate_*_docx.py 等）字段时**必须同步修改本文件**，两边以本文件为单一事实源。


将阅卷结果保存到 `/tmp/review_notes.json`，格式：

```json
{
  "title": "阅卷笔录——XXX诉XXX案",
  "case_number": "（2026）XX民初XX号",
  "court": "XX人民法院",
  "case_cause": "XX纠纷",
  "reviewer_name": "阅卷律师/代理人姓名",
  "reviewer_firm": "XX律师事务所",
  "reviewer_role": "plaintiff",
  "review_date": "2026年05月28日",
  "trial_stage": "一审",
  "trial_procedure": "普通程序",
  "court_hearing": "已开庭",
  "plaintiff_name": "原告全称",
  "defendant_name": "被告全称",
  "third_parties": ["第三人全称"],
  "summary": {
    "core_facts": "（300字内核心事实摘要）",
    "total_documents": 15,
    "document_categories": {
      "诉状类": 3,
      "程序文书类": 5,
      "证据材料类": 6,
      "庭审材料类": 1
    },
    "key_events": [
      {"date": "2025-03-01", "event": "双方签订XX合同", "source": "证据1《XX合同》"},
      {"date": "2025-06-01", "event": "被告未按约定付款", "source": "起诉状第2页、证据3银行流水"}
    ],
    "dispute_focus": [
      "合同是否有效",
      "被告是否构成违约",
      "违约金计算方式"
    ],
    "evidence_assessment": {
      "plaintiff_evidence_strength": "较充分",
      "defendant_evidence_strength": "不足",
      "key_gaps": ["缺少XX关键证据", "证据X为复印件需补强"]
    },
    "legal_analysis": {
      "claim_basis": "《中华人民共和国民法典》第577条（违约责任）",
      "defense_anticipated": ["诉讼时效抗辩", "合同无效抗辩"],
      "relevant_cases": ["(2024)最高法民终XX号：类似违约纠纷的裁判规则"]
    },
    "risk_assessment": {
      "fact_risk": "中",
      "legal_risk": "低",
      "evidence_risk": "中",
      "procedure_risk": "低",
      "enforcement_risk": "中"
    },
    "next_steps": [
      "补充XX银行转账记录原件",
      "申请调查令调取XX材料",
      "准备证人XX出庭作证申请",
      "建议庭前调解"
    ],
    "overall_conclusion": "综合阅卷分析，本案原告主张的事实基本清楚，证据体系较完整，但XX证据需进一步补强。建议尽快完成补充举证，为庭审做好充分准备。"
  },
  "procedure_checklist": [
    {"item": "管辖权", "status": "无异议", "note": "被告住所地在受诉法院辖区内"},
    {"item": "诉讼时效", "status": "未届满", "note": "最后一次催款日期为2025年12月1日"},
    {"item": "举证期限", "status": "截止2026年6月15日", "note": "需在此之前完成全部举证"},
    {"item": "财产保全", "status": "已申请", "note": "已冻结被告银行账户XX元"},
    {"item": "当事人适格", "status": "适格", "note": ""}
  ],
  "party_claims_comparison": [
    {
      "issue": "合同是否有效",
      "plaintiff_claim": "合同经双方签字盖章，合法有效",
      "defendant_claim": "合同存在重大误解，应予以撤销",
      "related_evidence": "证据1《XX合同》",
      "analysis": "合同形式要件齐全，被告未举证证明重大误解"
    }
  ]
}
```

**JSON 注意事项**：
- 所有中文双引号必须用 `「」` 或 `『』` 代替 `""`
- `reviewer_role`: `"plaintiff"` = 代理原告方，`"defendant"` = 代理被告方
- 日期格式统一为 `YYYY年MM月DD日`
- 风险评估等级取值：`"高"` / `"中"` / `"低"`

