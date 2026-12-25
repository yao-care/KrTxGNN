---
layout: default
title: Avatrombopag
parent: 모델 예측만 (L5)
nav_order: 106
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Avatrombopag: 예측 신규 적응증 거대혈소판감소증, 승모판 폐쇄부전 동반 (근거 수준 L5). 기존 적응증: 1. 시술 예정인 성인 만성 간질환 환자에서 혈소판감소증 치료(5. 일반적 주의 및 13. 전문가를 위한…"
monitor_inn: "Avatrombopag"
predicted_indications: ["marcothrombocytopenia with mitral valve insufficiency", "hereditary thrombocytopenia with normal platelets", "transient neonatal thrombocytopenia", "dense granule disease", "amyotrophic lateral sclerosis", "bilateral parasagittal parieto-occipital polymicrogyria", "lower motor neuron syndrome with late-adult onset", "Mills syndrome", "monomelic amyotrophy"]
---

# Avatrombopag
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

## Avatrombopag: 만성 간질환 관련 혈소판감소증에서 거대혈소판감소증, 승모판 폐쇄부전 동반으로
{: .text-alpha }

## 한 문장 요약

Avatrombopag은 트롬보포이에틴 수용체(c-Mpl) 작용제로, 한국 허가 자료의 제품명은 도프텔렛정입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). TxGNN 모델은 **거대혈소판감소증(승모판 폐쇄부전 동반, marcothrombocytopenia with mitral valve insufficiency)**에 효과가 있을 수 있다고 예측합니다. 다만 현재 이 방향을 지지하는 **임상시험과 문헌은 0건**이며, 모델 예측만 있는 상태입니다.

<!-- review:begin kr-lic-20261201s-avatrombopag-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Avatrombopag은 트롬보포이에틴 수용체(c-Mpl) 작용제로, 한국에서 도프텔렛정으로 허가되어 시판 중입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-avatrombopag-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 시술 예정인 성인 만성 간질환 환자에서 혈소판감소증 치료(5. 일반적 주의 및 13. 전문가를 위한 정보 3) 임상시험정보 참조) 2. 이전 치료(예. 코르티코스테로이드 또는 면역글로불린 또는 비장 절제술)에 불충분한 치료 반응을 보인 성인 만성 면역 혈소판감소증 환자에서… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202402776/EE)) |
| 예측 신규 적응증 | 거대혈소판감소증, 승모판 폐쇄부전 동반 (marcothrombocytopenia with mitral valve insufficiency) |
| TxGNN 예측 점수 | 1.0000 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되지 않았습니다. 알려진 정보에 따르면 Avatrombopag은 트롬보포이에틴 수용체(c-Mpl) 작용제로, 거핵구의 증식과 분화를 촉진하여 혈소판 생성을 늘립니다. 따라서 혈소판 수가 감소한 질환에는 기전상 적용 가능성이 있습니다.

다만 유전성 거대혈소판감소증은 거핵구 성숙, 세포골격 유전자, 혈소판 방출 이상 등 원인이 다양해 TPO 수용체 작용제가 효과적일지는 원인에 따라 달라질 수 있습니다. 승모판 폐쇄부전은 구조적 심장 이상이므로 이 약이 개선할 것으로 기대하기 어렵습니다.

높은 TxGNN 점수는 TxGNN 모델(딥러닝)이 혈소판감소증 관련 질환 사이에서 학습한 유사성을 반영할 수 있으나, 이는 생물학적 근거가 아니며 임상적 근거도 아닙니다.

### 기타 예측 적응증 (참고)

상위 10개 예측 중 나머지도 모두 L5·Hold이며, 임상시험과 문헌이 없습니다.

| 순위 | 예측 질환 | 점수 | 기전 연관성 평가 |
|------|---------|------|--------------|
| 2 | 정상 혈소판을 동반한 유전성 혈소판감소증 | 1.0000 | 질환명이 모호하여 연관성이 약하고 불확실함 |
| 3 | 일과성 신생아 혈소판감소증 | 1.0000 | 기전상 관련은 있으나 자연 회복되는 질환이며, 신생아 안전성·용량 자료가 없음 |
| 4 | 치밀과립 질환 | 1.0000 | 혈소판 수가 아닌 기능 결함이 핵심이라 연관성이 약하고 혈전 위험 고려 필요 |
| 5, 8 | 근위축성 측삭경화증(ALS) 및 ALS 감수성 | 1.0000, 1.0000 | 뚜렷한 기전 연결이 없으며 네트워크 기반 인공물로 판단됨 |
| 6 | 양측 시상부 두정-후두엽 다소뇌회증 | 1.0000 | 선천성 뇌 피질 기형으로 연관성이 없음 |
| 7 | 성인 후기 발병 하위운동뉴런 증후군 | 0.9999 | TxGNN 모델(딥러닝)이 운동뉴런질환 사이에서 학습한 유사성에 기인한 것으로, 생물학적 근거는 아닙니다 |
| 9 | Mills 증후군 | 1.0000 | 기전상 연결이 알려져 있지 않음 |
| 10 | 단지성 근위축증 | 0.9999 | 기전상 근거가 없으며, TxGNN 모델(딥러닝)이 학습한 유사 질환 간 유사성을 반영한 결과로 보입니다 |

<!-- review:begin kr-lt-20261225-avatrombopag-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Avatrombopag을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01972529](https://clinicaltrials.gov/study/NCT01972529) | Treatment of Thrombocytopenia in Patients With Chronic Liver DiseaseUndergoing an Elective Procedure | Phase 3 | Completed | 231 | Chuncheon · Guri-si · Seongnam-si 외 7곳 | 2014-02 – 2017-02-27 |
| [NCT07786922](https://clinicaltrials.gov/study/NCT07786922) | A Study of Avatrombopag in Adults With Aplastic Anemia | Phase 2/3 | Recruiting | 26 | Sobi Investigational Site, Seoul, Site 82001 | 2026-09-30 – 2029-12-31 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-avatrombopag-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202402776 | 도프텔렛정20밀리그램(아바트롬보팍말레산염) | 한 쪽 면에 “AVA” 다른 쪽 면에 “20” 가 각인된 연한 노란색의… | (주)한독 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202402776/EE) | 유효 |

<!-- licenses:end -->

제조·판매사는 (주)한독입니다.

<!-- review:begin kr-lf-20261225-avatrombopag-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Avatrombopag의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M284876]아바트롬보팍말레산염 | 1 |
| 업체 | (주)한독 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-avatrombopag-1 -->

## 안전성 고려사항

허가사항의 경고 및 금기 정보는 이번 보고서 자료에 포함되지 않았습니다. 상세 내용은 허가사항을 참조하세요.

**약물 상호작용**: 총 52건이 확인되었으며, 이 중 주요 항목은 다음과 같습니다.

- **Major (중대)**: Fosphenytoin, Carbamazepine, Carfilzomib, Dabrafenib, Enzalutamide, Fluconazole, Imatinib
- **Moderate (중등도)**: Clarithromycin, Nitisinone, Cobicistat, Fosamprenavir, Gemfibrozil, Fenofibrate, Apalutamide, Atazanavir, Amprenavir, Boceprevir, Ceritinib, Delavirdine, Idelalisib

(위는 확인된 52건 중 일부이며, 전체 목록은 별도 확인이 필요합니다.)

또한 TPO 수용체 작용제 계열이므로 혈전 위험을 고려해야 하며, 신생아 등 소아 대상 안전성·용량 자료는 확립되어 있지 않습니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 매우 높지만 이를 뒷받침하는 임상시험과 문헌이 전혀 없는 L5 단계입니다. 1순위 질환은 승모판 폐쇄부전이라는 구조적 이상이 포함되어 있어 약물이 해결할 수 없는 부분이 있으며, 상위 예측 중 상당수(다소뇌회증 등)는 기전상 근거가 없고 TxGNN 모델(딥러닝)이 학습한 유사 질환 간 유사성을 반영한 것으로 보입니다.

**진행하려면 필요한 것:**
- 허가 적응증 및 경고·금기 정보 확보 (허가사항 PDF 내용 확인)
- 상세한 작용 기전 데이터 (DrugBank 등)
- 유전성 혈소판감소증의 원인 유전자별 TPO 수용체 작용제 반응성 검토
- 임상시험 및 문헌 근거 탐색 (현재 0건)
- 혈소판 수 감소가 핵심인 질환(유전성 혈소판감소증 등)을 우선 검증 대상으로 선별하고, ALS 등 기전 근거가 없는 예측은 제외

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | „허가되어 시판 중“ → 허가 자료의 제품명 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

