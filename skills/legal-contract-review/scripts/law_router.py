#!/usr/bin/env python3
"""合同事实画像 → 适用法律路由（确定性，不调用模型）。

用法：
  python scripts/law_router.py --profile profile.json
  python scripts/law_router.py --profile profile.json --json
  echo '{...}' | python scripts/law_router.py --stdin

画像字段（缺省即不触发）：
  buyer_type: government / public-institution / social-org / company / consumer
  funding: fiscal / self / loan
  subject: goods / services / construction / works / labor / employment / guarantee / mortgage / pledge
  procurement_method: tender / competitive-consultation / negotiation / inquiry / single-source / direct
  region: zhejiang / other
  data_types: government / important / environmental / traffic / personal
  personal_info: true/false
  networked: true/false
  measuring_instruments: true/false
  onsite_work: true/false
  supplier_sme: true/false
  foreign_party: true/false
  ip: true/false
"""

import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MAP_PATH = os.path.join(HERE, "..", "references", "law-map.json")


def load_map():
    with open(MAP_PATH, encoding="utf-8") as f:
        return json.load(f)


def as_list(v):
    if v is None:
        return []
    return v if isinstance(v, list) else [v]


def match_when(when, profile):
    if not when:
        return True
    for key, expected in when.items():
        actual = profile.get(key)
        if isinstance(expected, bool):
            if bool(actual) != expected:
                return False
            continue
        wants = as_list(expected)
        got = as_list(actual)
        if not set(wants) & set(got):
            return False
    return True


def route(profile, law_map):
    domains = []
    laws = []
    seen = set()

    def add_law(law, domain_id, why_override=None):
        name = law.get("law")
        if not name or name in seen:
            return
        seen.add(name)
        item = dict(law)
        item["matched_by"] = domain_id
        if why_override:
            item["why"] = why_override
        laws.append(item)

    for law in law_map.get("always", []):
        add_law(law, "always")

    for domain in law_map.get("domains", []):
        if match_when(domain.get("when"), profile):
            domains.append({"id": domain["id"], "name": domain.get("name", domain["id"]), "notes": domain.get("notes", [])})
            for law in domain.get("laws", []):
                add_law(law, domain["id"])

    return {"profile": profile, "domains": domains, "laws": laws}


def to_markdown(result):
    lines = ["# 适用法律清单", "", "## 合同画像", ""]
    for k, v in result["profile"].items():
        lines.append(f"- {k}：{json.dumps(v, ensure_ascii=False) if isinstance(v, (list, dict)) else v}")
    lines += ["", "## 触发领域", ""]
    if not result["domains"]:
        lines.append("- 未触发专项领域，仅适用通用合同法规范。")
    for d in result["domains"]:
        lines.append(f"- **{d['name']}**（{d['id']}）" + ("：" + "；".join(d["notes"]) if d["notes"] else ""))
    lines += ["", "## 法律清单", "", "| 法律 | 层级 | 地域 | 关键条文 | 适用理由 |", "|---|---|---|---|---|"]
    for law in result["laws"]:
        lines.append("| {law} | {level} | {scope} | {arts} | {why} |".format(
            law=law.get("law", ""), level=law.get("level", ""), scope=law.get("scope", ""),
            arts="、".join(law.get("key_articles", [])) or "按全文", why=law.get("why", "")))
    lines += ["", "> 条号与效力以国家法律法规数据库现行文本为准；地方规定只在对应地域适用。"]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--profile", help="合同画像 JSON 文件")
    ap.add_argument("--stdin", action="store_true", help="从标准输入读取画像 JSON")
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    args = ap.parse_args()

    if args.stdin:
        profile = json.load(sys.stdin)
    elif args.profile:
        with open(args.profile, encoding="utf-8") as f:
            profile = json.load(f)
    else:
        ap.error("需要 --profile 或 --stdin")

    result = route(profile, load_map())
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(to_markdown(result))


if __name__ == "__main__":
    main()
