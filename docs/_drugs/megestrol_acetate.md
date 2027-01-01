---
layout: default
title: Megestrol Acetate
parent: 모델 예측만 (L5)
nav_order: 498
evidence_level: L5
indication_count: 7
monitor_inn: "Megestrol acetate"
predicted_indications: ["hereditary breast ovarian cancer syndrome", "borderline epithelial tumor of ovary", "uterine carcinosarcoma", "placenta cancer", "ovarian clear cell adenocarcinoma", "ovarian cancer", "malignant dysgerminomatous germ cell tumor of ovary"]
last_modified_at: 2027-01-01
description: "Megestrol Acetate: 예측 신규 적응증 유전성 유방암·난소암 증후군 (hereditary breast ovarian cancer syndrome) (근거 수준 L5). 기존 적응증: 암 또는 AIDS 환자의 식욕부진, 악액질 또는 원인불명의 현저한 체중감소의 치료"
---

# Megestrol Acetate
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **7** 건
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

## Megestrol acetate: 프로게스틴 계열 호르몬제 → 유전성 유방암·난소암 증후군 (hereditary breast ovarian cancer syndrome)
{: .text-alpha }

## 한 문장 요약

Megestrol acetate는 프로게스테론 수용체를 통해 작용하는 합성 프로게스틴 계열 약물입니다.
TxGNN 모델은 **유전성 유방암·난소암 증후군(hereditary breast ovarian cancer syndrome)**에 효과가 있을 수 있다고 예측합니다.
다만 이 질환을 직접 다룬 **임상시험과 문헌은 각각 0건**이어서, 현재는 모델 예측 수준의 근거만 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 암 또는 AIDS 환자의 식욕부진, 악액질 또는 원인불명의 현저한 체중감소의 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201202081/EE)) |
| 예측 신규 적응증 | 유전성 유방암·난소암 증후군 (hereditary breast ovarian cancer syndrome) |
| TxGNN 예측 점수 | 0.9989 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 17건 / 전체 18건) |
| 허가증 수 | 18건 (유효 17건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Megestrol Acetate 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “여러 연구자들이 메게스트롤아세테이트의 식욕 증진 특성과 악액질에서의 사용 가능성에 대해 보고하였다. 메게스트롤아세테이트가 식욕부진 및 악액질에서 효과를 나타내는 정확한 기전은 현재 알려져 있지 않다.” 영어 원문: "Several investigators have reported on the appetite enhancing property of megestrol acetate and its possible use in cachexia. The precise mechanism by which megestrol acetate produces effects in anorexia and cachexia is unknown at the present time." ([DailyMed: megestrol acetate prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2dc921d5-e423-4379-a345-151e87d13651), 버전 2026-04-14; 확인일 2026-11-19). 일반적으로 megestrol acetate는 프로게스테론 수용체에 작용하는 프로게스틴 계열 약물로 알려져 있습니다.

그러나 유전성 유방암·난소암 증후군은 BRCA1/2 변이에 따른 **암 소인 증후군**입니다. 호르몬 표적이 뚜렷한 특정 종양 유형이 아니므로, 프로게스틴 치료와의 기전적 연결고리는 약합니다. 높은 예측 점수를 뒷받침할 임상적·문헌적 근거도 확인되지 않았습니다. 따라서 이 예측은 가설 수준으로 보는 것이 적절합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-megestrol_acetate-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Megestrol Acetate을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00041275](https://clinicaltrials.gov/study/NCT00041275) | Megestrol in Treating Patients With Liver Cancer That Cannot Be Removed By Surgery | Phase 3 | Completed | 300 | St. Vincent Hospital | 2002-05 – 2011-08 |
| [NCT01589562](https://clinicaltrials.gov/study/NCT01589562) | Phase 1 Study of Daewon-ES(B) & Megace in Healthy Male Volunteers Under Fed Condition | Phase 1 | Completed | 28 | Asan Medical Center | 2012-04 – 2012-06 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-megestrol_acetate-1 -->

## 한국 시판 정보

이 보고서를 위해 수집한 데이터 기준으로 유효 허가는 16건이며, 아래는 그중 주요 5건입니다. 허가 건수와 상태는 빠른 개요와 아래 표에 있습니다.

<!-- review:begin kr-lic-20261124c-megestrol_acetate-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “나머지 허가도 모두 단일 성분 제제입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-megestrol_acetate-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201202081 | 애피트롤이에스내복현탁액(메게스트롤아세테이트) | 이 약은 불투명한 알루미늄호일 포장에 들어있는 흰색 또는 미황색의 우유같… | (주)엘지화학 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201202081/EE) | 유효 |
| 201706640 | 메게이트현탁액(메게스트롤아세테이트) | 불투명한 용기에 든 오렌지 향과 맛이 있는 흰색~크림색의 현탁액으로 진탕… | (주)인트로바이오파마 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201706640/EE) | 유효 |
| 200807473 | 메게시아정40mg(메게스트롤아세테이트) | 흰색의 원형 정제 | (주)다림바이오텍 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200807473/EE) | 유효 |
| 200802700 | 메게시아현탁액(메게스트롤아세테이트) | 포에 들어있는 오렌지 향과 맛이 있는 백색～크림색의 현탁액으로 진탕하면… | (주)다림바이오텍 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200802700/EE) | 유효 |
| 200807474 | 메게시아정160mg(메게스트롤아세테이트) | 흰색의 장방형 정제 | (주)다림바이오텍 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200807474/EE) | 유효 |

위 표는 허가 18건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-megestrol_acetate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Megestrol Acetate의 자료에는 허가 18건이 있고, 그중 17건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M200489]메게스트롤아세테이트 | 16 |
| 주성분 (MFDS 원문) | 메게스트롤아세테이트 | 1 |
| 업체 | (주)다림바이오텍 | 3 |
| 업체 | 대원제약(주) | 2 |
| 업체 | (주)보령 | 2 |
| 업체 | (주)엘지화학 | 1 |
| 업체 | (주)인트로바이오파마 | 1 |
| 업체 | 그 밖에 8종 | 8 |
| 제형 구성 | 단일제 | 17 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 17건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2027-01-01.

<!-- review:end kr-lf-20261225-megestrol_acetate-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건이 조회되었고, 확인된 항목은 모두 중등도(Moderate)입니다. 주요 항목은 다음과 같습니다.
  - 당뇨병 치료제: acarbose, metformin, pioglitazone, glimepiride, repaglinide, sitagliptin, linagliptin, saxagliptin, alogliptin, canagliflozin, dapagliflozin, empagliflozin, semaglutide, dulaglutide, albiglutide, chlorpropamide, 인슐린 제제(insulin aspart, insulin degludec)
  - 기타: aprepitant, clarithromycin

허가사항상의 경고 및 금기 정보는 이번 데이터에 포함되지 않았으므로, 해당 내용은 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 이 질환을 직접 다룬 임상시험과 문헌이 없고 기전적 연결도 약해, 모델 점수(0.9989)만으로는 진행 근거가 부족합니다.

**진행하려면 필요한 것:**
- 유전성 유방암·난소암 증후군(BRCA 변이 보유자)에서 프로게스틴 치료의 효능·예방 가능성을 직접 평가한 연구
- 작용 기전(MOA) 데이터 보완
- 허가사항의 경고·금기 정보 확보 및 안전성 검토
- 당뇨병 치료제 병용 환자에 대한 상호작용 관리 계획

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: megestrol acetate prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2dc921d5-e423-4379-a345-151e87d13651) |
| 2026-11-24 | 단일·복합 표기: “나머지 허가도 모두 단일 성분 제제입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2027-01-01 | 한국 품목허가 사실 요약 (유효 허가 17건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

