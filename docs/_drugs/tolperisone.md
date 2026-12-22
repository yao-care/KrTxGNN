---
layout: default
title: Tolperisone
parent: 모델 예측만 (L5)
nav_order: 745
drugbank_id: DB06264
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Tolperisone: 예측 신규 적응증 라우브리-페치 증후군 (Laubry-Pezzi syndrome) (근거 수준 L5). 기존 적응증: 1. 근골격계 질환에 수반하는 동통성 근육연축 : 요통, 관절질환, 외상 등 2. 신경계 질환에 의한…"
monitor_inn: "Tolperisone"
predicted_indications: ["Laubry-Pezzi syndrome", "Pierre Robin syndrome associated with a chromosomal anomaly", "genetic syndromic Pierre Robin syndrome", "partial deletion of the long arm of chromosome 7", "pulmonary valve disease", "orofacial clefting syndrome", "mitral valve disease", "heart disease", "disorder of fucoglycosan synthesis", "interventricular septum aneurysm"]
---

# Tolperisone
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

## Tolperisone: 근육 이완 용도에서 라우브리-페치 증후군으로
{: .text-alpha }

## 한 문장 요약

Tolperisone은 중추 작용 근이완제로, 국내에서 수출용 단일제로 허가되어 있습니다.
TxGNN 모델은 **라우브리-페치 증후군(Laubry-Pezzi syndrome)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 **임상시험은 0건**, **관련 문헌도 0편**이어서 모델 예측 단계에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 근골격계 질환에 수반하는 동통성 근육연축 : 요통, 관절질환, 외상 등 2. 신경계 질환에 의한 근육연축 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199201038/EE)) |
| 예측 신규 적응증 | 라우브리-페치 증후군 (Laubry-Pezzi syndrome) |
| TxGNN 예측 점수 | 0.9992 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 허가되었으나 미시판 (수출용 허가만 유효: 3건 / 전체 5건) |
| 허가증 수 | 5건 (국내 0건 · 유효 0건 / 수출용 5건 · 유효 3건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 없습니다. 알려진 정보에 따르면, Tolperisone은 전압 의존성 나트륨/칼슘 채널을 차단하는 중추 작용 근이완제입니다. 다만 이 내용은 데이터 출처에서 확인된 기전 정보가 아니라 일반적으로 알려진 설명입니다.

라우브리-페치 증후군은 심실중격결손과 대동맥판 역류가 동반되는 선천성 심장 결손입니다. 근이완제가 이 구조적 결손의 원인이나 경과를 바꿀 수 있다고 볼 만한 약리학적 근거는 현재 확인되지 않습니다. TxGNN 모델(딥러닝)의 점수(0.9992)는 높지만, 이는 모델이 학습한 관련 질환 간 유사성을 반영한 것일 수 있으며 생물학적 근거는 아닙니다.

같은 방식으로 예측된 상위 10개 질환(Pierre Robin 증후군, 염색체 7q 부분 결실, 폐동맥판 질환, 구순구개열 증후군, 승모판 질환, 심장 질환, 푸코글리칸 합성 장애, 심실중격 동맥류)도 모두 선천성 기형이나 구조적 심장 질환이며, 기전적 연관성은 확인되지 않았습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

참고로 예측 순위 8위(심장 질환)와 9위(푸코글리칸 합성 장애)에서 검색된 문헌은 Tolperisone의 해당 적응증 효과를 평가한 연구가 아니었습니다. 다만 파킨슨병 모델에서 MMP-9 억제를 통해 운동 기능을 개선했다는 전임상 연구(PMID 38513594, 2024)가 있어, 신경퇴행성 질환 쪽 가능성은 별도로 탐색해 볼 수 있습니다.

<!-- review:begin kr-lic-20261105-tolperisone-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “3건 모두 수출용 단일제이며 유효 상태입니다.” 삭제: 허가 건수나 상태가 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 현재 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-tolperisone-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199201038 | 토렌주(염산톨페리손)(수출용) | 무색 또는 연한 녹색의 투명한 용액이 든 갈색 앰플주사제 | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199201038/EE) | 유효 |
| 199801632 | 톨리손정(톨페리손염산염)(수출명:제쏘틸정)(수출용) | 백색의 원형 당의정 | (주)셀릭스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199801632/EE) | 유효 |
| 199400517 | 무스타진정(염산톨페리손)(수출용) | 백색의 원형 당의정 | 코오롱제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199400517/EE) | 유효 |

위 표는 허가 5건 중 3건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 예측 점수는 높지만 임상시험과 문헌 근거가 전혀 없고, 선천성 심장 결손에 근이완제를 적용할 기전적 근거도 확인되지 않습니다. 현재는 모델 예측만 있는 L5 단계이므로 진행을 보류하는 것이 타당합니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기) 확인: 허가증 PDF를 내려받아 분석
- 작용 기전(MOA) 데이터 확보: DrugBank 등에서 조회
- 예측 질환과의 기전적 연관성에 대한 전임상 또는 문헌 근거
- 예측 질환군이 선천성 구조 이상에 치우쳐 있으므로, 신경계 질환(예: 파킨슨병 전임상 신호) 등 대체 적응증 후보 재검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 삭제: “3건 모두 수출용 단일제이며 유효 상태입니다” | 정정 (2026-11-24 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

