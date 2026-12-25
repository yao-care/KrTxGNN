---
layout: default
title: Cimetidine
parent: 모델 예측만 (L5)
nav_order: 214
drugbank_id: DB00501
evidence_level: L5
indication_count: 4
monitor_inn: "CIMETIDINE"
predicted_indications: ["peptic ulcer perforation", "duodenal obstruction", "acne (disease)", "abnormality of glucagon secretion"]
last_modified_at: 2026-11-25
description: "Cimetidine: 예측 신규 적응증 소화성 궤양 천공 (peptic ulcer perforation) (근거 수준 L5). 기존 적응증: 1. 주효능효과 위 십이지장 궤양, 역류성식도염, 폴링거-엘리슨 증후군, 상부소화관 출혈(소화성 궤양…"
---

# Cimetidine
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **4** 건
{: .fs-6 .fw-300 }

---

## 목차
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## 약사 평가 보고서

</div>

## Cimetidine: H2 수용체 길항제 → 소화성 궤양 천공 (peptic ulcer perforation)
{: .text-alpha }

## 한 문장 요약

Cimetidine은 위산 분비를 억제하는 H2 수용체 길항제 계열의 약물입니다.
TxGNN 모델은 **소화성 궤양 천공(peptic ulcer perforation)**에 효과가 있을 수 있다고 예측하지만, 현재 등록된 임상시험은 **0건**이며 문헌 20편은 대부분 간접적이거나 시메티딘 투여 중 천공이 발생한 증례 보고입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 주효능효과 위 십이지장 궤양, 역류성식도염, 폴링거-엘리슨 증후군, 상부소화관 출혈(소화성 궤양, 급성스트레스 궤양, 출혈성 위염에 의한)재발성 궤양 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200521/EE)) |
| 예측 신규 적응증 | 소화성 궤양 천공 (peptic ulcer perforation) |
| TxGNN 예측 점수 | 0.9977 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Cimetidine 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “시메티딘 정제는 벽세포의 히스타민 H 2 수용체에서 히스타민의 작용을 경쟁적으로 억제하므로 히스타민 H 2 -수용체 길항제이다. 시메티딘은 항콜린제가 아니다. 연구에 따르면 시메티딘 정제는 주간 및 야간의 기저 위산 분비를 모두 억제하는 것으로 나타났다.” 영어 원문: "Cimetidine tablets competitively inhibits the action of histamine at the histamine H 2 receptors of the parietal cells and thus is a histamine H 2 -receptor antagonist. Cimetidine is not an anticholinergic agent. Studies have shown that cimetidine tablets inhibit both daytime and nocturnal basal gastric acid secretion." ([DailyMed: cimetidine prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=06c0a509-026f-44e0-9975-a94a8de51d43), 버전 2026-07-15; 확인일 2026-11-19). 알려진 정보에 따르면 Cimetidine은 위산 분비를 줄이는 H2 수용체 길항제 계열 약물로, 위산 억제가 궤양 재발 예방에 도움이 될 수 있다는 점에서 소화성 궤양과 기전상 관련이 있습니다.

그러나 궤양 천공은 응급 수술이 필요한 합병증이며, Cimetidine이 천공 자체를 치료하는 약물이라는 근거는 없습니다. 검색된 문헌의 상당수는 Cimetidine 투여 중 또는 중단 후 천공이 발생한 증례(PMID 3967139, 6743974, 922364)로, 효능보다는 안전성 측면의 신호에 가깝습니다. 점막 보호나 지속 치료에 관한 논문은 간접적인 근거에 그칩니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

소화성 궤양 천공을 직접 대상으로 Cimetidine의 효능을 검증한 연구는 확인되지 않았습니다. 아래는 관련성이 높은 문헌입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [7082957](https://pubmed.ncbi.nlm.nih.gov/7082957/) | 1982 | 증례 보고 | Br J Surg | Cimetidine 도입 후 择期 수술은 45% 감소했으나 천공 건수는 약 10% 감소에 그침 |
| [6743974](https://pubmed.ncbi.nlm.nih.gov/6743974/) | 1984 | 증례 보고 | Br J Surg | Cimetidine 투여 중 십이지장 궤양 천공 9건; 모두 미주신경절단술 및 배액술 필요 |
| [3967139](https://pubmed.ncbi.nlm.nih.gov/3967139/) | 1985 | 증례 보고 | Br J Surg | Cimetidine 투여 중 천공 발생 보고 |
| [8364140](https://pubmed.ncbi.nlm.nih.gov/8364140/) | 1993 | 리뷰 | Aliment Pharmacol Ther | H2 수용체 길항제 지속 치료가 궤양 재발률을 낮춤 (천공 직접 평가는 아님) |
| [2573146](https://pubmed.ncbi.nlm.nih.gov/2573146/) | 1989 | 리뷰 | Scand J Gastroenterol Suppl | H2 길항제의 NSAID 유발 점막 손상 보호 |
| [6649737](https://pubmed.ncbi.nlm.nih.gov/6649737/) | 1983 | 관찰 연구 | Z Gastroenterol | Cimetidine 도입 후 궤양 수술 35% 감소; 합병증 수술도 감소 |
| [922364](https://pubmed.ncbi.nlm.nih.gov/922364/) | 1977 | 보고 | Br Med J | Cimetidine 중단 후 소화성 궤양 천공 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 197800307 | 싸이메트정(시메티딘) | 담녹색의 필름코팅정임 | 부광약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197800307/EE) | 유효 |
| 197800165 | 시그나틴정(시메티딘) | 이 약은 백색 원형의 필름코팅정이다. | 동화약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197800165/EE) | 유효 |
| 198401252 | 타가메트정400밀리그램(시메티딘) | 회백색~연한 연두색 장방형 필름코팅정 | (주)유한양행 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198401252/EE) | 유효 |
| 197800134 | 타가메트주사(시메티딘) | 무색투명 내지 미황색의 액체가 들어있는 유리앰플임. | (주)유한양행 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197800134/EE) | 유효 |
| 202005464 | 팜편안엠정 | 흰색의 타원형 필름코팅정제 | 코스맥스파마(주) | — | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

※ 위 표는 허가증 중 일부만 나열한 것입니다(허가 건수와 상태는 빠른 개요 참조). 기록이 일부만 수집되었을 수 있습니다.

<!-- review:begin kr-lic-20261125c-cimetidine-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “※ 허가증은 총 20건이며, 위 표는 일부만 나열한 것입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-25 데이터) 기준으로 수정했습니다: 이 페이지의 자료는 허가의 일부만 수록하고 있어(빠른 개요에 「최소 …건」으로 표시), 본문에 쓴 건수가 전체 건수가 아닙니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125c-cimetidine-1 -->

<!-- review:begin kr-lf-20261225-cimetidine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Cimetidine의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M050857]시메티딘 | 15 |
| 주성분 (MFDS 원문) | [M051022]히드로탈시트\|[M040631]탄산수소나트륨\|[M050857]시메티딘\|[M216095]규산알루민산마그네슘 | 2 |
| 주성분 (MFDS 원문) | [M070414]알디옥사\|[M050857]시메티딘\|[M216095]규산알루민산마그네슘 | 2 |
| 주성분 (MFDS 원문) | [M051022]히드로탈시트\|[M207094]탄산수소나트륨\|[M050857]시메티딘\|[M216095]규산알루민산마그네슘 | 1 |
| 업체 | (주)제일제약 | 2 |
| 업체 | (주)유한양행 | 2 |
| 업체 | 부광약품(주) | 1 |
| 업체 | 에이치엘비제약(주) | 1 |
| 업체 | 동화약품(주) | 1 |
| 업체 | 그 밖에 13종 | 13 |
| 제형 구성 | 단일제 | 15 |
| 제형 구성 | 복합제 | 5 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-cimetidine-1 -->

## 안전성 고려사항

- **약물 상호작용**: 데이터에 총 100건의 상호작용이 있으며, 주요 항목은 다음과 같습니다.
  - 중등도: Paclitaxel, Fentanyl, Acalabrutinib, Lidocaine, Acebutolol, Dihydrocodeine, Codeine, Tramadol, Nifedipine, Alfentanil
  - 경미: Dolutegravir, Zidovudine, Acetaminophen, Ketorolac, Ibuprofen, Ethinylestradiol, Albendazole, Ethanol, Alendronic acid, Cholecalciferol

주요 경고 및 금기는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
소화성 궤양 천공을 직접 연구한 임상시험이나 문헌이 없어 근거 수준은 L5입니다. 천공은 수술이 필요한 응급 합병증이며, 검색된 문헌은 Cimetidine 투여 중 천공이 발생한 증례가 중심이어서 진행을 뒷받침하지 않습니다.

**진행하려면 필요한 것:**
- 소화성 궤양 천공에 대한 Cimetidine의 직접적인 임상 또는 전임상 근거
- 허가사항의 경고·금기 정보 확보 (현재 누락)
- 상세한 약물 작용 기전(MOA) 데이터
- 한국 시판 상태(취하 여부) 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: cimetidine prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=06c0a509-026f-44e0-9975-a94a8de51d43) |
| 2026-11-25 | 허가 건수: “※ 허가증은 총 20건이며, 위 표는 일부만 나열한 것입니다.” → 건수를 쓰지 않도록 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

