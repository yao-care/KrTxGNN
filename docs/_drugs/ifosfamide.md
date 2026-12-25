---
layout: default
title: Ifosfamide
parent: 모델 예측만 (L5)
nav_order: 413
evidence_level: L5
indication_count: 9
monitor_inn: "Ifosfamide"
predicted_indications: ["unclassified myelodysplastic syndrome", "partial deletion of the long arm of chromosome 5", "refractory cytopenia of childhood", "severe congenital hypochromic anemia with ringed sideroblasts", "aregenerative anemia", "rhabdomyosarcoma (disease)", "myelodysplastic syndrome", "monocytic leukemia", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
last_modified_at: 2026-11-24
description: "Ifosfamide: 예측 신규 적응증 미분류 골수이형성증후군 (근거 수준 L5). 기존 적응증: 기관지암, 소세포기관지암, 난소암, 유방암, 고환종, 췌장암, 악성림프종, 골육종, 연조직 육종(평활근종…"
---

# Ifosfamide
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **9** 건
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

## Ifosfamide: 기존 허가 적응증 미확인에서 미분류 골수이형성증후군으로
{: .text-alpha }

## 한 문장 요약

Ifosfamide는 알킬화 계열 항암제로, 한국 허가 자료의 제품은 부광약품의 주사제(홀록산주)입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). 다만 허가 적응증의 본문 텍스트는 이번 데이터에서 확인되지 않았습니다. TxGNN 모델은 **미분류 골수이형성증후군(unclassified myelodysplastic syndrome)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 **임상시험은 0건, 문헌도 0건**이어서 근거는 모델 예측 수준에 그칩니다. 오히려 알킬화제는 치료 관련 골수이형성증의 원인으로 알려져 있어 안전성 신호가 반대 방향을 가리킵니다.

<!-- review:begin kr-lic-20261201s-ifosfamide-2 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Ifosfamide는 한국에서 부광약품의 주사제(홀록산주)로 허가된 알킬화 계열 항암제입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-ifosfamide-2 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 기관지암, 소세포기관지암, 난소암, 유방암, 고환종, 췌장암, 악성림프종, 골육종, 연조직 육종(평활근종, 횡문근종, 연골육종), 자궁경부암, 두경부암, 유잉육종 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200804588/EE)) |
| 예측 신규 적응증 | 미분류 골수이형성증후군 |
| TxGNN 예측 점수 | 0.9971 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Ifosfamide 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “이포스파미드는 세포독성 활성을 나타내기 위해 간 시토크롬 P450 동종효소에 의한 대사 활성화가 필요한 전구약물이다. 활성화는 고리 탄소 원자의 수산화에 의해 일어나며, 이를 통해 불안정한 중간체인 4-히드록시이포스파미드와 그 고리가 열린 알도 호변이성체가 형성되고, 이것이 분해되어 세포독성 및 요로독성 화합물인 아크롤레인과 알킬화제인 이소포스포라미드 머스타드가 생성된다.” 영어 원문: "Ifosfamide is a prodrug that requires metabolic activation by hepatic cytochrome P450 isoenzymes to exert its cytotoxic activity. Activation occurs by hydroxylation at the ring carbon atom forming the unstable intermediate 4-hydroxyifosfamide and its ring-opened aldo tautomer, which decomposes to yield the cytotoxic and urotoxic compound acrolein and an alkylating isophosphoramide mustard." ([DailyMed: Ifex (ifosfamide) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b7241707-7538-4d1a-91e7-3a25a91e0b9a), 버전 2026-10-07; 확인일 2026-11-19). 알려진 정보에 따르면 Ifosfamide는 간에서 활성화되는 DNA 알킬화 전구약물로, 세포독성 항암제 계열입니다.

이 계열은 육종 등 고형암에서 활성이 확립되어 있습니다. 반면 골수이형성증후군은 골수 기능 부전 질환이며, 알킬화제는 골수억제를 일으키고 치료 관련 골수이형성증(특히 5번 염색체 장완 결손 형태)과 연관되어 있습니다. 따라서 이 예측은 기전상 뒷받침되기 어렵고, 점수가 높은 이유는 치료 효과가 아니라 이상반응 연관성을 반영했을 가능성이 있습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-ifosfamide-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Ifosfamide을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00954174](https://clinicaltrials.gov/study/NCT00954174) | Paclitaxel and Carboplatin or Ifosfamide in Treating Patients With Newly Diagnosed, Persistent or Recurrent Uterine, Ovarian, Fallopian Tube, or Perit… | Phase 3 | Unknown | 637 | Keimyung University-Dongsan Medical Center · National Cancer Center-Korea · Asan Medical Center 외 3곳 | 2009-08-17 |
| [NCT06230224](https://clinicaltrials.gov/study/NCT06230224) | A Trial to Learn How Effective and Safe Odronextamab is Compared to Standard of Care for Adult Participants With Previously Treated Aggressive B-cell… | Phase 3 | Active Not Recruiting | 216 | National Cancer Center · St. Vincent Hospital - The Catholic University of Korea · Pusan National University Yangsan Hospital 외 9곳 | 2024-02-15 – 2028-05-29 |
| [NCT02703272](https://clinicaltrials.gov/study/NCT02703272) | A Safety and Efficacy Study of Ibrutinib in Pediatric and Young Adult Participants With Relapsed or Refractory Mature B-cell Non-Hodgkin Lymphoma | Phase 3 | Terminated | 72 | Seoul | 2016-07-01 – 2021-06-11 |
| [NCT05590572](https://clinicaltrials.gov/study/NCT05590572) | A Study of Sulfatinib on Relapsed or Refractory Drug Resistant Osteosarcoma | Phase 1/2 | Not Yet Recruiting | 148 | Department of Orthopedic Surgery Chonnam National University | 2023-01 – 2027-12 |
| [NCT02638428](https://clinicaltrials.gov/study/NCT02638428) | Genomics-Based Target Therapy for Children With Relapsed or Refractory Malignancy | Phase 2 | Unknown | 90 | Samsung Medical Center | 2015-12 – 2023-12 |
| [NCT04154189](https://clinicaltrials.gov/study/NCT04154189) | A Study to Compare the Efficacy and Safety of Ifosfamide and Etoposide With or Without Lenvatinib in Children, Adolescents and Young Adults With Relap… | Phase 2 | Completed | 81 | National Cancer Center · Asan Medical Center · Samsung Medical Center 외 2곳 | 2020-03-23 – 2023-08-17 |
| [NCT05533775](https://clinicaltrials.gov/study/NCT05533775) | A Study to Evaluate Glofitamab Monotherapy and Glofitamab + Chemoimmunotherapy in Pediatric and Young Adult Participants With Relapsed/Refractory Matu… | Phase 1/2 | Recruiting | 65 | Seoul National University Hospital- Pediatric Site · Asan Medical Center | 2022-11-16 – 2032-11-30 |
| [NCT02771743](https://clinicaltrials.gov/study/NCT02771743) | Response-based Treatment of High-risk Neuroblastoma | Phase 2 | Unknown | 54 | Samsung Medical Center | 2015-04 – 2023-03 |
| [NCT03628131](https://clinicaltrials.gov/study/NCT03628131) | Combination Chemotherapy With Pazopanib in Children and Adolescents With Relapsed/Refractory Solid Tumors | Phase 1/2 | Unknown | 46 | Samsung Medical Center | 2018-10 – 2025-07 |
| [NCT01784107](https://clinicaltrials.gov/study/NCT01784107) | A Phase Ib/II Trial of Belotecan and Ifosfamide in Patients With Extensive Disease of Small Cell Lung Cancer | Phase 1/2 | Unknown | 45 | Gachon University Gil Medical Center | 2011-07 |
| [NCT05455918](https://clinicaltrials.gov/study/NCT05455918) | Paclitaxel/Ifosfamide/Cisplatin Chemotherapy for High Risk Pediatric Germ Cell Tumor | Phase 2 | Recruiting | 42 | Yonsei University Health System, Severance Hospital | 2020-07-26 – 2028-06 |
| [NCT02784015](https://clinicaltrials.gov/study/NCT02784015) | Response Based Treatment for Children With Unresectable Localized Soft Tissue Sarcoma | Phase 2 | Unknown | 41 | Samsung Medical Center | 2016-05 – 2023-05 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 14건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-ifosfamide-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200804588 | 홀록산주1000밀리그람(이포스파마이드) | 흰색의 결정성 가루가 들어있는 바이알 | 부광약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200804588/EE) | 유효 |

<!-- licenses:end -->

제조사는 부광약품(주)이며 단일 성분 제제입니다. 허가 상태는 빠른 개요와 위 표에 있습니다.

<!-- review:begin kr-lic-20261201s-ifosfamide-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “허가 상태는 유효로 기록되어 있습니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-ifosfamide-1 -->

## 세포독성

아래 내용은 이번에 정리된 데이터에 약물 독성 정보가 없어, 이 약물 계열에 대한 일반적인 약리학 지식에 근거했습니다. 자세한 내용은 허가사항의 경고 및 주의사항을 참조하세요.

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 약물 (알킬화제) |
| 골수억제 위험 | 중~고 (용량 의존적) |
| 구토 유발성 등급 | 중~고 (용량에 따라 다름) |
| 모니터링 항목 | CBC(분류 포함), 신기능, 소변 검사(출혈성 방광염), 신경학적 상태 |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

<!-- review:begin kr-lf-20261225-ifosfamide-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Ifosfamide의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M085777]이포스파마이드 | 1 |
| 업체 | 부광약품(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-ifosfamide-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건이 조회되었으며, 이 중 20건이 확인되었습니다. 대부분 중등도(Moderate) 수준입니다.
  - 항진균제: Amphotericin B, Amphotericin B (lipid complex)
  - 혈당강하제: Chlorpropamide, Glimepiride, Glipizide, Glyburide, Tolazamide, Acetohexamide, Nateglinide, Repaglinide
  - 아미노글리코시드계: Kanamycin, Neomycin
  - 구토 조절 및 중추신경계 약물: Aprepitant, Metoclopramide, Dronabinol, Nabilone, Scopolamine, Bupropion, Morphine
  - 경미(Minor): Levofloxacin

주요 경고와 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
이 질환을 직접 다룬 임상시험과 문헌이 없어 근거 수준은 L5(모델 예측만 있음)입니다. 알킬화제가 치료 관련 골수이형성증과 연관된다는 점에서 기전상 타당성도 낮아, 현 단계에서 진행을 권하기 어렵습니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기, 허가 적응증 본문) 확보 및 분석
- 작용 기전 데이터 보완
- 골수이형성증후군에서의 치료 효과를 직접 검증한 임상 또는 전임상 근거
- 치료 관련 골수이형성증 위험에 대한 안전성 평가

**참고:** 같은 예측 목록의 횡문근육종(rhabdomyosarcoma)은 Ifosfamide 병용요법의 임상시험과 문헌이 상대적으로 많습니다. 다만 Phase 3 시험은 주로 성인 연부조직육종을 대상으로 한 것이라, 횡문근육종 자체를 직접 입증한 근거는 제한적입니다. 이 후보는 별도로 검토하는 것이 좋습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Ifex (ifosfamide) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b7241707-7538-4d1a-91e7-3a25a91e0b9a) |
| 2026-12-01 | „허가 상태는 유효“ → 빠른 개요와 표 안내 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | „홀록산주로 허가된“ → 허가 자료의 제품 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

