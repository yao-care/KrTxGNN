---
layout: default
title: Tulobuterol
parent: 모델 예측만 (L5)
nav_order: 771
evidence_level: L5
indication_count: 4
monitor_inn: "TULOBUTEROL"
predicted_indications: ["respiratory malformation", "Rienhoff syndrome", "hyperlucent lung", "tracheal stenosis"]
last_modified_at: 2026-11-24
description: "Tulobuterol: 예측 신규 적응증 호흡기 기형 (respiratory malformation) (근거 수준 L5). 기존 적응증: 다음 질환의 기도폐쇄성 장애에 의한 호흡곤란 등 여러 증상의 완화 : 기관지 천식, 급성 기관지염, 만성…"
---

# Tulobuterol
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **4** 건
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

## Tulobuterol: 호흡기 기형 (respiratory malformation)
{: .text-alpha }

## 한 문장 요약

Tulobuterol은 베타-2 아드레날린 수용체 작용제 계열의 경피흡수제 성분입니다.
TxGNN 모델은 **호흡기 기형(respiratory malformation)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 임상시험이나 문헌은 확인되지 않았습니다. 현재 근거는 모델 예측 수준(L5)에 머뭅니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 다음 질환의 기도폐쇄성 장애에 의한 호흡곤란 등 여러 증상의 완화 : 기관지 천식, 급성 기관지염, 만성 기관지염, 폐기종 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201310337/EE)) |
| 예측 신규 적응증 | 호흡기 기형 (respiratory malformation) |
| TxGNN 예측 점수 | 0.9995 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 없습니다. 알려진 정보에 따르면 Tulobuterol은 베타-2 작용제 계열로, 기관지 평활근 이완을 통한 기관지 확장 작용이 기대됩니다.

다만 호흡기 기형은 구조적인 선천성 결함입니다. 기관지 확장은 증상을 일시적으로 완화할 수는 있어도 해부학적 결함 자체를 교정하지는 못합니다. 따라서 기전상 뚜렷한 연결고리는 확인되지 않으며, 높은 예측 점수는 호흡기 질환과 관련된 노드와의 근접성을 반영했을 가능성이 큽니다.

## 문헌 근거

이 질환을 직접 다룬 문헌은 없습니다. 아래 1편은 소아 천식 연구로, 약물의 기관지 확장 작용에 대한 참고 자료일 뿐입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [2876923](https://pubmed.ncbi.nlm.nih.gov/2876923/) | 1986 | 임상 연구 | The Journal of International Medical Research | 소아 천식 환자 대상 용량 탐색 및 terbutaline 비교 연구. Tulobuterol은 빠르고 지속적인 기관지 확장 작용을 보임 |

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

<!-- review:begin kr-lt-20261225-tulobuterol-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Tulobuterol을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT06411925](https://clinicaltrials.gov/study/NCT06411925) | The Efficacy and Safety of Atock Dry Syrup With Acute Bronchitis Patients | Phase 4 | Completed | 297 | Soonchunhyang University Hospital · Soonchunhyang University Seoul Hospital | 2023-11-10 – 2026-08-25 |
| [NCT04057469](https://clinicaltrials.gov/study/NCT04057469) | Tulobuterol Patch in Pediatric Patients Undergoing Tonsillectomy | N/A | Completed | 182 | Seoul National University Hospital · Hyun-Joo Kim · Jin-Kyung Kim 외 1곳 | 2019-12-20 – 2021-09-30 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-tulobuterol-1 -->

## 한국 시판 정보

현재 확인된 허가는 최소 20건이며, 목록이 일부일 수 있습니다. 모두 단일 성분 경피흡수제입니다. 주요 5건은 다음과 같습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201310337 | 네오날린패취0.5밀리그램(툴로부테롤) | 모서리가 둥근 정사각형(가로:1.6cm, 세로:1.6cm)의 연한갈색의… | 한화제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201310337/EE) | 유효 |
| 201003161 | 레스날린패취1밀리그램(툴로부테롤) | 모서리가 둥근 정사각형(가로:2.25cm, 세로:2.25cm)의 연한갈색… | 대화제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201003161/EE) | 유효 |
| 201003180 | 노테몬패취1밀리그램(툴로부테롤) | 모서리가 둥근 반투명의 사각형의 서방성 경피흡수제 | 삼아제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201003180/EE) | 유효 |
| 201003158 | 호쿠테롤패취1밀리그램(툴로부테롤) | 모서리가 둥근 정사각형(가로:2.25cm, 세로:2.25cm)의 연한 갈… | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201003158/EE) | 유효 |
| 201003174 | 투브롤패취1밀리그램(툴로부테롤) | 모서리가 둥근 반투명의 사각형의 서방성 경피흡수제 | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201003174/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-tulobuterol-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Tulobuterol의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M099457]툴로부테롤 | 20 |
| 업체 | 한미약품(주) | 3 |
| 업체 | 알리코제약(주) | 3 |
| 업체 | (주)종근당 | 2 |
| 업체 | 일성아이에스(주) | 2 |
| 업체 | (주)보령바이오파마 | 2 |
| 업체 | 그 밖에 6종 | 8 |
| 제형 구성 | 단일제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-tulobuterol-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
호흡기 기형을 직접 다룬 임상시험이나 문헌이 없고, 구조적 결함에 대해 기관지 확장제가 작용할 기전적 근거도 불분명합니다. 현재는 모델 예측만 있는 L5 단계입니다.

**진행하려면 필요한 것:**
- 호흡기 기형 환자를 대상으로 한 임상 또는 전임상 근거
- 상세한 작용 기전(MOA) 데이터
- 허가사항(경고, 금기)에 대한 확인 및 안전성 검토
- 호흡기 기형 병태에서 증상 완화 목적의 사용이 타당한지에 대한 임상 전문가 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

