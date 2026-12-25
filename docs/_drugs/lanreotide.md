---
layout: default
title: Lanreotide
parent: 모델 예측만 (L5)
nav_order: 458
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Lanreotide: 예측 신규 적응증 다모증 (Hypertrichosis) (근거 수준 L5). 기존 적응증: 1. 1) 수술 및/또는 방사선치료에 부적절한 말단비대증 치료 2) 수술 및/또는 방사선치료 등으로…"
monitor_inn: "LANREOTIDE"
predicted_indications: ["hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "Ambras type hypertrichosis universalis congenita"]
---

# Lanreotide
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **5** 건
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

## Lanreotide: 기존 적응증 정보 미확인에서 다모증 (Hypertrichosis)으로
{: .text-alpha }

## 한 문장 요약

Lanreotide는 소마토스타틴 유사체 계열의 약물로, 한국 허가 자료의 제품은 소마툴린오토젤 60/90/120 mg 프리필드 주사입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). 다만 이번 보고서에 사용된 데이터에는 허가 적응증 본문이 포함되어 있지 않습니다.
TxGNN 모델은 **다모증(Hypertrichosis)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 지지하는 **임상시험은 0건, 문헌은 0편**이며 모델 예측만 존재합니다.

<!-- review:begin kr-lic-20261201s-lanreotide-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Lanreotide는 소마토스타틴 유사체 계열의 약물로, 한국에서 3개 허가증(소마툴린오토젤 60/90/120 mg 프리필드 주사)이 유효하게 시판 중입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-lanreotide-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 1) 수술 및/또는 방사선치료에 부적절한 말단비대증 치료 2) 수술 및/또는 방사선치료 등으로 성장호르몬 분비가 정상화되지 못한 말단비대증 치료 2. 카르시노이드 종양과 관련하여 일어나는 임상증상의 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200210138/EE)) |
| 예측 신규 적응증 | 다모증 (Hypertrichosis) |
| TxGNN 예측 점수 | 0.9997 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 3건 / 전체 3건) |
| 허가증 수 | 3건 (유효 3건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Lanreotide 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “SOMATULINE DEPOT의 활성 성분인 lanreotide는 천연 somatostatin의 옥타펩티드 유사체이다. lanreotide의 작용기전은 천연 somatostatin의 작용기전과 유사한 것으로 여겨진다.” 영어 원문: "Lanreotide, the active component of SOMATULINE DEPOT is an octapeptide analog of natural somatostatin. The mechanism of action of lanreotide is believed to be similar to that of natural somatostatin." ([DailyMed: Somatuline Depot (lanreotide acetate) prescribing information, Ipsen Biopharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6e4a41fd-a753-4362-87ee-8cc56ed3660d), 버전 2024-10-11; 확인일 2026-11-19). 알려진 정보에 따르면 lanreotide는 소마토스타틴 수용체(SSTR2/SSTR5)에 작용하는 장기 지속형 소마토스타틴 유사체로, 성장호르몬(GH)과 IGF-1 등 여러 호르몬의 분비를 억제합니다.

그러나 이 기전과 모낭 생물학 또는 다모증을 연결하는 근거는 이번 데이터에서 확인되지 않습니다. 다모증은 일부 약물의 부작용으로 나타나거나 내분비 질환에 동반되기도 하므로, 두 관계는 추측에 가깝고 치료 효과와 반대 방향일 가능성도 배제할 수 없습니다. 일반적으로 다모증은 제모 또는 원인 질환 치료로 관리되며, lanreotide를 사용할 치료적 근거는 확립되어 있지 않습니다.

TxGNN 점수(0.9997, 전체 순위 1,095위)는 TxGNN 모델(딥러닝)이 산출한 계산적 예측일 뿐이며, 모델이 관련 질환 간에 학습한 유사성을 반영할 수 있으나 생물학적 근거는 아닙니다. 임상적으로 검증된 결과가 아닙니다.

차순위 예측도 같은 한계를 가집니다.

| 순위 | 예측 질환 | TxGNN 점수 | 근거 수준 |
|------|----------|-----------|----------|
| 2 | 치아 및 치주 조직 동반 기형 증후군 | 0.9996 | L5 |
| 3 | Dandy-Walker 기형 주요 증후군 | 0.9996 | L5 |
| 4 | 단독 유전성 모간 이상 | 0.9996 | L5 |
| 5 | Ambras형 선천성 전신 다모증 | 0.9996 | L5 |

이들은 대부분 유전적·발달성 구조 이상이어서, 소마토스타틴 유사체로 교정되리라 기대하기 어렵습니다.

<!-- review:begin kr-lt-20261225-lanreotide-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Lanreotide을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00701363](https://clinicaltrials.gov/study/NCT00701363) | Study to Assess the Efficacy of an Extended Injection Interval Schedule of Lanreotide Autogel in Acromegalic Subjects | Phase 4 | Completed | 124 | Seoul National University hospital, 28 Yongon-dong Chongno-gu · Yonsei University Severance Hospital - Department of Endocrinology and Metabolism · Sungkyunkwan University Samsung Medical Center | 2008-10 – 2013-05 |
| [NCT03083210](https://clinicaltrials.gov/study/NCT03083210) | Study of Lanreotide in Metastatic or Recurrent Grade I-II Hindgut NET | Phase 4 | Unknown | 28 | Youngsuk Park | 2017-07-05 – 2020-02 |
| [NCT05477576](https://clinicaltrials.gov/study/NCT05477576) | Study of RYZ101 Compared With SOC in Pts w Inoperable SSTR+ Well-differentiated GEP-NET That Has Progressed Following 177Lu-SSA Therapy | Phase 3 | Active Not Recruiting | 343 | Research Facility | 2022-03-24 – 2030-12 |
| [NCT03439709](https://clinicaltrials.gov/study/NCT03439709) | Multicenter Evaluation of the Effect of Upfront Radiosurgery on Residual Growth Hormone-secreting Pituitary Adenoma | Phase 3 | Unknown | 90 | Samsung Medical Center | 2018-03-01 – 2022-12-31 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 4건이 확인되었고 그중 4건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-lanreotide-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200210137 | 소마툴린오토젤60밀리그람주사(프리필드)(란레오티드아세테이트) | 흰색 또는 미백색의 투명한 점성의 용액이 충진된 프리필드 시린지 | 입센코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200210137/EE) | 유효 |
| 200210138 | 소마툴린오토젤90밀리그람주사(프리필드)(란레오티드아세테이트) | 흰색 또는 미백색의 투명한 점성의 용액이 충진된 프리필드 시린지 | 입센코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200210138/EE) | 유효 |
| 200210139 | 소마툴린오토젤120밀리그램주사(프리필드)(란레오티드아세테이트) | 흰색 또는 미백색의 투명한 점성의 용액이 충진된 프리필드 시린지 | 입센코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200210139/EE) | 유효 |

<!-- licenses:end -->

모두 입센코리아(주)의 제품입니다(허가 건수와 상태는 빠른 개요와 위 표 참조).

<!-- review:begin kr-lic-20261124c-lanreotide-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “3건 모두 입센코리아(주)의 단일 성분 제제입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-lanreotide-1 -->

<!-- review:begin kr-lf-20261225-lanreotide-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Lanreotide의 자료에는 허가 3건이 있고, 그중 3건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M258014]란레오티드 | 3 |
| 업체 | 입센코리아(주) | 3 |
| 제형 구성 | 단일제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 3건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-lanreotide-1 -->

## 안전성 고려사항

- **약물 상호작용**: 이번 데이터에서 총 100건의 상호작용이 조회되었으며, 확인된 항목은 모두 중등도(Moderate)입니다. 주로 혈당강하제와 관련됩니다.
  - 인슐린 제제 (aspart, degludec, detemir, glargine, glulisine, human isophane/regular)
  - 메트포르민, 아카보스, 피오글리타존, 클로르프로파미드, 글리메피리드
  - GLP-1 계열 (albiglutide, dulaglutide, semaglutide)
  - DPP-4 억제제 (alogliptin, linagliptin)
  - SGLT2 억제제 (canagliflozin, dapagliflozin, empagliflozin)
- **지식 그래프상 금기 관련 질환** (허가 문서가 아닌 TxGNN 지식 그래프 기반 정보): 고혈압, 간 질환, 담낭 질환, 담석증(담낭결석·총담관결석 포함), 고혈당, 저혈당, 갑상선기능저하증(점액부종·선천성 포함), 신기능 장애

정확한 경고 및 금기는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
다모증을 포함한 상위 5개 예측 모두 임상시험과 문헌 근거가 없는 L5(모델 예측만 존재) 수준입니다. 또한 기전적 연결고리가 확인되지 않고, 다모증 치료 효과가 아닌 반대 방향의 관련성 가능성까지 있어 지금은 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- 식약처 허가사항 문서(적응증, 경고, 금기) 확보 및 분석 — 현재 안전성 선별을 진행할 수 없는 차단 수준의 데이터 공백
- DrugBank에서 작용 기전(MOA) 데이터 보완
- 소마토스타틴 수용체 신호와 모낭 생물학·다모증 사이의 기전 근거 검토
- 관련 전임상 연구, 임상시험, 문헌 탐색
- 투여 경로 적합성 평가 (현재 제형은 서방형 주사 프리필드 시린지)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Somatuline Depot (lanreotide acetate) prescribing information, Ipsen Biopharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6e4a41fd-a753-4362-87ee-8cc56ed3660d) |
| 2026-11-24 | 단일·복합 표기: “3건 모두 입센코리아(주)의 단일 성분 제제입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | „3개 허가증이 유효하게 시판 중“ → 허가 자료의 제품 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 3건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 4건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

