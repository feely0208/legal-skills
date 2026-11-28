# 质证输出 JSON Schema（自 SKILL.md 拆出）

> 本文件是 SKILL.md 第 5.1 步（生成 JSON）的完整字段结构。原样搬移、未改内容；
> 修改脚本（generate_*_docx.py 等）字段时**必须同步修改本文件**，两边以本文件为单一事实源。


将质证结果保存到 `/tmp/examination_result.json`，格式：

```json
{
  "title": "质证意见书——XXX诉XXX案",
  "case_number": "（2026）XX民初XX号",
  "court": "XX人民法院",
  "examiner_party": "质证人姓名/公司名称",
  "examiner_role": "plaintiff",
  "examiner_name": "代理人姓名",
  "submission_date": "2026年05月27日",
  "summary": {
    "total_evidence": 5,
    "no_objection_count": 0,
    "partial_objection_count": 2,
    "full_objection_count": 3,
    "overall_assessment": "对方提交的证据体系存在严重缺陷，多份证据真实性存疑、关联性不足，且证据之间相互矛盾，不能形成完整的证据链，不足以支持其诉讼主张。",
    "main_issues": [
      "多份证据系复印件/单方制作，真实性无法确认",
      "证据X与证据Y之间内容相互矛盾",
      "证据Z与本案待证事实缺乏关联性"
    ],
    "key_weaknesses": [
      "核心证据X系复印件，无法与原件核对，不得单独作为定案依据",
      "证人XX与对方当事人为亲属关系，其证言证明力明显不足"
    ],
    "conclusion": "综上，对方提交的证据不能证明其主张的事实，恳请人民法院依法审核认定，对存在瑕疵的证据不予采信。"
  },
  "evidence_items": [
    {
      "id": 1,
      "evidence_name": "《XX合同》复印件",
      "evidence_type": "书证",
      "proof_purpose": "证明双方存在XX合同关系",
      "authenticity_verdict": "无法确认",
      "authenticity_opinion": "该证据为复印件，无法与原件核对。根据《证据规定》第61条，无法与原件核对的复印件不得单独作为定案依据。且复印件存在多处模糊不清之处，关键条款内容无法辨认。",
      "authenticity_basis": "《最高人民法院关于民事诉讼证据的若干规定》第61条",
      "legality_verdict": "认可",
      "legality_opinion": "证据来源合法，取证方式无违法情形。",
      "legality_basis": "",
      "relevance_verdict": "认可",
      "relevance_opinion": "该证据与本案争议的合同关系具有关联性。",
      "relevance_basis": "",
      "purpose_verdict": "不认可",
      "purpose_rebuttal": "即使该证据真实，其内容仅能反映协议的部分条款，不能全面证明双方权利义务关系。且该复印件存在瑕疵，不能达到举证方的证明目的。",
      "case_reference": "(2021)最高法民终XX号：复印件无法与原件核对且无其他证据印证的，不能作为认定案件事实的依据。",
      "overall_opinion": "对证据1的真实性无法确认，对合法性和关联性予以认可，对证明目的不予认可。",
      "overall_verdict": "部分异议"
    }
  ]
}
```

**JSON 注意事项**：
- 所有中文双引号必须用 `「」` 或 `『』` 代替 `""`
- `examiner_role`: `"plaintiff"` = 原告，`"defendant"` = 被告
- `verdict` 字段取值：`"认可"` / `"不认可"` / `"无法确认"`
- 每份证据必须包含四维度审查（真实性、合法性、关联性、证明目的）以及综合意见

