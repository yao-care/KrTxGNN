#!/usr/bin/env python3
"""藥物頁「## 국내 품목허가 사실 요약」（程式產生的在地事實表）的薄殼（KrTxGNN，2026-12-25 建）。

共用程式在母 repo .claude/local_facts_table_lib.py（由 sync_site_tools.py 同步到 tools/txgnn/.claude/）。
不需要任何新來源：資料全部來自 snapshots/kr_licenses.json.gz 的 drugs[<頁>].local
（scripts/build_license_snapshot.py 產生快照時依證據包 tfda.records 與事實層狀態數出來的分布）。

本站放哪些欄（2026-12-25 對全部 979 個快照頁、8,519 筆現行有效許可逐欄量測，只放快照真的有、而且是分類的欄）：
  main_ingredients  주성분（MFDS 原文，含 주성분 코드；全站 2,887 種，每頁中位數 1 種＝看得出鹽型與複方組合）
  license_holder    업체（韓國公司名原文，全站 383 家）
  mfds_kind         제형 구성（단일제／복합제，跟事實層同一套判定）
沒有放的欄：
  dosage_form  MFDS 的 성상（外觀描述自由文字，全站 5,832 種、每頁相異值中位數 4≒產品數），當分類沒有意義，
               而且已經逐筆列在市場段落的程式許可證表；
  brand_name／license_id（逐筆識別資料，同上已在程式表）；
  manufacturer（跟 license_holder 逐筆相同）、approval_date／expiry_date／status（13,549 筆中只有 167／0／2,936 筆有值）。

狀態（현행 유효）一律照事實層：build_license_snapshot.py 把 facts.licenses 的狀態寫進每一筆紀錄再交給共用程式，
2026-12-25 實測 979 頁的每一個허가번호都在事實層裡（沒有對不到而被當成 unknown 的號）。

用法：python3 scripts/build_local_facts_table.py [--dry-run] [--refresh] [--check]
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for _p in (ROOT / "tools" / "txgnn" / ".claude", Path("/home/user/txgnn/.claude")):
    if (_p / "local_facts_table_lib.py").exists():
        sys.path.insert(0, str(_p))
        break
import local_facts_table_lib as L  # noqa: E402

HEADING = "## 국내 품목허가 사실 요약"
BEFORE = [r"^## 안전성 고려사항\b", r"^## 결론 및 다음 단계\b", r"^## 검토 기록\b", r"^## 면책 조항\b"]
FIELDS = [("main_ingredients", "주성분 (MFDS 원문)", 6),
          ("license_holder", "업체", 5),
          ("mfds_kind", "제형 구성", 2)]

TEXT = {
    "country": "한국",
    "cols": ["구분", "항목 (MFDS 원문)", "유효 허가 건수"],
    "lead": ("이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. "
             "{drug}의 자료에는 허가 {total}건이 있고, 그중 {valid}건이 유효하며 {cancelled}건은 취소·만료되었습니다. "
             "표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다."),
    "other": "그 밖에 {n}종",
    "names": {"single": "단일제", "combo": "복합제"},
    "tail": ("출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), "
             "유효 허가 {valid}건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 {accessed}."),
    "summary": "{country} 품목허가 사실 요약 (유효 허가 {valid}건 기준)",
    "finding": ("在地差異化（2026-12-25 用戶決定）：把頁面上 AI 寫的在地敘述換成程式產生、可重算的在地事實表；"
                "資料全部來自本站許可證快照（주성분、업체、단일제／복합제 的分布，只數現行有效的허가），不需要新來源。"
                "模型預測、證據等級與其他正文不動。"),
    "note": "표의 숫자는 이 보고서에 쓴 품목허가 자료에서 집계한 것이며, 자료가 바뀌면 프로그램이 다시 계산합니다.",
    "source": {"title": "식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료",
               "url": "https://nedrug.mfds.go.kr/searchDrug"},
}

CFG = L.Cfg(ROOT, "kr", HEADING, BEFORE, TEXT, FIELDS)


def _norm(x):
    return re.sub(r"[^0-9a-z]", "", str(x).lower())


def local_from(tf, facts):
    """build_license_snapshot.py 用：證據包 tfda 區塊＋事實層那一筆 → 快照的 local 區塊。
    狀態照事實層 facts.licenses（跟概覽表、程式許可證表同一套事實）；事實層讀不到就不寫 local（不靜默當成 0）。"""
    if not facts:
        return None
    lic = {_norm(k): v for k, v in (facts.get("licenses") or {}).items()}
    recs = []
    for r in (tf.get("records") or []):
        rid = str(r.get("license_id") or "").strip()
        if not rid:
            continue
        recs.append(dict(r, license_id=rid, license_status=lic.get(_norm(rid), "unknown")))
    return L.local_block(recs, [f[0] for f in FIELDS])


if __name__ == "__main__":
    sys.exit(L.run(CFG))
