---
layout: default
title: Isosorbide Dinitrate
parent: 모델 예측만 (L5)
nav_order: 440
evidence_level: L5
indication_count: 10
monitor_inn: "isosorbide dinitrate"
predicted_indications: ["alopecia", "congenital hypotrichosis milia", "hypotrichosis simplex of the scalp", "pulmonary hypertension", "diffuse alopecia areata", "vascular disease", "hypertrichosis (disease)", "kyphoscoliotic heart disease", "visceral calciphylaxis", "arterial thoracic outlet syndrome"]
last_modified_at: 2026-11-24
description: "Isosorbide Dinitrate: 예측 신규 적응증 탈모증 (근거 수준 L5). 기존 적응증: (경구 : 정제, 서방형 정제·캅셀제) 1. 협심증, 심근경색, 관경화증(만성허혈성심질환…"
---

# Isosorbide Dinitrate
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

## Isosorbide dinitrate: 기존 허가 적응증(세부 내용 미확인)에서 탈모증으로
{: .text-alpha }

## 한 문장 요약

Isosorbide dinitrate는 산화질소(NO)를 방출하는 혈관확장제로, 한국에는 코오롱제약의 서방캡슐(수출용)과 주사제(앤지비드주, 수출용)가 허가되어 있습니다. TxGNN 모델은 **탈모증(Alopecia)**에 효과가 있을 수 있다고 예측하지만(점수 0.9999), 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다. 따라서 현재는 모델 예측만 있는 단계(L5)입니다.

<!-- review:begin kr-lic-20261124b-isosorbide_dinitrate-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “한국에는 코오롱제약의 서방캡슐(수출용) 1건이 허가되어 있습니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 허가 제형에 대한 설명이 자료와 맞지 않아 자료에 있는 제형으로 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124b-isosorbide_dinitrate-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | (경구 : 정제, 서방형 정제·캅셀제) 1. 협심증, 심근경색, 관경화증(만성허혈성심질환, 무증후성허혈성심질환, 동맥경화성심질환) 2. 울혈성심부전의 보조요법(강심배당체 또는 이뇨제와 병용) (주사제) 1. 급성심부전(급성심근경색에 의한 좌심부전 포함) 2. 중증 또는 불안정형협심증… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199800770/EE)) |
| 예측 신규 적응증 | 탈모증 |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L5 (모델 예측만 있음) |
| 한국 시판 현황 | 허가되었으나 미시판 (수출용 허가만 유효: 2건 / 전체 2건) |
| 허가증 수 | 2건 (국내 0건 · 유효 0건 / 수출용 2건 · 유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 hydralazine hydrochloride and isosorbide dinitrate(Isosorbide Dinitrate 함유 복합제) 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “이소소르비드 디니트레이트는 동맥과 정맥 모두에 작용하는 혈관확장제이다.” 영어 원문: "Isosorbide dinitrate is a vasodilator affecting both arteries and veins." ([DailyMed: Bidil (hydralazine hydrochloride and isosorbide dinitrate) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e1e63cd5-d1e4-4af5-bad5-1ad41ea46b00), 버전 2025-11-30; 확인일 2026-11-19). 알려진 정보에 따르면 Isosorbide dinitrate는 NO 공여체이자 혈관확장제입니다. NO는 혈관 평활근을 이완시켜 혈류를 늘립니다.

탈모증과의 연결고리는 가설 수준입니다. 혈관확장으로 두피 미세순환이 개선되면 모발 성장에 도움이 될 수 있다는 것으로, 미녹시딜의 혈관확장 가설과 비슷합니다. 이를 직접 뒷받침하는 임상 또는 문헌 근거는 제공되지 않았습니다. 높은 점수는 TxGNN 모델(딥러닝)이 산출한 것이며, 모델이 관련 질환 사이에서 학습한 유사성을 반영할 수 있습니다. 이는 생물학적 근거가 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-isosorbide_dinitrate-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Isosorbide Dinitrate을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02101710](https://clinicaltrials.gov/study/NCT02101710) | Pharmacokinetic Properties of Isosorbide-5-mononitrate Under Fasting and Fed Condition in Healthy Male Subjects | Phase 1 | Completed | 60 | 1 | 2011-06 – 2011-07 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-isosorbide_dinitrate-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199800770 | 앤지비드서방캡슐120밀리그램(질산이소소르비드)(수출용) | 백색 혹은 거의 백색의 제피과립이 든 상하의 살색의 서방형캅셀 | 코오롱제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199800770/EE) | 유효 |

위 표는 허가 2건 중 1건입니다.

<!-- licenses:end -->

제조사는 코오롱제약(주)이며, 수출용 제품입니다.

<!-- review:begin kr-lf-20261225-isosorbide_dinitrate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Isosorbide Dinitrate의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M250785]이소소르비드질산염 제피과립 | 1 |
| 주성분 (MFDS 원문) | [M070427]질산이소소르비드/염화나트륨 | 1 |
| 업체 | 코오롱제약(주) | 2 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-isosorbide_dinitrate-1 -->

## 안전성 고려사항

허가사항의 경고 및 금기 정보는 이번 데이터에 포함되지 않았으므로 허가사항을 참조하세요.

- **지식그래프상 금기 관계 (허가 문구가 아님)**: 저혈압, 비후성 심근병증, 관상동맥 질환, 뇌졸중 및 뇌혈관 질환, 뇌경색, 심근경색, 뇌내출혈, 두개내압 상승(가성 뇌종양), 빈혈, 헤모글로빈병증, 갑상선기능항진증(그레이브스병 포함), 느린 아세틸화 등 21개 질환이 연결되어 있습니다. 혈압 저하 효과를 고려하면 두피 적용을 검토하더라도 전신 노출과 저혈압 위험을 반드시 평가해야 합니다.
- **약물 상호작용**: 총 141건이 확인되었습니다. 주요 중등도(Moderate) 항목은 다음과 같습니다.
  - 부프로피온, 모르핀, 아편
  - 드로나비놀, 나빌론
  - SGLT2 억제제(카나글리플로진, 다파글리플로진, 엠파글리플로진, 에르투글리플로진)
  - 로시글리타존, 사프로프테린
  - 경미(Minor) 항목으로는 오메프라졸이 있습니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
탈모증에 대한 임상시험과 문헌이 전혀 없고, 근거는 모델 점수와 가설적 혈관확장 기전뿐입니다. 기존 허가 적응증의 내용도 이번 데이터로는 확인할 수 없어 보류가 적절합니다.

**진행하려면 필요한 것:**
- 허가 문서(MFDS 허가사항 PDF)에서 적응증, 경고, 금기 확인
- 상세한 작용 기전(MOA) 데이터 확보
- 탈모증에서 두피 국소 적용 또는 NO 공여체의 효과를 보는 전임상 및 초기 임상 근거 확보
- 두피 적용 시 전신 흡수와 저혈압 위험에 대한 안전성 평가
- 참고: 같은 약물의 다른 예측 질환 중 폐고혈압(문헌 다수)과 혈관 질환(당뇨병성 족부궤양 3상 시험 NCT02789033, 완료)은 탈모증보다 근거가 많아 우선 검토할 가치가 있습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Bidil (hydralazine hydrochloride and isosorbide dinitrate) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e1e63cd5-d1e4-4af5-bad5-1ad41ea46b00) |
| 2026-11-24 | 허가 제형: “한국에는 코오롱제약의 서방캡슐(수출용) 1건이 허가되어 있습니다.” → 자료 기준으로 수정 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

