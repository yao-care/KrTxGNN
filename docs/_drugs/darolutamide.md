---
layout: default
title: Darolutamide
parent: 모델 예측만 (L5)
nav_order: 252
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Darolutamide: 예측 신규 적응증 동형접합 가족성 고콜레스테롤혈증 (Homozygous Familial Hypercholesterolemia) (근거 수준 L5). 기존 적응증: 1. 고위험 비전이성 거세저항성 전립선암(nmCRPC) 환자의 치료 2. 호르몬 반응성 전이성…"
monitor_inn: "Darolutamide"
predicted_indications: ["homozygous familial hypercholesterolemia", "multiple endocrine neoplasia", "HIV infectious disease"]
---

# Darolutamide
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

## Darolutamide: 전이성 전립선암에서 동형접합 가족성 고콜레스테롤혈증으로
{: .text-alpha }

## 한 문장 요약

Darolutamide는 비스테로이드성 안드로겐 수용체 길항제로, 전립선암 치료제입니다(한국의 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조).
TxGNN 모델은 **동형접합 가족성 고콜레스테롤혈증(Homozygous Familial Hypercholesterolemia)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다.
모델 예측만 존재하는 단계이므로 현재로서는 보류를 권장합니다.

<!-- review:begin kr-lic-20261201s-darolutamide-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Darolutamide는 비스테로이드성 안드로겐 수용체 길항제로, 한국에서 전립선암 치료제로 허가·시판되고 있습니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-darolutamide-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 고위험 비전이성 거세저항성 전립선암(nmCRPC) 환자의 치료 2. 호르몬 반응성 전이성 전립선암(mHSPC) 환자의 치료에 안드로겐 차단요법(ADT)와 병용 3. 호르몬 반응성 전이성 전립선암(mHSPC) 환자의 치료에 도세탁셀 및 안드로겐 차단요법(ADT)과 병용 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202003894/EE)) |
| 예측 신규 적응증 | 동형접합 가족성 고콜레스테롤혈증 (Homozygous Familial Hypercholesterolemia) |
| TxGNN 예측 점수 | 0.9911 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Darolutamide 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “다로루타마이드는 안드로겐 수용체(AR) 억제제이다. 다로루타마이드는 안드로겐 결합, AR 핵 내 이동 및 AR 매개 전사를 경쟁적으로 억제한다. 주요 대사체인 케토다로루타마이드는 시험관 내에서 다로루타마이드와 유사한 활성을 나타냈다.” 영어 원문: "Darolutamide is an androgen receptor (AR) inhibitor. Darolutamide competitively inhibits androgen binding, AR nuclear translocation, and AR-mediated transcription. A major metabolite, ketodarolutamide, exhibited similar in vitro activity to darolutamide." ([DailyMed: Nubeqa (darolutamide) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a7cb212-56e4-4b9d-a73d-bfee7fe4735e), 버전 2026-09-28; 확인일 2026-11-19). 알려진 정보에 따르면 Darolutamide는 비스테로이드성 안드로겐 수용체 길항제이며, 전립선암 치료 영역에서 사용되는 약물입니다.

반면 동형접합 가족성 고콜레스테롤혈증은 LDL 수용체 경로의 결함으로 발생하는 유전성 질환입니다. 안드로겐 수용체 차단과 이 질환의 병태생리 사이에서 타당한 기전적 연결고리는 확인되지 않았습니다.

따라서 높은 예측 점수는 TxGNN 모델(딥러닝)의 예측 결과일 뿐이며, 모델이 학습한 관련 질환 간 유사성을 반영할 수 있으나 생물학적 근거는 아닙니다. 임상적·문헌적 뒷받침이 없으며, 기전상 적용 가능하다고 보기 어렵습니다.

<!-- review:begin kr-lt-20261225-darolutamide-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Darolutamide을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT06120491](https://clinicaltrials.gov/study/NCT06120491) | Saruparib (AZD5305) vs Placebo in Men With Metastatic Castration-Sensitive Prostate Cancer Receiving Physician's Choice New Hormonal Agents | Phase 3 | Active Not Recruiting | 1898 | Research Site | 2023-11-21 – 2031-04-30 |
| [NCT02200614](https://clinicaltrials.gov/study/NCT02200614) | Efficacy and Safety Study of Darolutamide (ODM-201) in Men With High-risk Non-metastatic Castration-resistant Prostate Cancer | Phase 3 | Completed | 1509 | Gwangju · Cheongju-si · Seoul 외 2곳 | 2014-09-12 – 2021-06-14 |
| [NCT07711002](https://clinicaltrials.gov/study/NCT07711002) | Saruparib in Combination With Physician's Choice of ARPI in Patients With mHSPC Previously Treated With Docetaxel or 177Lu-PSMA Therapy Without Diseas… | Phase 3 | Recruiting | 1330 | Research Site | 2026-09-15 – 2033-05-27 |
| [NCT02799602](https://clinicaltrials.gov/study/NCT02799602) | Darolutamide in Addition to Standard Androgen Deprivation Therapy and Docetaxel in Metastatic Hormone-Sensitive Prostate Cancer | Phase 3 | Completed | 1306 | Gwangju · Guri-si · Seongnam-si 외 3곳 | 2016-11-30 – 2023-04-11 |
| [NCT04464226](https://clinicaltrials.gov/study/NCT04464226) | Study to Continue Treatment With Darolutamide in Patients Who Have Been Participating in Previous Darolutamide Studies Supported by Bayer | Phase 3 | Active Not Recruiting | 774 | Chungbuk National University Hospital \| Urology · Kyungpook National University Chilgok Hospital \| Urology · Keimyung University Dongsan Medical Center \| Urology 외 8곳 | 2020-10-20 – 2028-06-26 |
| [NCT07611110](https://clinicaltrials.gov/study/NCT07611110) | AZD2265 Compared With Standard of Care in PSMA-positive Metastatic Castration-resistant Prostate Cancer (VECTRA-01) | Phase 3 | Recruiting | 670 | Research Site | 2026-05-04 – 2030-06-06 |
| [NCT07190300](https://clinicaltrials.gov/study/NCT07190300) | TulmiSTAR-02: A Phase I/II Open-label Study of Tulmimetostat in Combination With Darolutamide vs. Darolutamide, and Tulmimetostat With Abiraterone in… | Phase 1/2 | Recruiting | 181 | Novartis Investigative Site | 2026-01-13 – 2032-08-02 |
| [NCT07277270](https://clinicaltrials.gov/study/NCT07277270) | A Study of GSK5764227 in Combination With Standard of Care (SoC) or Other Agents in Participants With Advanced Solid Tumors | Phase 1/2 | Recruiting | 83 | GSK Investigational Site | 2025-12-03 – 2030-05-01 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 8건이 확인되었고 그중 8건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-darolutamide-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202003894 | 뉴베카정300밀리그램(다로루타마이드) | 흰색-미색의 타원형 필름코팅정 | 바이엘코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202003894/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 표적/호르몬 치료제 (비스테로이드성 안드로겐 수용체 길항제) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 |

<!-- review:begin kr-lf-20261225-darolutamide-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Darolutamide의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M278777]다로루타마이드 | 1 |
| 업체 | 바이엘코리아(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-darolutamide-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건의 상호작용이 기록되어 있으며, 그중 주요(Major) 등급은 다음과 같습니다.
  - Dexamethasone
  - Eluxadoline
  - Rosuvastatin

  중등도(Moderate) 등급에는 Clarithromycin, Empagliflozin, Glyburide, Repaglinide, Simvastatin, Sulfasalazine, Cobicistat, Deferasirox, Eltrombopag 등이 포함됩니다. 특히 고콜레스테롤혈증 치료에 쓰이는 스타틴계(Rosuvastatin, Simvastatin)와의 상호작용이 있어, 이 방향으로 검토할 경우 실제적인 우려 사항이 됩니다.

주요 경고와 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 높지만(0.9911) 임상시험과 문헌 근거가 없고 기전적 연결고리도 확인되지 않아 L5 수준에 머뭅니다. 게다가 스타틴계와의 주요 상호작용이 보고되어 있어 이 적응증으로 진행할 근거가 부족합니다.

**진행하려면 필요한 것:**
- 안드로겐 수용체 신호와 LDL 수용체 경로 간 연관성을 보여주는 전임상·기전 연구
- 허가사항(경고·금기) 확인 및 안전성 검토
- 상세한 약물 작용 기전(MOA) 데이터 확보

---

### 참고: 다른 예측 적응증 검토 결과

이 보고서는 점수 1위 예측을 기준으로 작성되었으며, 같은 약물의 다른 예측도 모두 **Hold**입니다.

| 순위 | 예측 적응증 | 점수 | 근거 수준 | 비고 |
|-----|-----------|------|---------|------|
| 2 | 다발성 내분비 종양 (Multiple Endocrine Neoplasia) | 0.9906 | L5 | 연결된 임상시험 2건은 전립선암 대상이며 MEN과 직접 관련 없음 |
| 3 | HIV 감염 | 0.9904 | L5 | 항바이러스 기전 없음 |

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Nubeqa (darolutamide) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a7cb212-56e4-4b9d-a73d-bfee7fe4735e) |
| 2026-12-01 | „허가·시판되고 있음“ → 표 안내 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 8건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

