#!/usr/bin/env python3
"""藥物頁「## 국내에 등록된 임상시험」（在地試驗表）的薄殼（KrTxGNN，2026-12-25 建；照 ThTxGNN 試點）。

共用程式在母 repo .claude/local_trials_lib.py（由 sync_site_tools.py 同步到 tools/txgnn/.claude/），
為什麼要有這個區塊、跟既有「임상시험 근거」有什麼不同，都寫在那支的檔頭。
本檔只放本站差異：國別代碼（CTG 的 LocationCountry）、韓文字樣、插入位置、紀錄 id 前綴。

**國別字串（2026-12-25 實測，本站特有的坑）**：CTG 的查詢詞寫「Korea, Republic of」或「South Korea」都是同樣的
14,860 筆，但回傳 locations[].country 一律是「South Korea」。共用程式用同一個字串查詢與比對，所以這裡一定要寫
「South Korea」；寫「Korea, Republic of」會查得到試驗、卻一列都比對不到本國機構（整站 0 張表）。

試驗標題與試驗機構名**照 ClinicalTrials.gov 原文，不翻譯**；「국내 시험기관」是這張表 30 站不會相同的在地欄。
機構名分隔符用「 · 」：2026-12-25 對韓國的 320 個試驗機構名實測，「; 」6 次、「 / 」1 次，「 · 」0 次。

用法（repo 根目錄）：
  python3 scripts/build_local_trials.py                 # 查 CTG、寫索引與查核紀錄（接著跑 scripts/apply_drug_reviews.py）
  python3 scripts/build_local_trials.py --dry-run / --check / --check-online / --refresh
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for _p in (ROOT / "tools" / "txgnn" / ".claude", Path("/home/user/txgnn/.claude")):
    if (_p / "local_trials_lib.py").exists():
        sys.path.insert(0, str(_p))
        break
import local_trials_lib as L  # noqa: E402

COUNTRY = "South Korea"        # 查詢與比對都用這個字串（見檔頭）
HEADING = "## 국내에 등록된 임상시험"
BEFORE = [r"^## 한국 시판 정보\b", r"^## 안전성 고려사항\b",
          r"^## 결론 및 다음 단계\b", r"^## 검토 기록\b", r"^## 면책 조항\b"]

TEXT = {
    "country": "한국",
    "cols": ["등록번호", "시험 제목", "임상시험 단계", "상태", "목표 대상자 수", "국내 시험기관", "기간"],
    "lead": ("이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 {drug}을(를) 시험 중재로 "
             "명시하고 {country} 내 시험기관이 한 곳 이상인 시험을 보여줍니다. "
             "이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, "
             "이 표는 이 약물이 {country}에서 등록된 임상시험이 있는지에 답합니다. "
             "시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. "
             "임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다."),
    "fac_sep": " · ",
    "fac_more": " 외 {n}곳",
    "tail": ("출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). "
             "{total}건이 확인되었고 그중 {shown}건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 {accessed}."),
    "summary": "{country}에 등록된 임상시험 {n}건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별)",
    "finding": ("在地差異化（2026-12-25 用戶決定）：本站沒有可程式取得的在地仿單，差異化靠 CTG 國別篩選的在地試驗表。"
                "只收本藥是介入、而且至少一個試驗機構在韓國的登記試驗；欄位照登錄原文、不翻譯，不寫 AI 的結論。"
                "模型預測、證據等級與其他正文不動。"),
    "note": ("이 표는 등록된 정보만 보여줍니다. 등록 자체는 유효성의 근거가 아니며, 이 페이지의 근거 수준은 바뀌지 않았습니다."),
}

CFG = L.Cfg(ROOT, "kr", COUNTRY, HEADING, BEFORE, TEXT)

if __name__ == "__main__":
    sys.exit(L.run(CFG))
