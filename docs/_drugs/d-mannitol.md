---
layout: default
title: D-Mannitol
parent: 모델 예측만 (L5)
nav_order: 299
evidence_level: L5
indication_count: 9
drugbank_id: DB00742
monitor_inn: "Mannitol"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "acute pulmonary heart disease", "exercise-induced malignant hyperthermia", "familial periodic paralysis", "hypokalemic periodic paralysis", "congenital multicore myopathy with external ophthalmoplegia", "moderate multiminicore disease with hand involvement", "nephrogenic diabetes insipidus", "central core myopathy"]
last_modified_at: 2026-12-20
description: "D-Mannitol: 예측 신규 적응증 신장성 항이뇨호르몬 부적절 분비 증후군 (nephrogenic syndrome of inappropriate antidiuresis) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# D-Mannitol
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

## D-Mannitol: 신장성 항이뇨호르몬 부적절 분비 증후군 (nephrogenic syndrome of inappropriate antidiuresis)
{: .text-alpha }

## 한 문장 요약

D-만니톨은 삼투성 이뇨 작용을 가진 약물로, 국내에서 주사제와 흡입제 등으로 허가되어 있습니다.
TxGNN 모델은 **신장성 항이뇨호르몬 부적절 분비 증후군(nephrogenic syndrome of inappropriate antidiuresis)**에 효과가 있을 수 있다고 예측하지만, 이를 직접 뒷받침하는 임상시험은 없고 저하나트륨혈증 평가에 관한 일반 문헌 **1편**만 확인되었습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197100027/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199101334/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200805048/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197500054/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197100029/EE);  |
| 예측 신규 적응증 | 신장성 항이뇨호르몬 부적절 분비 증후군 (nephrogenic syndrome of inappropriate antidiuresis) |
| TxGNN 예측 점수 | 0.9997 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 9건 / 전체 9건) |
| 허가증 수 | 9건 (유효 9건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 D-Mannitol 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “만니톨은 정맥 투여 시 주로 세포외 공간에 국한되는 비교적 작은 분자 크기의 용질로서 삼투성 이뇨 효과를 나타낸다. 만니톨은 사구체 여과액의 삼투질 농도를 높여 세뇨관의 수분 재흡수를 저해하고 나트륨 및 염화물의 배설을 증가시킨다.” 영어 원문: "Mannitol, when administered intravenously, exerts its osmotic diuretic effect as a solute of relatively small molecular size being largely confined to the extracellular space. Mannitol hinders tubular reabsorption of water and enhances excretion of sodium and chloride by elevating the osmolarity of the glomerular filtrate." ([DailyMed: Osmitrol (mannitol) prescribing information, Baxter Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d914965-7001-45cb-ba51-d7c5964b05bc), 버전 2025-08-26; 확인일 2026-12-20). 일반적으로 만니톨은 삼투성 이뇨제로 알려져 있어, 이론상 자유수 배설을 촉진할 가능성을 생각해 볼 수 있습니다.

그러나 이 질환은 바소프레신 V2 수용체의 기능 획득 변이로 발생하며, 삼투압 부하는 확립된 치료법이 아닙니다. 연결된 문헌도 저하나트륨혈증 평가 시 흔한 함정을 다룬 일반 리뷰 1편뿐이어서 약물 특이적 근거를 제공하지 못합니다. 높은 TxGNN 점수는 네트워크 기반 예측일 뿐, 임상적 타당성을 입증하지 않습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [26706473](https://pubmed.ncbi.nlm.nih.gov/26706473/) | 2016 | Review | European Journal of Internal Medicine | 저하나트륨혈증 환자 평가 시 흔한 함정 10가지를 정리한 리뷰로, 만니톨에 대한 직접 근거는 없음 |

현재 관련 임상시험 등록이 없습니다.

<!-- review:begin kr-lt-20261225-d-mannitol-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 D-Mannitol을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02168075](https://clinicaltrials.gov/study/NCT02168075) | Mannitol Brain Relaxation Effect | N/A | Unknown | 124 | Seoul National University of Hospital | 2014-06 |
| [NCT02373735](https://clinicaltrials.gov/study/NCT02373735) | Effect of SVV Guided Fluid Therapy on Blood Loss and Postoperative Outcomes | N/A | Completed | 64 | Asan Medical Center | 2015-03 – 2015-12 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-d-mannitol-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 196800016 | 중외15%만니톨주사액 | 폴리프로필렌, 다층필름 플라스틱용기, 또는 유리용기에 든 무색투명한 액 | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196800016/EE) | 유효 |
| 197100027 | 대한디-만니톨주사액(25%) | 이 약은 무색투명한 유리 또는 플라스틱 용기에 단맛을 가진 무색투명한 액… | 대한약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197100027/EE) | 유효 |
| 197100028 | 대한디-만니톨주사액20% | 이 약은 무색투명한 유리 또는 플라스틱 용기에 단맛을 가진 무색투명한 액… | 대한약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197100028/EE) | 유효 |
| 197100029 | 대한디-만니톨주사액(15%) | 이 약은 무색투명한 유리 또는 플라스틱 용기에 단맛을 가진 무색투명한 액… | 대한약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197100029/EE) | 유효 |
| 197500054 | 중외20%만니톨주 | 폴리프로필렌, 다층필름플라스틱용기에 든 무색투명한 액 | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197500054/EE) | 유효 |

위 표는 허가 9건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-d-mannitol-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. D-Mannitol의 자료에는 허가 9건이 있고, 그중 9건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M204408]D-만니톨 | 4 |
| 주성분 (MFDS 원문) | [M099736]디-만니톨 | 2 |
| 주성분 (MFDS 원문) | [M228276]디만니톨 | 2 |
| 주성분 (MFDS 원문) | [M040300]디소르비톨\|[M228276]디만니톨 | 1 |
| 업체 | 대한약품공업(주) | 3 |
| 업체 | 에이치케이이노엔(주) | 3 |
| 업체 | 제이더블유중외제약(주) | 2 |
| 업체 | 클리니젠코리아(유) | 1 |
| 제형 구성 | 단일제 | 8 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 9건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-d-mannitol-1 -->

## 결론 및 다음 단계

**결정: Hold**

**사유:**
해당 질환을 직접 연구한 임상시험이나 문헌이 없어 근거 수준은 L5입니다. 기전상으로도 질환의 원인(V2 수용체 기능 획득 변이)과 맞지 않아 임상적 타당성이 확인되지 않았습니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기, 상호작용)의 확보 및 검토
- 상세한 약물 작용 기전 데이터 확보
- 신장성 항이뇨호르몬 부적절 분비 증후군에서 만니톨의 자유수 배설 효과를 검증하는 전임상 또는 소규모 임상 연구
- 삼투압 부하가 질환 병태생리에 미치는 영향에 대한 전문가 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Osmitrol (mannitol) prescribing information, Baxter Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d914965-7001-45cb-ba51-d7c5964b05bc) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Osmitrol (mannitol) prescribing information, Baxter Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d914965-7001-45cb-ba51-d7c5964b05bc) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 9건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

