# 答辩状输出 JSON Schema（自 SKILL.md 拆出）

> 本文件是 SKILL.md 第 5.1 步（生成 JSON）的完整字段结构。原样搬移、未改内容；
> 修改脚本（generate_*_docx.py 等）字段时**必须同步修改本文件**，两边以本文件为单一事实源。


将答辩状内容保存到 `/tmp/defense_statement.json`，格式：

```json
{
  "title": "民事答辩状——XXX诉YYY案",
  "case_number": "（2026）XX民初XX号",
  "court": "XX人民法院",
  "case_brief": "买卖合同纠纷",
  "respondent_role": "defendant",
  "respondent": {
    "type": "individual",
    "name": "张三",
    "gender": "男",
    "birth_date": "1980年1月1日",
    "ethnicity": "汉族",
    "occupation": "XX公司职员",
    "address": "北京市朝阳区XX路XX号",
    "phone": "138XXXXXXXX",
    "id_number": "",
    "legal_rep": "",
    "credit_code": ""
  },
  "counterparty": {
    "type": "individual",
    "name": "李四",
    "gender": "男",
    "birth_date": "1982年3月15日",
    "ethnicity": "汉族",
    "occupation": "",
    "address": "上海市浦东新区XX路XX号",
    "phone": "139XXXXXXXX",
    "id_number": "",
    "legal_rep": "",
    "credit_code": ""
  },
  "agent": {
    "name": "王五",
    "law_firm": "XX律师事务所",
    "license_no": "",
    "phone": ""
  },
  "claims_response": [
    {
      "id": 1,
      "plaintiff_claim": "判令被告支付货款人民币500,000元",
      "defense_position": "驳回",
      "defense_detail": "答辩人请求人民法院依法驳回原告该项诉讼请求。",
      "defense_reason": "原告主张的货款金额与事实不符。答辩人已分别于2025年6月15日和2025年9月20日分两次支付共计380,000元，实际未付货款为120,000元。原告将已付款项重复计算，且其中部分货物存在严重质量问题，答辩人有权拒付对应货款。"
    },
    {
      "id": 2,
      "plaintiff_claim": "判令被告支付逾期付款违约金人民币100,000元",
      "defense_position": "驳回",
      "defense_detail": "答辩人请求人民法院依法驳回原告该项诉讼请求。",
      "defense_reason": "1. 原告主张的违约金计算基数错误，应以实际未付货款120,000元为基数；2. 合同约定的违约金标准为日千分之三，明显过分高于实际损失，根据《民法典》第585条，请求法院予以适当减少；3. 未能按期付款的部分原因系原告交付的货物存在质量问题，答辩人行使了先履行抗辩权。"
    }
  ],
  "facts_and_reasons": {
    "response_to_plaintiff_facts": [
      {
        "plaintiff_allegation": "双方于2025年3月1日签订《XX设备采购合同》，约定原告向被告供应XX设备100台，单价5,000元，总价款500,000元。",
        "respondent_position": "部分属实",
        "respondent_response": "合同签订事实属实，但原告遗漏以下关键事实：(1) 合同第5.2条约定「标的物经答辩人验收合格后30日内付款」，付款条件尚未完全成就；(2) 合同第8.1条约定「出卖人对标的物质量承担12个月质保期」。"
      }
    ],
    "respondent_facts": "答辩人陈述的案件基本事实如下：\n一、2025年3月1日，答辩人与被答辩人签订《XX设备采购合同》，约定被答辩人向答辩人供应XX设备100台，单价5,000元，总价款500,000元。合同第5.2条约定标的物经答辩人验收合格后30日内付款。\n二、2025年4月15日至5月30日，被答辩人分批交付设备共计100台。\n三、答辩人在验收过程中发现，其中20台设备存在严重质量缺陷（详细问题见附件验收记录），答辩人于2025年6月1日书面通知被答辩人退货或更换。\n四、被答辩人至今未对不合格设备进行更换或维修。\n五、答辩人已分别于2025年6月15日支付280,000元、2025年9月20日支付100,000元，合计380,000元。剩余120,000元因质量问题的设备未处理而暂未支付。",
    "legal_basis": [
      {
        "law": "《中华人民共和国民法典》第525条",
        "application": "被答辩人交付的20台设备存在严重质量问题，属于未按约定履行合同义务，答辩人有权拒绝支付对应货款。"
      },
      {
        "law": "《中华人民共和国民法典》第585条",
        "application": "原告主张的违约金过分高于实际损失，答辩人请求人民法院予以适当减少。"
      },
      {
        "law": "《中华人民共和国民法典》第617条",
        "application": "出卖人交付的标的物不符合质量要求的，买受人可以依据第582条至第584条的规定请求承担违约责任。"
      }
    ],
    "evidence_assessment": "原告提交的证据体系中，证据1（合同）答辩人予以认可；证据2（送货单）中部分签收记录与答辩人留存版本不一致，真实性存疑；证据3（催款函）系原告单方制作，从未送达答辩人。",
    "procedural_defenses": [
      {
        "type": "诉讼时效抗辩",
        "applicable": false,
        "note": "本案未超过诉讼时效，不适用时效抗辩"
      }
    ]
  },
  "conclusion": "综上所述，原告的诉讼请求部分缺乏事实依据，部分请求金额明显不当。答辩人已支付大部分货款380,000元，剩余120,000元对应的是存在严重质量问题的设备，付款条件尚未成就。恳请人民法院查明事实，依法驳回原告的诉讼请求第1、2项中不合理的部分，公正裁判。",
  "submission_date": "2026年05月28日",
  "appendices": [
    "1. 本答辩状副本一份",
    "2. 答辩人付款凭证复印件2页",
    "3. 设备验收记录复印件5页",
    "4. 质量异议通知书及邮寄凭证复印件3页"
  ]
}
```

**JSON 注意事项**：
- 所有中文双引号必须用 `「」` 或 `『』` 代替 `""`
- `respondent_role`: `"defendant"` = 被告答辩（最常见），`"plaintiff"` = 原告答辩（反诉/上诉场景）
- `respondent.type` 和 `counterparty.type`: `"individual"` = 自然人，`"company"` = 法人/组织
- 自然人需填写 `gender`、`birth_date`、`ethnicity`、`occupation`，法人的这些字段留空
- 法人需填写 `legal_rep`（法定代表人）、`credit_code`（统一社会信用代码），自然人的这些字段留空
- `defense_position`: `"驳回"` / `"部分认可"` / `"认可但需澄清"` / `"认可"`
- `claims_response` 数组必须与原告起诉状中的诉讼请求项一一对应
- `response_to_plaintiff_facts` 中的 `respondent_position`: `"属实"` / `"不属实"` / `"部分属实"`

