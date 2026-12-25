---
layout: default
title: Fluorescein
parent: 모델 예측만 (L5)
nav_order: 357
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Fluorescein: 예측 신규 적응증 Prinzmetal 협심증 (Prinzmetal angina) (근거 수준 L5). 기존 적응증: 혈관조영, 혈관검사 등의 진단용"
monitor_inn: "Fluorescein"
predicted_indications: ["Prinzmetal angina", "antithrombin deficiency type 2", "rheumatoid arthritis", "factor 5 excess with spontaneous thrombosis", "hemoglobinopathy", "heparin cofactor 2 deficiency", "thrombophilia", "hyperthyroidism", "partial deletion of the short arm of chromosome 16", "beta-thalassemia with other manifestations"]
---

# Fluorescein
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **10** 건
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

## Fluorescein: 진단 목적 사용에서 Prinzmetal 협심증으로 (예측)
{: .text-alpha }

## 한 문장 요약

Fluorescein(플루오레세인나트륨)은 주사용 진단 형광 색소로, 한국 허가 자료의 제품은 한국알콘의 주사제입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). TxGNN 모델은 **Prinzmetal 협심증(Prinzmetal angina)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다. 이 예측은 모델 점수에만 근거하며 기전상의 근거가 없습니다.

<!-- review:begin kr-lic-20261201s-fluorescein-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Fluorescein(플루오레세인나트륨)은 주사용 진단 형광 색소로, 한국에서는 한국알콘의 주사제로 허가되어 시판 중입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-fluorescein-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 혈관조영, 혈관검사 등의 진단용 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200511259/EE)) |
| 예측 신규 적응증 | Prinzmetal 협심증 (Prinzmetal angina) |
| TxGNN 예측 점수 | 0.9981 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Fluorescein 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “플루오레세인나트륨은 465~490 nm 파장 사이의 전자기 복사 및 빛에 반응하여 형광을 발한다. 즉, 520~530 nm 파장의 빛을 방출한다. 따라서 이 탄화수소는 청색광에 의해 여기되어 황록색으로 보이는 빛을 방출한다.” 영어 원문: "Fluorescein sodium responds to electromagnetic radiation and light between the wavelengths of 465 to 490 nm and fluoresces, i.e., emits light at wavelengths of 520 to 530 nm. Thus, the hydrocarbon is excited by blue light and emits light that appears yellowish green." ([DailyMed: Ak-Fluor (fluorescein) prescribing information, Long Grove Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=73511e79-c050-4dc0-aa2f-a79ed320b5b0), 버전 2026-02-26; 확인일 2026-11-19). Fluorescein은 진단용 형광 색소이며, 혈관확장 작용이나 항경련(anti-vasospastic) 작용은 알려져 있지 않습니다.

Prinzmetal 협심증은 관상동맥 경련으로 생기는 질환입니다. 기존 용도(진단용 색소)와의 약리학적 연관성은 확인되지 않았습니다. 따라서 높은 TxGNN 점수(0.9981)는 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성을 반영할 뿐, 생물학적 근거나 기전상 타당성을 뒷받침하지 않습니다.

참고로 상위 10개 예측(항트롬빈 결핍 2형, 류마티스 관절염, 제5인자 과다, 혈색소병증, 헤파린 보조인자 2 결핍, 혈전성향증, 갑상선기능항진증, 16번 염색체 단완 부분 결손, 베타 지중해빈혈 등) 모두 같은 한계를 보입니다. 일부 항목에서 검색된 문헌은 fluorescein을 **치료제가 아니라 진단 도구**(각막 염색, 형광 안저 혈관조영)로 사용한 연구였습니다. 이는 치료 효과의 근거가 되지 않습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-fluorescein-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Fluorescein을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT05664555](https://clinicaltrials.gov/study/NCT05664555) | Dose Optimization for Safe and Efficient Fluorescein Angiography (DOSE Study) | Phase 4 | Completed | 144 | Seoul National University Bundang Hospital | 2023-02-01 – 2024-03-31 |
| [NCT05850520](https://clinicaltrials.gov/study/NCT05850520) | A Study to Learn How Well a Higher Amount of Aflibercept Given as an Injection Into the Eye Works and How Safe it is in People With Reduced Vision Due… | Phase 3 | Completed | 892 | Pusan National University Hospital · Yeungnam University Medical Center · Seoul National University Bundang Hospital 외 8곳 | 2023-05-15 – 2025-05-27 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-fluorescein-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200511259 | 후루오레사이트주사10%(플루오레세인나트륨)(바이알) | 무색의 유리 바이알에 충전된 적색 용액 | 한국알콘(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200511259/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-fluorescein-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Fluorescein의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040739]플루오레세인나트륨 | 1 |
| 업체 | 한국알콘(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-fluorescein-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
Prinzmetal 협심증에 대한 임상시험과 문헌이 없고, 기전상 근거도 없습니다. 예측은 모델 점수에만 의존합니다. 상위 10개 예측도 모두 L4~L5 수준이며, 문헌이 있는 경우에도 진단 목적 사용에 해당해 치료적 재창출 근거가 되지 않습니다.

**진행하려면 필요한 것:**
- 허가사항(첨부문서)의 적응증, 경고, 금기 정보 확보
- 상세한 약물 작용 기전(MOA) 데이터
- Fluorescein과 관상동맥 경련 사이의 기전적 연관성을 보여주는 전임상 근거
- 투여 경로 적합성 평가 (한국 허가 자료의 제품은 주사제)
- 이 예측을 지지하는 임상시험 또는 치료 효과를 다룬 문헌

<!-- review:begin kr-lic-20261201s-fluorescein-2 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “투여 경로 적합성 평가 (현재 주사제만 허가되어 있음)” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-fluorescein-2 -->

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Ak-Fluor (fluorescein) prescribing information, Long Grove Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=73511e79-c050-4dc0-aa2f-a79ed320b5b0) |
| 2026-12-01 | „허가되어 시판 중“ → 허가 자료의 제품 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | „현재 주사제만 허가되어 있음“ → 허가 자료의 제품은 주사제 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

