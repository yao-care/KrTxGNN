---
layout: default
title: Dexamethasone
parent: 모델 예측만 (L5)
nav_order: 268
drugbank_id: DB01234
evidence_level: L5
indication_count: 9
monitor_inn: "Dexamethasone"
predicted_indications: ["alopecia mucinosa", "telogen effluvium", "Quinquaud's folliculitis decalvans", "alopecia antibody deficiency", "hereditary hypotrichosis with recurrent skin vesicles", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome", "atrichia with papular lesions", "alopecia universalis onychodystrophy vitiligo", "prolapse of lacrimal gland"]
last_modified_at: 2026-11-25
description: "Dexamethasone: 예측 신규 적응증 점액성 탈모증 (alopecia mucinosa) (근거 수준 L5). 기존 적응증: 1. 내분비 장애 : 원발성 및 속발성 부신피질기능부전증, 급성 부신피질기능부전증, 부신성기증후군 2…"
---

# Dexamethasone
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

## Dexamethasone: 점액성 탈모증 (alopecia mucinosa)
{: .text-alpha }

## 한 문장 요약

Dexamethasone은 항염증·면역억제 작용을 가진 글루코코르티코이드 계열 약물로, 국내에서 정제, 주사제, 점안제, 연고, 크림 등 여러 제형으로 허가되어 있습니다.
TxGNN 모델은 **점액성 탈모증(alopecia mucinosa)**에 효과가 있을 수 있다고 예측하지만, 현재 이 질환을 직접 다룬 **임상시험과 문헌은 한 건도 없습니다**.
따라서 모델 예측 단계에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196300064/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200559/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201111067/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199602981/EE); 이 약은 습진·피부염군(진행성 지장각피증, 만성단순태선, 일광피부염 포함), 양진군(구진두드러기 포함), 벌 |
| 예측 신규 적응증 | 점액성 탈모증 (alopecia mucinosa) |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 17건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

허가증 목록은 일부만 확인된 것일 수 있습니다.

## 이 예측이 타당한 이유는?

현재 Dexamethasone의 상세한 작용 기전 데이터는 확보되지 않았습니다. 다만 글루코코르티코이드 계열로서 염증 반응과 면역 반응을 억제한다는 점은 널리 알려져 있습니다.

점액성 탈모증은 모낭 주변에 염증이 생기는 질환입니다. 다른 염증성 탈모 질환과 비슷한 특성이 있어, 모델이 이런 유사성을 반영해 높은 점수를 준 것으로 보입니다.

이 연결은 어디까지나 추정입니다. 이 질환에 대한 임상시험이나 문헌이 없어 직접 뒷받침하는 자료는 없습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-dexamethasone-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Dexamethasone을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02532634](https://clinicaltrials.gov/study/NCT02532634) | Ramosetron, Aprepitant, and Dexamethasone Versus Palonosetron, Aprepitant, and Dexamethasone | Phase 4 | Completed | 292 | St. Vincent'S Hospital · Keimyung University Dongsan Medical Center · Chungnam National University Hospita 외 7곳 | 2015-08-19 – 2018-05-08 |
| [NCT01612702](https://clinicaltrials.gov/study/NCT01612702) | Efficacy and Safety of Single, Low-dose Dexamethasone in Patients After Total Knee Arthroplasty | Phase 4 | Completed | 291 | Joint Reconstruction Center, Seoul National University Bundang Hospital | 2011-04 – 2012-01 |
| [NCT01007500](https://clinicaltrials.gov/study/NCT01007500) | Effect of Dexamethasone Combined With Ondansetron on Postoperative Nausea and Vomiting in Patients With Patient-controlled Analgesia After Video-assis… | Phase 4 | Completed | 123 | Severance Hospital, Yonsei University College of Medicine | 2009-09 – 2010-09 |
| [NCT03194594](https://clinicaltrials.gov/study/NCT03194594) | Dexamethasone and Ketamine on Change of Postoperative Mood | Phase 4 | Completed | 93 | WonwangUH | 2017-05-02 – 2017-06-12 |
| [NCT07699744](https://clinicaltrials.gov/study/NCT07699744) | Intravenous Dexamethasone With Single-Shot Versus Continuous Brachial Plexus Block for Rebound Pain After Shoulder Surgery | Phase 4 | Recruiting | 92 | Seoul National University Hospital | 2026-08-25 – 2027-07-15 |
| [NCT01903720](https://clinicaltrials.gov/study/NCT01903720) | A Safety and Efficacy Study of OZURDEX® in Macular Edema Associated With Branch Retinal Vein Occlusion | Phase 4 | Completed | 71 | Seoul | 2013-07-16 – 2015-03-30 |
| [NCT04448496](https://clinicaltrials.gov/study/NCT04448496) | Prospective Trial of Dexamethasone implAnt for Treatment Naïve diabeTic Macular Edema | Phase 4 | Unknown | 49 | Dong-A University Hospital · Maryknoll Medical Center · Gyeongsang National University Changwon Hospital 외 4곳 | 2020-06-22 – 2021-12-31 |
| [NCT02399657](https://clinicaltrials.gov/study/NCT02399657) | Effect of Dexamethasone Implant in Hard Exudate Complicated With Diabetic Macular Edema | Phase 4 | Unknown | 48 | Gyeongsang National University Hospital · Kosin University Gospel Hospital · Dong-A University hospital 외 5곳 | 2015-02 – 2016-12 |
| [NCT03892434](https://clinicaltrials.gov/study/NCT03892434) | Bevacizumab Versus DEX Implant Followed by Bevacizumab in ME Secondary to BRVO | Phase 4 | Unknown | 40 | Yeungnam university hospital | 2019-03-18 – 2020-06-18 |
| [NCT03995563](https://clinicaltrials.gov/study/NCT03995563) | The Effect of Epidural Steroid Use in Patients With Continous Epidural Block in PHN Patients. | Phase 4 | Unknown | 40 | Kangnam sacred heart hospital | 2019-05-15 – 2020-11-30 |
| [NCT01660867](https://clinicaltrials.gov/study/NCT01660867) | Nebulized 3% Hypertonic Saline in the Treatment of Acute Bronchiolitis in the Emergency Department | Phase 4 | Withdrawn | 0 | Seoul National University Bundang Hospital | 2012-08 – 2014-12 |
| [NCT00366834](https://clinicaltrials.gov/study/NCT00366834) | Intravenous And Oral Casopitant (GW679769) For The Prevention Of Chemotherapy Induced Nausea And Vomiting | Phase 3 | Completed | 1840 | GSK Investigational Site | 2006-07 – 2009-10 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 159건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-dexamethasone-1 -->

## 한국 시판 정보

유효 허가와 취소된 허가가 함께 있습니다(허가 건수와 상태는 빠른 개요 참조). 아래는 허가 중 주요 5건입니다(각 허가의 상태는 아래 표 참조).

<!-- review:begin kr-lic-20261124c-dexamethasone-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “아래는 유효한 단일 성분 허가 중 주요 5건입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목에는 단일 성분 제제와 복합 성분 제제가 함께 있습니다. 이 자료에는 허가의 일부만 수록되어 있습니다. 2026-12-01 수정: 고정된 허가 건수·상태 문구를 삭제했습니다. 최신 현황은 빠른 개요와 표를 참조하십시오. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-dexamethasone-1 -->

<!-- review:begin kr-lic-20261125c-dexamethasone-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “유효 허가는 17건, 취소 허가는 3건입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-25 데이터) 기준으로 수정했습니다: 이 페이지의 자료는 허가의 일부만 수록하고 있어(빠른 개요에 「최소 …건」으로 표시), 본문에 쓴 건수가 전체 건수가 아닙니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125c-dexamethasone-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200201703 | 덱사톱크림(덱사메타손프로피오네이트) | 백색 내지 유백색의 크림제 | 오스틴제약(주) | — | 유효 |
| 198902460 | 페리덱스연고(덱사메타손) | 흰색의 연고제 | (주)녹십자 | — | 유효 |
| 202004515 | 이바나파연고(덱사메타손) | 흰색의 불투명한 연고제 | 태극제약(주) | — | 유효 |
| 196300064 | 부광덱사메타손정 | 백색의 정제 | 부광약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196300064/EE) | 유효 |
| 199602981 | 유한덱사메타손정 | 흰색의 원형정제 | (주)유한양행 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199602981/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-dexamethasone-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Dexamethasone의 자료에는 허가 20건이 있고, 그중 17건이 유효하며 3건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040080]덱사메타손 | 7 |
| 주성분 (MFDS 원문) | [M256848]덱사메타손포스페이트이나트륨 | 6 |
| 주성분 (MFDS 원문) | [M085432]디나트륨인산덱사메타손 | 1 |
| 주성분 (MFDS 원문) | [M084579]덱사메타손프로피오네이트 | 1 |
| 주성분 (MFDS 원문) | [M222954]덱사메타손디나트륨인산염 | 1 |
| 주성분 (MFDS 원문) | [M040080]덱사메타손\|[M202893]네오마이신황산염\|[M233313]폴리믹신B황산염 | 1 |
| 업체 | (주)유한양행 | 2 |
| 업체 | 한국노바티스(주) | 2 |
| 업체 | 부광약품(주) | 1 |
| 업체 | (주)마더스제약 | 1 |
| 업체 | 대한뉴팜(주) | 1 |
| 업체 | 그 밖에 10종 | 10 |
| 제형 구성 | 단일제 | 16 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 17건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-dexamethasone-1 -->

## 안전성 고려사항

- **주요 경고 및 금기**: 허가사항의 경고·금기 정보는 이번 자료에 포함되지 않았으므로, 허가사항을 직접 참조하세요.
- **약물 상호작용**: 총 100건이 확인되었고, 그중 20건을 검토했습니다.
  - **Major**: Fentanyl, Adalimumab
  - **Moderate**: Zidovudine, Paclitaxel, Isotretinoin, Abemaciclib, Acalabrutinib, Acarbose, Acebutolol, Acetazolamide, Codeine, Dihydrocodeine, Ibuprofen, Ketorolac, Nifedipine 등
  - **Minor**: Dolutegravir, Lidocaine, Formoterol

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 점액성 탈모증에 대한 임상시험과 문헌이 없어 근거 수준이 L5(모델 예측만 존재)입니다.
- 높은 예측 점수만으로는 진행을 판단할 수 없습니다.

**진행하려면 필요한 것:**
- 점액성 탈모증에서 Dexamethasone 또는 다른 코르티코스테로이드의 효과를 다룬 증례·관찰연구·임상시험 확인
- Dexamethasone의 작용 기전(MOA) 데이터 확보
- 허가사항의 경고·금기 정보 확보
- 투여 경로(국소 또는 전신) 적합성 검토
- 전신 투여 시 약물 상호작용 관리 계획 수립

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | 단일·복합 표기: “아래는 유효한 단일 성분 허가 중 주요 5건입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-12-01 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-25 | 허가 건수: “유효 허가는 17건, 취소 허가는 3건입니다.” → 건수를 쓰지 않도록 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 17건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

