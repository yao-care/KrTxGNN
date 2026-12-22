---
layout: default
title: Ampicillin Sodium
parent: 모델 예측만 (L5)
nav_order: 72
evidence_level: L5
indication_count: 7
drugbank_id: DB00415
monitor_inn: "Ampicillin"
predicted_indications: ["chronic rhinosinusitis", "chronic ethmoidal sinusitis", "gingivitis", "paranasal sinus neoplasm (disease)", "bacterial arthritis", "conjunctivitis", "pericoronitis"]
last_modified_at: 2026-12-20
description: "Ampicillin Sodium: 예측 신규 적응증 Chronic rhinosinusitis (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Ampicillin Sodium
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **7** 건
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

Evidence Pack을 분석했습니다. `predicted_indications`가 빈 배열이고 주요 데이터가 누락되어 있어, 평가 불가 사유를 명시하는 보고서를 작성합니다.

---

## Ampicillin Sodium: Chronic rhinosinusitis
{: .text-alpha }

## 한 문장 요약

Ampicillin Sodium은 페니실린계 광역항생제로, 세균 감염 치료에 사용되는 약물입니다.
이번 Evidence Pack에는 TxGNN 모델의 예측 적응증 데이터가 포함되지 않았으며,
한국 허가 이력 및 안전성 정보도 확인되지 않아 **약물 재창출 평가를 진행할 수 없습니다.**

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200607738/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197900578/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199701207/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199701138/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199700060/EE);  |
| 예측 신규 적응증 | Chronic rhinosinusitis |
| TxGNN 예측 점수 | 0.9934 |
| 근거 수준 | 평가 불가 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 19건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | **Hold** |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 197900577 | 루카신주사750밀리그램(설박탐나트륨,암피실린나트륨) | 백색내지 회백색의 결정성 분말이 충진된 바이알 주사제 | 삼진제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197900577/EE) | 유효 |
| 197900578 | 루카신주사1.5그램(설박탐나트륨·암피실린나트륨) | 백색내지 회백색의 결정성 분말이 충진된 바이알 주사제 | 삼진제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197900578/EE) | 유효 |
| 199700060 | 박타신주1.5그램(설박탐나트륨,암피실린나트륨) | 백색-회백색의 분말이 충진된 바이알 주사제 | 신풍제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199700060/EE) | 유효 |
| 199700629 | 암피박탐주1.5그람(설박탐나트륨,암피실린나트륨) | 무색투명한 바이알에 흰색-회백색의 결정성 가루가 충진된 주사제 | 건일제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199700629/EE) | 유효 |
| 199701109 | 락타실린주(주사용설박탐나트륨,암피실린나트륨)(수출명: SEOAmtam) | 백색-회백색의 분말이 충진된 바이알주사제 | (주)에이프로젠바이오로직스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199701109/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 예측 적응증 데이터가 없고, 기존 적응증·작용 기전(MOA)·안전성 데이터가 모두 누락되어 있어 재창출 후보로서의 타당성을 판단할 수 없습니다.

**진행하려면 필요한 것:**
- TxGNN 파이프라인 재실행 및 `predicted_indications` 데이터 확보 *(Blocking)*
- DrugBank API를 통한 DrugBank ID, 작용 기전(MOA), 기존 적응증 조회 *(High)*
- 한국 허가 데이터 (MFDS/식약처) 수집 — 현재 허가건수 0건으로 해외 허가 자료로 대체 필요 *(Medium)*
- 안전성 데이터 보완 — 경고, 금기, 약물 상호작용 *(Medium)*

---

> **Data Gaps 요약 (Evidence Pack DG001–DG002)**
>
> | ID | 항목 | 심각도 | 해결 방법 |
> |----|------|--------|----------|
> | DG001 | 허가사항 경고/금기 | Blocking | MFDS 허가사항 PDF 다운로드 및 파싱 |
> | DG002 | 작용 기전 (MOA) | High | DrugBank API 조회 |

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

