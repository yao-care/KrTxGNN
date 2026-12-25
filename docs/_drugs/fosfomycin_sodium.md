---
layout: default
title: Fosfomycin Sodium
parent: 모델 예측만 (L5)
nav_order: 437
evidence_level: L5
indication_count: 8
drugbank_id: DB00828
monitor_inn: "Fosfomycin"
predicted_indications: ["uterine inflammatory disease", "xanthogranulomatous pyelonephritis", "epiglottitis", "urogenital tuberculosis", "laryngitis", "hyperamylasemia", "polyclonal hyperviscosity syndrome", "pyelitis"]
last_modified_at: 2026-12-19
description: "Fosfomycin Sodium: 예측 신규 적응증 자궁 염증성 질환 (uterine inflammatory disease) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Fosfomycin Sodium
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

## Fosfomycin Sodium: 자궁 염증성 질환 (uterine inflammatory disease)
{: .text-alpha }

## 한 문장 요약

Fosfomycin Sodium은 세균 세포벽 합성 초기 단계를 억제하는 항생제입니다.
TxGNN 모델은 **자궁 염증성 질환(uterine inflammatory disease)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 연구는 확인되지 않았습니다. 수집된 **2건의 임상시험**(소아 약동학 연구)과 **1편의 문헌**(자궁질환이 아닌 방광염 관련)은 모두 간접적인 자료입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201000248/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202402186/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200401272/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202402463/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200401273/EE);  |
| 예측 신규 적응증 | 자궁 염증성 질환 (uterine inflammatory disease) |
| TxGNN 예측 점수 | 0.9998 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 11건 / 전체 11건) |
| 허가증 수 | 11건 (유효 11건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 확보되지 않았습니다. 다만 fosfomycin은 광범위한 항균 활성을 가진 항생제로 알려져 있어, 세균성 생식기 감염에 이론적으로 적용될 가능성은 있습니다.

그러나 수집된 근거는 이 가능성을 뒷받침하지 못합니다. 임상시험 2건은 약물 전반을 다루는 소아 약동학 프로그램이며, 문헌 1편은 자궁내막증 여성의 dienogest 관련 방광염을 다룬 연구로 자궁 질환 자체와 무관합니다. 따라서 이 예측은 현재로서는 모델 예측 수준에 머뭅니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT01431326](https://clinicaltrials.gov/study/NCT01431326) | 해당 없음 | 완료 | 3520 | 소아에게 표준 진료로 투여되는 연구 미흡 약물의 약동학 조사. fosfomycin 또는 자궁 질환에 특화되지 않음 |
| [NCT04278404](https://clinicaltrials.gov/study/NCT04278404) | 해당 없음 | 활성, 모집 종료 | 5000 | 소아·청년 대상 연구 미흡 약물의 약동학 및 안전성 평가. 적응증 특이적이지 않으며 효능 근거 없음 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [35653789](https://pubmed.ncbi.nlm.nih.gov/35653789/) | 2022 | 전향적 대조 코호트 | J Obstet Gynaecol | 자궁내막증 수술 후 dienogest 또는 복합 경구피임약을 투여받은 여성의 급성 방광염 증상과 세균뇨 평가. 자궁 염증성 질환을 직접 다루지 않음 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200401272 | 보령이소라마이신주500밀리그램(포스포마이신나트륨)(수출용)(수출명:하로스민주500밀리그램(HarosminInjection500mg) | 백색의 결정성 분말의 주사제 | (주)보령 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200401272/EE) | 유효 |
| 200401273 | 보령이소라마이신주1그램(포스포마이신나트륨)(수출용)(수출명:하로스민주1그램(HarosminInjection1g)) | 백색의 결정성 분말의 주사제 | (주)보령 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200401273/EE) | 유효 |
| 200401274 | 보령이소라마이신주2그램(포스포마이신나트륨)(수출용)(수출명:하로스민주2그램(HarosminInjection2g)) | 백색의 결정성 분말의 주사제 | (주)보령 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200401274/EE) | 유효 |
| 200404839 | 프라제미신-에스키트주사(수출명:FRAZEMICIN-SKIT)(수출용) | 백색의 결정성분말이 충전된 바이알과 용해액을 조립하여,쓸때 연결 용해하는… | (주)유케이케미팜 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200404839/EE) | 유효 |
| 200700553 | 프라제미신500mg주(포스포마이신나트륨) (수출명 : FOSFOMYCIN SODIUM INJECTION 500MG) | 백색의 결정성분말이 충전된 바이알 | (주)유케이케미팜 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200700553/EE) | 유효 |

위 표는 허가 11건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-fosfomycin_sodium-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Fosfomycin Sodium의 자료에는 허가 11건이 있고, 그중 11건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M020194]포스포마이신나트륨 | 9 |
| 주성분 (MFDS 원문) | [M020194]포스포마이신나트륨\|[M255155]포스포마이신나트륨ㆍ시트르산 | 1 |
| 주성분 (MFDS 원문) | 포스포마이신나트륨 | 1 |
| 업체 | 신풍제약(주) | 5 |
| 업체 | (주)보령 | 3 |
| 업체 | (주)유케이케미팜 | 2 |
| 업체 | 한국코러스(주) | 1 |
| 제형 구성 | 단일제 | 10 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 11건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-fosfomycin_sodium-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
자궁 염증성 질환을 직접 연구한 임상시험이나 문헌이 없어 근거 수준이 L5(모델 예측만 존재)입니다. 수집된 자료는 모두 간접적이며, 기전상 연결도 이론적 수준입니다.

**진행하려면 필요한 것:**
- 자궁 염증성 질환(자궁내막염, 골반 염증성 질환 등)에서 fosfomycin의 효능을 직접 평가한 임상시험 또는 문헌
- 작용 기전 데이터 확보
- 허가사항(경고, 금기, 상호작용) 확인 및 안전성 검토
- 자궁 조직 내 약물 분포 및 투여 경로 적합성 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 11건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

