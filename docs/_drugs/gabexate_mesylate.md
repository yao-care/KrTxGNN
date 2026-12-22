---
layout: default
title: Gabexate Mesylate
parent: 모델 예측만 (L5)
nav_order: 443
evidence_level: L5
indication_count: 3
drugbank_id: DB12831
monitor_inn: "Gabexate"
predicted_indications: ["Glanzmann thrombasthenia", "primary release disorder of platelets", "pseudo-von Willebrand disease"]
last_modified_at: 2026-12-19
description: "Gabexate Mesylate: 예측 신규 적응증 글란츠만 혈소판무력증 (Glanzmann thrombasthenia) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Gabexate Mesylate
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **3** 건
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

## Gabexate Mesylate: 글란츠만 혈소판무력증 (Glanzmann thrombasthenia)
{: .text-alpha }

## 한 문장 요약

Gabexate Mesylate는 주사제로 한국에서 시판 중인 약물입니다.
TxGNN 모델은 **글란츠만 혈소판무력증(Glanzmann thrombasthenia)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 **임상시험은 0건**, **문헌도 0편**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198800186/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199900045/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199900046/EE) |
| 예측 신규 적응증 | 글란츠만 혈소판무력증 (Glanzmann thrombasthenia) |
| TxGNN 예측 점수 | 0.9973 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 3건 / 전체 3건) |
| 허가증 수 | 3건 (유효 3건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 없습니다. 일반적으로 Gabexate Mesylate는 트립신, 트롬빈, 플라스민, 칼리크레인 등을 억제하는 합성 세린 단백질분해효소 억제제로 알려져 있으며, 응고 및 섬유소 용해 과정에 영향을 줄 수 있습니다. 다만 이는 이번 보고서용 자료에 포함된 근거가 아니라 배경 지식입니다.

글란츠만 혈소판무력증은 혈소판 인테그린 알파IIb/베타3(GPIIb/IIIa)의 결함 또는 결핍으로 혈소판 응집이 저하되는 질환입니다. 단백질분해효소 억제가 이 수용체 결함을 교정한다고 보기는 어려워, 생물학적 연결고리는 추측 수준입니다.

높은 예측 점수(0.9973)는 계산 모델의 결과일 뿐이며, 응고 관련 노드와의 네트워크 근접성을 반영했을 가능성이 있습니다. 또한 항응고 또는 항섬유소용해 계열의 작용은 출혈 질환에서 출혈을 악화시킬 수 있어 안전성 우려가 있습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198800186 | 호의주(가벡세이트메실산염) | 흰색의 덩어리 또는 가루가 무색투명한 바이알에 든 주사제 | 동아에스티(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198800186/EE) | 유효 |
| 199900045 | 가벡실주사100밀리그램(가벡세이트메실산염) | 이약은 무색투명한 바이알에 든 백색의 덩어리로 냄새는 없고 맛은 쓰며 물… | 동국제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199900045/EE) | 유효 |
| 199900046 | 프로비토주사500mg(가벡세이트메실산염)(수출용) | 이 약은 무색투명한 바이알에 들어있는 백색의 덩어리로 냄새는 없고 맛은… | 동국제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199900046/EE) | 유효 |

<!-- licenses:end -->

## 결론 및 다음 단계

**결정: Hold**

**사유:**
글란츠만 혈소판무력증에 대한 임상시험과 문헌 근거가 전혀 없고 모델 예측만 존재합니다(L5). 기전적 연결이 불분명하며, 출혈성 질환에서 출혈 위험이 커질 수 있는 안전성 우려가 있습니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기, 적응증)의 확보 및 분석
- 상세한 약물 작용 기전(MOA) 데이터
- 혈소판 기능 및 GPIIb/IIIa 경로에 대한 전임상 연구
- 출혈 위험에 대한 안전성 평가
- 이 질환을 직접 다룬 임상시험 또는 문헌 근거
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

