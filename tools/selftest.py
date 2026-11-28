#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""selftest.py — 深鲸法律技能集全量自测。

发布前必跑：python3 tools/selftest.py
覆盖：结构与 catalog 对齐 / schema 合法性与消费闸门 / 生成器端到端实测 /
引用核验冒烟 / 脚本冒烟 / 路径存在性 / fixtures 完整性 / install.sh / 面板公式。
任何 FAIL 退出码 1；只有全部 PASS 才允许发布。
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
CANON = "AI 辅助生成，需承办律师复核"

RESULTS: list[tuple[str, bool, str]] = []


def check(name: str, cond: bool, detail: str = "") -> bool:
    RESULTS.append((name, bool(cond), detail))
    return bool(cond)


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def frontmatter(text: str) -> dict:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    out = {}
    if m:
        name = re.search(r"^name:\s*(\S+)", m.group(1), re.M)
        desc = re.search(r"^description:\s*(.+)$", m.group(1), re.M)
        if name:
            out["name"] = name.group(1)
        if desc:
            out["description"] = desc.group(1)
    return out


def schema_block(schema_path: Path) -> str | None:
    t = schema_path.read_text(encoding="utf-8")
    m = re.search(r"```json\n(.*?)```", t, re.S)
    return m.group(1) if m else None


# ---------- 1. 结构与 catalog 对齐 ----------
def test_structure():
    cat = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    cat_slugs = {s["slug"] for s in cat["skills"]}
    dirs = {p.name for p in SKILLS.iterdir() if p.is_dir() and not p.name.startswith(".")}
    check("catalog↔目录双向对齐", cat_slugs == dirs,
          f"catalog 独有: {cat_slugs - dirs}；目录独有: {dirs - cat_slugs}")
    for slug in sorted(dirs):
        sk = SKILLS / slug / "SKILL.md"
        if not check(f"{slug}: SKILL.md 存在", sk.exists()):
            continue
        fm = frontmatter(sk.read_text(encoding="utf-8"))
        check(f"{slug}: name 与目录一致", fm.get("name") == slug, str(fm.get("name")))
        check(f"{slug}: description ≥30 字", len(fm.get("description", "")) >= 30)
    for s in cat["skills"]:
        if s.get("status") == "new":
            d = SKILLS / s["slug"]
            check(f"{s['slug']}: 新技能有 references+fixtures",
                  (d / "references").exists() and (d / "fixtures").exists())


# ---------- 2. schema：合法 JSON / 注释路径 / 字段消费 / AI 声明 ----------
def test_schemas():
    for d in sorted(SKILLS.iterdir()):
        schema = d / "references" / "schema.md"
        if not schema.exists():
            continue
        slug = d.name
        st = schema.read_text(encoding="utf-8")
        block = re.search(r"```json\n(.*?)```", st, re.S)
        parsed = None
        if block:
            try:
                parsed = json.loads(block.group(1))
                check(f"{slug}: schema 示例 JSON 合法", True)
            except json.JSONDecodeError as e:
                check(f"{slug}: schema 示例 JSON 合法", False, str(e))
        if parsed is None:
            continue
        # 顶层消费
        consumed = "\n".join(s.read_text(encoding="utf-8")
                             for s in (d / "scripts").glob("*.py")) if (d / "scripts").exists() else ""
        keys = set(re.findall(r'^ {2}"([A-Za-z_][A-Za-z0-9_]*)":', block.group(1), re.M))
        missing = [k for k in keys if f'"{k}"' not in consumed and f"'{k}'" not in consumed]
        check(f"{slug}: schema 顶层字段全被脚本消费", not missing, str(missing))
        # 注释点号路径存在性
        prose = st.replace(block.group(0), "")
        def path_exists(node, segs):
            for seg in segs:
                seg = seg.rstrip("[]")
                if isinstance(node, list):
                    if not node:
                        return True
                    node = node[0]
                if not isinstance(node, dict) or seg not in node:
                    return False
                node = node[seg]
            return True
        for path in sorted(set(re.findall(
                r"`([A-Za-z_][A-Za-z0-9_]*(?:\[\])?(?:\.[A-Za-z_][A-Za-z0-9_]*(?:\[\])?)+)`", prose))):
            segs = path.split(".")
            if segs[0] not in keys:
                continue
            check(f"{slug}: 注释路径 `{path}` 存在于示例结构", path_exists(parsed, segs))
        # AI 声明闸门
        for gen in sorted(d.glob("scripts/generate_*_docx.py")) + sorted(d.glob("scripts/generate_*_md.py")):
            check(f"{slug}/{gen.name}: 含固定 AI 声明", CANON in gen.read_text(encoding="utf-8"))


# ---------- 3. 生成器端到端实测（schema 示例 JSON → 交付物） ----------
def test_generators():
    tmp = Path(tempfile.mkdtemp(prefix="dwh-selftest-"))
    try:
        for d in sorted(SKILLS.iterdir()):
            schema = d / "references" / "schema.md"
            if not schema.exists():
                continue
            slug = d.name
            raw = schema_block(schema)
            if raw is None:
                continue
            infile = tmp / f"{slug}.json"
            infile.write_text(raw, encoding="utf-8")
            # 全部生成器（19 个）都用 schema 示例 JSON 实跑；convert_* 输入是 docx 且依赖本机 Office，排除
            for g in sorted((d / "scripts").glob("generate_*.py")):
                if g.name.startswith("convert_"):
                    RESULTS.append((f"{slug}: 端到端 {g.name}（SKIP：依赖本机 Office）", True, "skip"))
                    continue
                is_dir_out = "--output-dir" in g.read_text(encoding="utf-8")
                if is_dir_out:
                    out = tmp / f"{slug}_{g.stem}_dir"
                    ext = ""
                else:
                    ext = ".md" if g.name.endswith("_md.py") else ".docx"
                    out = tmp / f"{slug}_{g.stem}{ext}"
                r = run([sys.executable, str(g), "-i", str(infile), "-o", str(out)])
                if is_dir_out:
                    ok = r.returncode == 0 and out.exists() and any(out.iterdir())
                else:
                    ok = r.returncode == 0 and out.exists() and out.stat().st_size > 0
                detail = "" if ok else (r.stderr.strip().splitlines() or [""])[-1][:120]
                check(f"{slug}: 端到端 {g.name}", ok, detail)
                if ok and ext == ".md":
                    content = out.read_text(encoding="utf-8")
                    check(f"{slug}: {g.name} 输出含固定 AI 声明", CANON in content)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ---------- 4. 引用核验自测 ----------
def test_cite_check():
    script = SKILLS / "legal-cite-check" / "scripts" / "check_citations.py"
    tmp = Path(tempfile.mkdtemp(prefix="dwh-cite-"))
    try:
        doc = tmp / "样本文书.md"
        doc.write_text(
            "依据《合同法》第一百零七条。\n"
            "根据《中华人民共和国民法典》第一千三百条。\n"
            "另见《中华人民共和国民事诉讼法》第九百九十九条。\n"
            "参见（2024）京01民终99999号。\n", encoding="utf-8")
        r = run([sys.executable, str(script), str(doc), "-o", str(tmp / "out")])
        csv = (tmp / "out" / "citations.csv").read_text(encoding="utf-8")
        check("cite-check: 合同法107 → OUTDATED", "OUTDATED" in csv)
        check("cite-check: 民法典1300 → OUT_OF_RANGE", "OUT_OF_RANGE" in csv and "1260" in csv)
        check("cite-check: 民诉法999 → OUT_OF_RANGE（306 生效）", "《中华人民共和国民事诉讼法》共 306 条" in csv)
        check("cite-check: 案号 → UNVERIFIED（不假装核验）", "案号无法离线核验真伪" in csv)
        check("cite-check: 脚本退出码 0", r.returncode == 0)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ---------- 5. 计算脚本冒烟 ----------
def test_calc_scripts():
    r = run([sys.executable, str(SKILLS / "legal-damages-calc/scripts/calc.py"), "--demo"])
    check("damages-calc --demo", r.returncode == 0 and "106650" in r.stdout.replace(",", ""))
    r = run([sys.executable, str(SKILLS / "legal-statute-lookup/scripts/lookup.py"), "--list"])
    check("statute-lookup --list", r.returncode == 0 and "1,513" in r.stdout or "1513" in r.stdout)


# ---------- 6. 面板公式（node 可用则测） ----------
def test_panel():
    import shutil as sh
    if not sh.which("node"):
        RESULTS.append(("面板公式（node 缺失，SKIP）", True, "skip"))
        return
    html = SKILLS / "legal-damages-calc/panel/赔偿计算面板.html"
    js = re.search(r"// \[CALC-BEGIN\](.*?)// \[CALC-END\]", html.read_text(encoding="utf-8"), re.S).group(1)
    tmp = Path(tempfile.mkdtemp(prefix="dwh-panel-"))
    try:
        f = tmp / "calc.js"
        f.write_text(js + """
const assert=(n,g,w)=>console.log(Math.abs(g-w)<0.01?`OK ${n}`:`BAD ${n} got=${g} want=${w}`);
const a=computeLabor({wage:"50000",start:"2011-06-01",end:"2026-06-01",avg:"15000",mode:"2N",d2Start:"",d2End:"",d2Wage:"",otBase:"",ot15:"0",ot20:"0",ot30:"0",otDays:"21.75"});
assert("3倍+12年双封顶", a.rows[0].val, 1080000);
const b=computeLabor({wage:"8000",start:"2011-06-01",end:"2026-06-01",avg:"",mode:"N",d2Start:"",d2End:"",d2Wage:"",otBase:"",ot15:"0",ot20:"0",ot30:"0",otDays:"21.75"});
assert("未超3倍不封年限", b.rows[0].val, 120000);
const p=computePersonal({medical:"12000",wageD:"300",wageN:"20",careD:"150",careFull:"10",carePart:"0",nutriD:"30",nutriN:"20",hospN:"15",hospD:"50",disBase:"40000",grade:"十级",age:"30",mental:"5000",traffic:"800"});
assert("人身损害合计", p.total, 106650);
assert("伤残年限65岁", disabilityYears(65), 15);
""", encoding="utf-8")
        r = run(["node", str(f)])
        out = r.stdout
        bad = [ln for ln in out.splitlines() if ln.startswith("BAD")]
        check("面板公式 4 用例", r.returncode == 0 and not bad, "; ".join(bad))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ---------- 7. 路径存在性扫描 ----------
def test_paths():
    pat = re.compile(r"(?:references|scripts|templates|fixtures|data|agents)/[\w\-./一-龥]+\.(?:md|py|json|csv|mjs|txt)")
    for d in sorted(SKILLS.iterdir()):
        sk = d / "SKILL.md"
        if not sk.exists():
            continue
        t = sk.read_text(encoding="utf-8")
        for rel in sorted(set(pat.findall(t))):
            rel = rel.rstrip("。，；、）")
            here = d / rel
            root = ROOT / rel
            if here.exists() or root.exists():
                continue
            if rel.startswith("data/"):
                # data/ 允许存在可选下载文件（如 laws-full.json 需另行下载），缺失仅提示
                RESULTS.append((f"{d.name}: 可选数据文件未随包（提示） {rel}", True, "可选下载项"))
                continue
            check(f"{d.name}: 引用路径存在 {rel}", False, f"{here} 与 {root} 均不存在")


# ---------- 8. fixtures 完整性 ----------
def test_fixtures():
    for d in sorted(SKILLS.iterdir()):
        fx = d / "fixtures"
        if not fx.exists():
            continue
        slug = d.name
        check(f"{slug}: fixtures/case-01 存在",
              (fx / "case-01.md").exists() or (fx / "case-01.json").exists())
        exp = fx / "expected.md"
        if exp.exists():
            t = exp.read_text(encoding="utf-8")
            # 编号分段：序号回绕到 1 或跳号才切段；条目内的缩进子弹点/正文/空行/标题一律忽略
            segments, cur, last = [], [], 0
            for line in t.splitlines():
                m = re.match(r"^\s*(\d+)\.", line)
                if not m:
                    continue
                n = int(m.group(1))
                if n == 1 and cur:
                    segments.append(cur)
                    cur, last = [], 0
                if n == last + 1:
                    cur.append(n)
                else:
                    if cur:
                        segments.append(cur)
                    cur, last = [n], n
                    continue
                last = n
            if cur:
                segments.append(cur)
            bad = [seg for seg in segments if seg != list(range(1, len(seg) + 1))]
            check(f"{slug}: expected 编号连续", not bad, str(bad))
            check(f"{slug}: expected 含 AI 标识要求", "AI 辅助生成，需承办律师复核" in t or "承办律师复核" in t)
        vol = fx / "volume-01"
        if vol.exists():
            readme = vol / "README.txt"
            check(f"{slug}: 卷宗 README.txt 警示开头",
                  readme.exists() and readme.read_text(encoding="utf-8").startswith("本测试案卷为 AI 辅助生成的虚构材料"))
            for j in vol.glob("*.json"):
                try:
                    json.loads(j.read_text(encoding="utf-8"))
                except json.JSONDecodeError as e:
                    check(f"{slug}: 卷宗 {j.name} JSON 合法", False, str(e))


# ---------- 9. install.sh ----------
def test_install():
    sh = ROOT / "install.sh"
    check("install.sh 语法", run(["bash", "-n", str(sh)]).returncode == 0)
    tmp = Path(tempfile.mkdtemp(prefix="dwh-install-"))
    try:
        r = run(["bash", str(sh), "--target", str(tmp), "--only", "legal-cite-check"])
        shared = tmp / "_deepwhale-shared"
        check("install --only 单装成功", r.returncode == 0 and (tmp / "legal-cite-check" / "SKILL.md").exists())
        check("install --only 共享资源随行",
              all((shared / x).exists() for x in ("references", "agents", "templates")))
        r2 = run(["bash", str(sh), "--target", str(tmp)])
        check("install 全量成功", r2.returncode == 0 and (shared / "references" / "引用与核验规范.md").exists())
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ---------- 10. 打包校验 ----------
def test_build():
    r = run([sys.executable, str(ROOT / "build_package.py")])
    check("build_package.py 校验+打包", r.returncode == 0, (r.stderr or r.stdout).strip().splitlines()[-1] if r.returncode else "")


def main() -> int:
    test_structure()
    test_schemas()
    test_generators()
    test_cite_check()
    test_calc_scripts()
    test_panel()
    test_paths()
    test_fixtures()
    test_install()
    test_build()
    fails = [x for x in RESULTS if not x[1]]
    for name, cond, detail in RESULTS:
        mark = "✓" if cond else "✗"
        line = f"{mark} {name}"
        if detail:
            line += f" — {detail}"
        print(line)
    print(f"\n共 {len(RESULTS)} 项：PASS {len(RESULTS) - len(fails)}，FAIL {len(fails)}")
    if fails:
        print("存在失败项，禁止发布。")
        return 1
    print("全部通过，可以发布。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
