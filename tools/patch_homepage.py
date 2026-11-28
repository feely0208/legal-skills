#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""更新首页法律技能数字与文案（幂等）。"""
import sys
from pathlib import Path

src, dst = Path(sys.argv[1]), Path(sys.argv[2])
s = src.read_text(encoding="utf-8")
n = 0

old_stat = '<div class="s"><b>10</b><span data-zh="法律技能" data-en="Legal Skills">法律技能</span></div>'
new_stat = '<div class="s"><b>23</b><span data-zh="法律技能" data-en="Legal Skills">法律技能</span></div>'
if old_stat in s:
    s = s.replace(old_stat, new_stat); n += 1

old_p = ('<p data-zh="10 个开源法律 Skill，给 Agent 用。" data-en="10 open-source legal skills for agents.">'
         '10 个开源法律 Skill，给 Agent 用。</p>')
new_p = ('<p data-zh="23 个开源法律技能：检索核验、诉讼文书、证据链、合同尽调，本地运行。" '
         'data-en="23 open-source legal skills: citation checking, litigation docs, evidence chains, due diligence — all local.">'
         '23 个开源法律技能：检索核验、诉讼文书、证据链、合同尽调，本地运行。</p>')
if old_p in s:
    s = s.replace(old_p, new_p); n += 1

# 二段式：23 → 29（2026-11-28，v2.4.0 发布）
old_stat_23 = old_stat.replace("<b>10</b>", "<b>23</b>")
new_stat_29 = new_stat.replace("<b>23</b>", "<b>29</b>")
old_p_23 = old_p.replace("10 个开源法律 Skill，给 Agent 用。", "23 个开源法律技能：检索核验、诉讼文书、证据链、合同尽调，本地运行。") \
    .replace('data-zh="10 个开源法律 Skill，给 Agent 用。"', 'data-zh="23 个开源法律技能：检索核验、诉讼文书、证据链、合同尽调，本地运行。"') \
    .replace("10 open-source legal skills for agents.", "23 open-source legal skills: citation checking, litigation docs, evidence chains, due diligence — all local.") \
    .replace('data-en="10 open-source legal skills for agents."', 'data-en="23 open-source legal skills: citation checking, litigation docs, evidence chains, due diligence — all local."') \
    .replace(">10 个开源法律 Skill，给 Agent 用。</p>", ">23 个开源法律技能：检索核验、诉讼文书、证据链、合同尽调，本地运行。</p>") \
    .replace(">23 个开源法律技能：检索核验、诉讼文书、证据链、合同尽调，本地运行。</p>", ">23 个开源法律技能：检索核验、诉讼文书、证据链、合同尽调，本地运行。</p>")
new_p_29 = ('<p data-zh="29 个开源法律技能：检索核验、诉讼文书、涉外与数据出境合规、证据链、合同尽调，本地运行。" '
            'data-en="29 open-source legal skills: citation checking, litigation docs, cross-border compliance, evidence chains, due diligence — all local.">'
            '29 个开源法律技能：检索核验、诉讼文书、涉外与数据出境合规、证据链、合同尽调，本地运行。</p>')
if old_stat_23 in s:
    s = s.replace(old_stat_23, new_stat_29); n += 1
if old_p_23 in s:
    s = s.replace(old_p_23, new_p_29); n += 1

if n == 0:
    if "<b>29</b>" in s and "29 个开源法律技能" in s:
        print("首页已是 29，无需更新")
        dst.write_text(s, encoding="utf-8")
        raise SystemExit(0)
    raise SystemExit("首页没有匹配到要改的文案（可能已被改过）")
dst.write_text(s, encoding="utf-8")
print(f"首页更新 {n} 处")
