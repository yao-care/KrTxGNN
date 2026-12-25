---
layout: default
title: Doxofylline
parent: 모델 예측만 (L5)
nav_order: 291
evidence_level: L5
indication_count: 10
drugbank_id: DB09273
last_modified_at: 2026-11-24
description: "Doxofylline: 예측 신규 적응증 염색체 이상을 동반한 피에르 로뱅 증후군 (Pierre Robin syndrome associated with a chrom… (근거 수준 L5). 기존 적응증: 기관지 천식, 만성폐쇄성기관지염"
monitor_inn: "DOXOFYLLINE"
predicted_indications: ["Pierre Robin syndrome associated with a chromosomal anomaly", "Laubry-Pezzi syndrome", "Jeune syndrome situs inversus", "genetic syndromic Pierre Robin syndrome", "orofacial clefting syndrome", "partial deletion of the long arm of chromosome 7", "disorder of fucoglycosan synthesis", "partial deletion of the long arm of chromosome 22", "heart disease", "pulmonary valve disease"]
---

# Doxofylline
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

## Doxofylline: 기관지 질환(천식·COPD)에서 염색체 이상을 동반한 피에르 로뱅 증후군으로
{: .text-alpha }

## 한 문장 요약

Doxofylline은 잔틴계 기관지확장제로, 한국에서 단일제 정제로 시판되고 있습니다. TxGNN 모델은 **염색체 이상을 동반한 피에르 로뱅 증후군(Pierre Robin syndrome associated with a chromosomal anomaly)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 **임상시험은 0건, 문헌도 0편**입니다. 사실상 모델 예측만 존재하는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 기관지 천식, 만성폐쇄성기관지염 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200710105/EE)) |
| 예측 신규 적응증 | 염색체 이상을 동반한 피에르 로뱅 증후군 (Pierre Robin syndrome associated with a chromosomal anomaly) |
| TxGNN 예측 점수 | 0.9954 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 없습니다. 이번 보고서를 위해 수집된 문헌에 따르면 Doxofylline은 테오필린과 같은 잔틴 유도체로, 포스포디에스테라제 억제 작용이 있고 아데노신 수용체 길항 작용은 테오필린보다 약한 것으로 알려져 있습니다. 이 때문에 심장 자극 등 부작용이 적다고 보고됩니다.

반면 피에르 로뱅 증후군은 유전적·구조적 원인의 안면 두개 발달 이상입니다. Doxofylline의 기관지확장·항염 작용이 이 질환의 발병 기전을 교정한다고 볼 만한 연결고리는 확인되지 않습니다. 따라서 이 점수는 TxGNN 모델(딥러닝)이 산출한 것으로, 모델이 관련 질환 간에 학습한 유사성을 반영할 수 있으며 생물학적 근거는 아닙니다.

참고로 같은 약물에 대해 점수가 비슷한 상위 10개 예측(라우브리-페치 증후군, 예운 증후군, 구순구개열 증후군, 염색체 부분 결실 등)도 모두 선천성 구조 이상이거나 유전 질환이며, 마찬가지로 근거가 없습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200710105 | 렉시핀정(독소필린) | 흰색의 장방형 정제 | 대화제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200710105/EE) | 유효 |
| 200101732 | 액시마정(독소필린) | 흰색의 장방형 정제 | 부광약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200101732/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-doxofylline-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Doxofylline의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M095660]독소필린 | 2 |
| 업체 | 대화제약(주) | 1 |
| 업체 | 부광약품(주) | 1 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-doxofylline-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
임상시험과 문헌이 전혀 없고 기전상 연결고리도 확인되지 않아, 모델 예측(L5)만으로는 개발을 진행할 수 없습니다. 상위 10개 예측 모두 같은 상황입니다. 그중 '심장 질환' 예측은 간접적인 심혈관 안전성 관찰(테오필린보다 심장 자극이 적음)만 있고, 효능 근거는 아닙니다.

**진행하려면 필요한 것:**
- 허가사항(허가증 PDF)에서 허가 적응증, 경고, 금기 확보
- Doxofylline의 상세 작용 기전 데이터 확보
- 피에르 로뱅 증후군과 Doxofylline 사이의 기전적·임상적 근거 탐색
- 질환 특이적 문헌 및 임상시험 재검색

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

