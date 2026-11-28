# 合同输出 JSON Schema（自 SKILL.md 拆出）

> 本文件是 SKILL.md 第 5.1 步（生成 JSON）的完整字段结构。原样搬移、未改内容；
> 修改脚本（generate_*_docx.py 等）字段时**必须同步修改本文件**，两边以本文件为单一事实源。


将草拟的合同保存到 `/tmp/contract_draft.json`，格式：

```json
{
  "title": "《XX采购合同》",
  "contract_type": "买卖合同",
  "date": "2026-05-24",
  "place": "北京市朝阳区",
  "parties": [
    {
      "role": "甲方（买方）",
      "name": "XX科技有限公司",
      "legal_rep": "张三",
      "address": "北京市朝阳区XX路XX号",
      "credit_code": "91110108XXXXXXXXXX",
      "contact": "李四",
      "phone": "138XXXXXXXX",
      "email": "xx@example.com"
    },
    {
      "role": "乙方（卖方）",
      "name": "YY设备制造有限公司",
      "legal_rep": "王五",
      "address": "上海市浦东新区XX路XX号",
      "credit_code": "91310115XXXXXXXXXX",
      "contact": "赵六",
      "phone": "139XXXXXXXX",
      "email": "yy@example.com"
    }
  ],
  "preamble": "根据《中华人民共和国民法典》及相关法律法规的规定，甲乙双方在平等、自愿、公平、诚实信用的基础上，经协商一致，就XX采购事宜签订本合同。",
  "clauses": [
    {
      "id": 1,
      "title": "第一条 标的",
      "content": "甲方从乙方处购买，乙方同意向甲方出售以下商品（以下简称「标的物」）：……",
      "category": "essential"
    }
  ],
  "signatures": {
    "party_a": {
      "name": "甲方：XX科技有限公司（盖章）",
      "legal_rep": "法定代表人/授权代表（签字）：",
      "date_label": "签订日期：    年    月    日"
    },
    "party_b": {
      "name": "乙方：YY设备制造有限公司（盖章）",
      "legal_rep": "法定代表人/授权代表（签字）：",
      "date_label": "签订日期：    年    月    日"
    }
  }
}
```

> 注意：本 JSON **不含起草说明**。起草说明（关键条款设计、风险提醒、谈判要点、法律依据小结）不进 JSON——按 SKILL 第 4.5 步由 AI 直接撰写为 `起草说明.md`，那是它的单一事实源；在 JSON 里复写一份只会产生无人消费的死字段。
```

**重要**：JSON 值内部必须使用 `「」` 引号，不能用 `""` 弯引号（会被转成 ASCII 引号导致 JSON 报错）。换行符用 `\n` 表示。

