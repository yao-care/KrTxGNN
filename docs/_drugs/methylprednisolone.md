---
layout: default
title: Methylprednisolone
parent: 모델 예측만 (L5)
nav_order: 511
drugbank_id: DB00959
evidence_level: L5
indication_count: 8
monitor_inn: "Methylprednisolone"
predicted_indications: ["alopecia mucinosa", "telogen effluvium", "Quinquaud's folliculitis decalvans", "alopecia antibody deficiency", "hereditary hypotrichosis with recurrent skin vesicles", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome", "atrichia with papular lesions", "alopecia universalis onychodystrophy vitiligo"]
last_modified_at: 2026-11-24
description: "Methylprednisolone: 예측 신규 적응증 점액성 탈모증 (alopecia mucinosa) (근거 수준 L5). 기존 적응증: 1. 내분비 장애 : 원발성 및 속발성 부신피질 기능부전증(히드로코르티손이나 코르티손이 1차 선택…"
---

# Methylprednisolone
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **8** 건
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

## Methylprednisolone: 점액성 탈모증 (alopecia mucinosa)
{: .text-alpha }

## 한 문장 요약

Methylprednisolone은 글루코코르티코이드 계열의 항염증 약물로, 한국에서 주로 단일 성분 정제로 시판되고 있습니다(수출용 주사제도 허가). TxGNN 모델은 **점액성 탈모증(alopecia mucinosa)**에 효과가 있을 수 있다고 예측합니다(예측 점수 0.9999). 다만 이 질환을 직접 다룬 임상시험과 문헌은 **0건**이어서, 현재는 모델 예측 단계입니다.

<!-- review:begin kr-lic-20261201f-methylprednisolone-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “한국에서 단일 성분 정제로 시판되고 있습니다.” 정정: 원래 문장은 일부 허가 품목만 보고 제형을 단정하거나 일부 제형만 적었습니다. 같은 성분의 허가 품목 전체(원래 수집 규칙으로 집계된 품목; 식품의약품안전처 품목허가 상세 자료 2026-03과 현행 nedrug 허가 목록)의 제형으로 확인해 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보 (품목허가 상세 자료 2026-03, 현행 허가 목록)](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201f-methylprednisolone-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 내분비 장애 : 원발성 및 속발성 부신피질 기능부전증(히드로코르티손이나 코르티손이 1차 선택 약물이며,필요한 경우 광질코르티코이드와 병용해서 합성 코르티코이드를 사용할 수도 있고, 특히 영아기에는 광질코르티코이드를 병용하는 것이 중요함), 선천성 부신이상 증식, 암에 수반된… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201804425/EE)) |
| 예측 신규 적응증 | 점액성 탈모증 (alopecia mucinosa) |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

허가증 수는 현재 확인된 목록 기준이며, 전체 목록의 일부일 수 있습니다.

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Methylprednisolone 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “염류 저류 특성도 갖는 천연 글루코코르티코이드(히드로코르티손 및 코르티손)는 부신피질 기능부전 상태에서 대체 요법으로 사용된다. 이들의 합성 유사체는 주로 여러 장기계 질환에서 강력한 항염 효과를 위해 사용된다.” 영어 원문: "Naturally occurring glucocorticoids (hydrocortisone and cortisone), which also have salt-retaining properties, are used as replacement therapy in adrenocortical deficiency states. Their synthetic analogs are primarily used for their potent anti-inflammatory effects in disorders of many organ systems." ([DailyMed: methylprednisolone prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=97256c7e-5694-4148-926f-594b9d5c34f4), 버전 2026-07-01; 확인일 2026-11-19). 다만 Methylprednisolone은 글루코코르티코이드 계열로 알려져 있어, 염증 반응을 억제하는 작용이 기대됩니다.

점액성 탈모증(모낭 점액증)은 모낭에 점액(mucin)이 침착되고 림프구 침윤이 동반되는 질환입니다. 항염증 작용이 있는 글루코코르티코이드가 이 염증성 침윤에 작용할 가능성은 이론적으로 있습니다.

그러나 이는 예측 수준의 추정입니다. 이 질환에 대한 임상시험이나 문헌이 확인되지 않았습니다. 높은 예측 점수는 다른 탈모 질환과의 유사성에서 비롯되었을 가능성이 큽니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-methylprednisolone-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Methylprednisolone을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT03794492](https://clinicaltrials.gov/study/NCT03794492) | Impact of Lymphocyte Anti-metabolite Immunosuppressions on Donor-Specific Anti-HLA Antibody and Kidney Graft Outcome | Phase 4 | Completed | 169 | Ajou University Hospital | 2018-03-31 – 2023-04-27 |
| [NCT01941589](https://clinicaltrials.gov/study/NCT01941589) | Corticosteroids+5-aminosalicylic Acid Compared to Corticosteroids in the Treatment of Moderate-severe Ulcerative Colitis | Phase 4 | Completed | 149 | nstitute of Gastroenterology and Department of Internal Medicine, Yonsei University College of Medicine | 2013-09 – 2021-04 |
| [NCT06717347](https://clinicaltrials.gov/study/NCT06717347) | A Study to Evaluate Zilovertamab Vedotin (MK-2140) Combination With Rituximab Plus Cyclophosphamide, Doxorubicin, and Prednisone (R-CHP) Versus Rituxi… | Phase 3 | Recruiting | 1046 | National Cancer Center- Center for Hemotologic malignancy ( Site 3806) · Pusan National University Hospital ( Site 3804) · Chungnam National University Hospital ( Site 3801) 외 4곳 | 2025-01-27 – 2032-03-29 |
| [NCT03139604](https://clinicaltrials.gov/study/NCT03139604) | GRAVITAS-301: A Study of Itacitinib or Placebo in Combination With Corticosteroids for Treatment of Acute Graft-Versus-Host Disease | Phase 3 | Completed | 439 | Seoul National University Hospital | 2017-07-19 – 2020-07-13 |
| [NCT04270409](https://clinicaltrials.gov/study/NCT04270409) | Isatuximab in Combination With Lenalidomide and Dexamethasone in High-risk Smoldering Multiple Myeloma | Phase 3 | Active Not Recruiting | 337 | Investigational Site Number :4100004 · Investigational Site Number :4100003 · Investigational Site Number :4100001 외 1곳 | 2020-06-16 – 2033-10-21 |
| [NCT01974024](https://clinicaltrials.gov/study/NCT01974024) | Dexamethasone-induced Hiccup in Chemotherapy Patients Treated by Methylprednisolone Rotation | Phase 3 | Completed | 65 | Gyeongsang National University Hospital · Chungang University Hospital | 2013-10-01 – 2016-07-31 |
| [NCT02098330](https://clinicaltrials.gov/study/NCT02098330) | The Efficacy of Steroid Therapy in Vestibular Neuritis | Phase 3 | Completed | 40 | Asan Medical Center | 2014-03 – 2015-06 |
| [NCT00290602](https://clinicaltrials.gov/study/NCT00290602) | Early Low Dose Steroid Therapy of Acute Respiratory Distress Syndrome | Phase 2 | Completed | 40 | National Cancer Center | 2004-02 – 2006-12 |
| [NCT02664493](https://clinicaltrials.gov/study/NCT02664493) | The Effect of Steroid Pulse Therapy for the Reduction of Acute Rejection Episode in Subclinical Borderline Changes | N/A | Unknown | 154 | Samsung medical center | 2016-02 – 2020-07 |
| [NCT00521430](https://clinicaltrials.gov/study/NCT00521430) | Donor Stem Cell Transplant After Conditioning Therapy in Treating Patients With Hematologic Cancer, Recurrent or Metastatic Solid Tumor, or Other Dise… | N/A | Completed | 30 | Asan Medical Center - University of Ulsan College of Medicine | 2004-04 – 2008-09 |
| [NCT01277731](https://clinicaltrials.gov/study/NCT01277731) | Methylprednisolone Replacement for Dexamethasone-induced Hiccup | N/A | Withdrawn | 0 | Gyeongsang University Hospital | 2010-07 – 2011-12 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 11건이 확인되었고 그중 11건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-methylprednisolone-1 -->

## 한국 시판 정보

확인된 허가증 건수와 상태는 빠른 개요와 아래 표에 있습니다. 아래는 그중 주요 5건입니다.

<!-- review:begin kr-lic-20261124c-methylprednisolone-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “확인된 허가증은 모두 단일 성분 제제이며 유효 상태입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 이 자료에는 허가의 일부만 수록되어 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-methylprednisolone-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201804425 | 프레드윈정(메틸프레드니솔론) | 백색의 원형정제 | 일성아이에스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201804425/EE) | 유효 |
| 200403914 | 프레솔론정16밀리그람(메칠프레드니솔론)[수출명:MepredsoleTab.](수출용) | 백색의 원형 정제 | 대한뉴팜(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200403914/EE) | 유효 |
| 201207586 | 코니솔론정4밀리그램(메틸프레드니솔론) | 흰색의 타원형정제 | 코오롱제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201207586/EE) | 유효 |
| 201601595 | 메솔롬정(메틸프레드니솔론) | 흰색의 타원형정제 | 아이큐어(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201601595/EE) | 유효 |
| 200300111 | 메솔론정(메틸프레드니솔론) | 백색의 원형정제 | 동광제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200300111/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-methylprednisolone-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Methylprednisolone의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M223027]메틸프레드니솔론 | 18 |
| 주성분 (MFDS 원문) | [M040162]메칠프레드니솔론 | 2 |
| 업체 | 일성아이에스(주) | 1 |
| 업체 | 대한뉴팜(주) | 1 |
| 업체 | 코오롱제약(주) | 1 |
| 업체 | 아이큐어(주) | 1 |
| 업체 | 동광제약(주) | 1 |
| 업체 | 그 밖에 15종 | 15 |
| 제형 구성 | 단일제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-methylprednisolone-1 -->

## 안전성 고려사항

- **약물 상호작용**: 약물 상호작용 조회 결과 100건이 확인되었습니다. 주요 항목은 다음과 같습니다.
  - **Major 등급**: Bupropion, Clarithromycin
  - **Moderate 등급**: 혈당강하제(Acarbose, Metformin, Pioglitazone, Alogliptin, Saxagliptin, Canagliflozin, Dapagliflozin, Empagliflozin, Chlorpropamide, Albiglutide, Dulaglutide), Amphotericin B, Aprepitant, Acetylsalicylic acid 등
  - **Minor 등급**: Zinc sulfate

그 외 경고·금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 점액성 탈모증에 대한 임상시험과 문헌이 없고, 근거는 모델 예측뿐이어서 근거 수준이 L5입니다.
- 높은 예측 점수만으로는 임상적 유용성을 판단하기 어렵습니다.

**진행하려면 필요한 것:**
- 점액성 탈모증에서 글루코코르티코이드 사용을 직접 다룬 증례, 관찰 연구 또는 임상시험 근거
- 상세한 작용 기전 데이터
- 허가사항(경고·금기)의 확인과 안전성 검토
- 병용약물(혈당강하제, Clarithromycin, Bupropion 등)에 대한 상호작용 관리 계획

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: methylprednisolone prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=97256c7e-5694-4148-926f-594b9d5c34f4) |
| 2026-11-24 | 단일·복합 표기: “확인된 허가증은 모두 단일 성분 제제이며 유효 상태입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | 제형: 주로 정제, 수출용 주사제도 있음 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보 (품목허가 상세 자료 2026-03, 현행 허가 목록)](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 11건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

