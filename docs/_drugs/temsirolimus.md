---
layout: default
title: Temsirolimus
parent: 모델 예측만 (L5)
nav_order: 723
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Temsirolimus: 예측 신규 적응증 지방육종 (Liposarcoma) (근거 수준 L5). 기존 적응증: 진행성 신세포암"
monitor_inn: "TEMSIROLIMUS"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "vulva sarcoma"]
---

# Temsirolimus
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **3** 건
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

## Temsirolimus: 허가 적응증에서 지방육종으로
{: .text-alpha }

## 한 문장 요약

Temsirolimus의 한국 허가 자료상 제품은 주사제(토리셀주)이며(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조), 구체적인 기존 적응증 텍스트는 이번 데이터에서 확인되지 않았습니다.
TxGNN 모델은 **지방육종(liposarcoma)**에 효과가 있을 수 있다고 예측하며, 현재 **2건의 임상시험**(모두 지방육종 전용 시험은 아님)과 **1편의 문헌**(리뷰)이 이 방향을 간접적으로 지지합니다.

<!-- review:begin kr-lic-20261201s-temsirolimus-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Temsirolimus는 한국에서 주사제(토리셀주)로 허가·시판 중인 약물이며, 구체적인 기존 적응증 텍스트는 이번 데이터에서 확인되지 않았습니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-temsirolimus-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 진행성 신세포암 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200810634/EE)) |
| 예측 신규 적응증 | 지방육종 (Liposarcoma) |
| TxGNN 예측 점수 | 0.9954 |
| 근거 수준 | L5 (완료된 Phase 3 RCT나 지방육종 전용 시험이 없어 사실상 모델 예측과 간접 근거 수준) |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Temsirolimus 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “Temsirolimus는 mTOR(mammalian target of rapamycin) 억제제이다. Temsirolimus는 세포 내 단백질(FKBP-12)에 결합하며, 이 단백질-약물 복합체는 세포 분열을 조절하는 mTOR의 활성을 억제한다. mTOR 활성의 억제는 투여된 종양 세포에서 G1 성장 정지를 초래하였다.” 영어 원문: "Temsirolimus is an inhibitor of mTOR (mammalian target of rapamycin). Temsirolimus binds to an intracellular protein (FKBP-12), and the protein-drug complex inhibits the activity of mTOR that controls cell division. Inhibition of mTOR activity resulted in a G1 growth arrest in treated tumor cells." ([DailyMed: temsirolimus prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1c207bed-10e3-46f0-ad2c-69d5e5c97736), 버전 2020-03-30; 확인일 2026-11-19). 다만 temsirolimus는 mTOR 억제제로 알려져 있으며, 이 기전에 근거하면 PI3K/AKT/mTOR 경로가 활성화된 종양에서 효과를 기대할 수 있습니다.

연종 육종(soft tissue sarcoma)에서는 이 경로가 자주 활성화되는 것으로 알려져 있습니다. 분화형 및 탈분화형 지방육종은 MDM2/CDK4 증폭과 함께 mTOR 신호 의존성을 보이는 것으로 보고되어 있어, mTOR 억제의 기전적 근거가 될 수 있습니다.

다만 TxGNN 점수(0.9954)는 컴퓨터 기반 예측일 뿐이며, 기전 설명 역시 일반적인 경로 수준의 추론입니다. 지방육종에서 temsirolimus의 효능을 직접 확인한 근거는 아직 없습니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT00949325](https://clinicaltrials.gov/study/NCT00949325) | Phase 1/2 | 완료 | 24 | 재발성 육종에서 temsirolimus + 리포좀 독소루비신 병용의 안전 용량 및 효과 탐색. 지방육종 전용 시험이 아니고 병용요법이라 temsirolimus 단독 기여도를 분리할 수 없으며, 표본이 작음 |
| [NCT01614795](https://clinicaltrials.gov/study/NCT01614795) | Phase 2 | 완료 | 46 | 소아 재발/불응성 고형암(육종)에서 cixutumumab + temsirolimus 병용 평가. 소아 대상이고 지방육종은 드물어 성인 지방육종에 적용하기 어려움 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [20497911](https://pubmed.ncbi.nlm.nih.gov/20497911/) | 2010 | Review | Bulletin du cancer | 희귀 결합조직 종양 및 육종의 표적치료 리뷰. 특정 분자 이상에 따라 육종을 6개 하위군으로 분류하여 표적치료를 논의 |

<!-- review:begin kr-lt-20261225-temsirolimus-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Temsirolimus을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01180049](https://clinicaltrials.gov/study/NCT01180049) | Comparison Of 2 Doses Of Temsirolimus (Torisel) In Patients With Mantle Cell Lymphoma | Phase 4 | Completed | 101 | Severance Hospital, Yonsei University · Samsung Medical Center | 2011-03 – 2018-06 |
| [NCT00631371](https://clinicaltrials.gov/study/NCT00631371) | Study Comparing Bevacizumab + Temsirolimus vs. Bevacizumab + Interferon-Alfa In Advanced Renal Cell Carcinoma Subjects | Phase 3 | Completed | 791 | Samsung Medical Center · Yonsei University Health System-Severance Hospital | 2008-04 – 2015-04 |
| [NCT00474786](https://clinicaltrials.gov/study/NCT00474786) | Temsirolimus Versus Sorafenib As Second-Line Therapy In Patients With Advanced RCC Who Have Failed First-Line Sunitinib | Phase 3 | Completed | 512 | Pfizer Investigational Site | 2007-09 – 2013-01 |
| [NCT01646021](https://clinicaltrials.gov/study/NCT01646021) | Study of Ibrutinib (a Bruton's Tyrosine Kinase Inhibitor), Versus Temsirolimus in Patients With Relapsed or Refractory Mantle Cell Lymphoma Who Have R… | Phase 3 | Completed | 280 | Goyang-si · Seoul | 2012-12-10 – 2016-12-15 |
| [NCT01196429](https://clinicaltrials.gov/study/NCT01196429) | Temsirolimus, Carboplatin, and Paclitaxel as First-Line Therapy in Treating Patients With Newly Diagnosed Stage III-IV Clear Cell Ovarian Cancer | Phase 2 | Completed | 90 | Keimyung University-Dongsan Medical Center · National Cancer Center-Korea · Samsung Medical Center 외 4곳 | 2010-08 – 2015-01 |
| [NCT00494091](https://clinicaltrials.gov/study/NCT00494091) | Study Evaluating The Safety, Efficacy & Pharmacokinetics Of Temsirolimus(CCI-779) In Subjects With Advanced Renal Cell Carcinoma | Phase 2 | Completed | 82 | Pfizer Investigational Site | 2007-02 – 2012-03 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 6건이 확인되었고 그중 6건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-temsirolimus-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200810634 | 토리셀주(템시롤리무스) | 이 약은 무색 투명 ~ 옅은 황색 용액이 들어있는 바이알에 든 주사제이고… | 한국화이자제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200810634/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 표적치료제 (mTOR 억제제) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 |

<!-- review:begin kr-lf-20261225-temsirolimus-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Temsirolimus의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M243603]템시롤리무스 | 1 |
| 업체 | 한국화이자제약(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-temsirolimus-1 -->

## 안전성 고려사항

- **약물 상호작용**: 이번 데이터에서 총 100건의 상호작용이 확인되었으며, 일부 주요 항목은 다음과 같습니다.
  - 중대(Major): Amphotericin B(리포이드 복합체 포함), Dexamethasone, Clarithromycin
  - 중등도(Moderate): Acarbose, Metformin, Pioglitazone, Alogliptin, Canagliflozin, Dapagliflozin, Hydrocortisone, Aprepitant, Cimetidine 등
- **지식그래프상 금기 관련 질환** (허가사항 문구가 아닌 모델 지식그래프 기반): 신장 질환, 간 질환, 고혈당·당뇨병, 당뇨병성 케톤산증, 고지혈증, 뇌졸중/뇌혈관 질환, 고빌리루빈혈증, 간질성 폐질환, 뇌종양 계열 등. 이는 참고용이며 허가사항으로 확인이 필요합니다.

허가사항의 경고 및 금기 정보는 이번 데이터에서 확인되지 않았으므로 허가사항을 직접 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
지방육종에 대한 TxGNN 점수는 매우 높지만, 근거는 지방육종 전용이 아닌 병용요법 시험 2건(소규모 및 소아 대상)과 리뷰 1편에 그칩니다. 또한 허가 적응증과 안전성 정보(경고·금기)가 확인되지 않아 안전성 검토를 진행할 수 없는 상태입니다.

**진행하려면 필요한 것:**
- 식약처(MFDS) 허가사항 문서에서 적응증, 경고, 금기 정보 확보 (현재 진행을 막는 핵심 공백)
- DrugBank 등에서 작용 기전(MOA) 데이터 보충
- 성인 지방육종(특히 분화형/탈분화형)에서 temsirolimus 단독 또는 병용의 효능을 평가한 임상·전임상 근거 탐색
- 지식그래프상 금기 질환(간·신장 질환, 당뇨병, 간질성 폐질환 등)에 대한 환자 선별 및 모니터링 계획 수립

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: temsirolimus prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1c207bed-10e3-46f0-ad2c-69d5e5c97736) |
| 2026-12-01 | „허가·시판 중인 약물“ → 허가 자료상 제품 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 6건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

