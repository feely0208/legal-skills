# 证据目录输出 JSON Schema（自 SKILL.md 拆出）

> 本文件是 SKILL.md 第 5.1 步（生成 JSON）的完整字段结构。原样搬移、未改内容；
> 修改脚本（generate_*_docx.py 等）字段时**必须同步修改本文件**，两边以本文件为单一事实源。


将证据目录保存到 `/tmp/evidence_catalog.json`，格式：

```json
{
  "title": "证据目录——XXX诉XXX案",
  "case_number": "（2026）XX民初XX号",
  "court": "XX人民法院",
  "submitting_party": "原告",
  "party_name": "提交人姓名/公司名称",
  "agent_name": "代理人姓名",
  "submission_date": "2026年05月27日",
  "contact_phone": "138XXXXXXXX",
  "summary": {
    "total_items": 5,
    "total_pages": 23,
    "original_count": 2,
    "copy_count": 3,
    "evidence_types_used": ["书证", "电子数据", "视听资料"],
    "main_facts": [
      "双方存在XX合同关系",
      "被告未按约定履行付款义务",
      "原告已履行合同义务"
    ],
    "notes": "本证据目录所附证据材料共23页，其中原件2份，复印件3份。"
  },
  "evidence_items": [
    {
      "id": 1,
      "evidence_name": "《XX采购合同》",
      "evidence_type": "书证",
      "evidence_source": "原告自行保存",
      "pages": 8,
      "copies": 1,
      "is_original": false,
      "proof_purpose": "证明原被告双方于2025年3月1日签订了XX采购合同，约定被告向原告采购XX设备，总价款为人民币XX元，交货期为2025年6月1日。",
      "remarks": ""
    }
  ],
  "certification": "以上证据材料经本人核对，复印件与原件一致。"
}
```

**JSON 注意事项**：
- 所有中文双引号必须用 `「」` 或 `『』` 代替 `""`
- `submitting_party`: `"原告"` 或 `"被告"`
- `is_original`: `true` = 原件，`false` = 复印件
- 证明目的中的法律文书名称用 `「」` 括起

