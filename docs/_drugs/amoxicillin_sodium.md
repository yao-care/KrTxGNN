---
layout: default
title: Amoxicillin Sodium
parent: 모델 예측만 (L5)
nav_order: 69
evidence_level: L5
indication_count: 8
drugbank_id: DB01060
monitor_inn: "Amoxicillin"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague"]
last_modified_at: 2026-12-20
description: "Amoxicillin Sodium: 예측 신규 적응증 Hyperamylasemia (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Amoxicillin Sodium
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

Evidence Pack을 분석합니다. `predicted_indications`가 비어 있고 허가 데이터·안전성 정보 모두 수집되지 않은 극단적 데이터 부족 케이스입니다. 규칙에 따라 빈 섹션은 생략하고, `[Data Gap]`은 출력하지 않으며, 실제 데이터만으로 보고서를 작성합니다.

---

## Amoxicillin Sodium: Hyperamylasemia
{: .text-alpha }

## 한 문장 요약

AMOXICILLIN SODIUM은 베타-락탐계 광역 스펙트럼 항생제로 알려진 약물입니다.
현재 Evidence Pack에는 **TxGNN 예측 적응증이 존재하지 않으며**, 허가 데이터·임상시험·문헌·안전성 정보 모두 수집되지 않았습니다.
최소한의 분석 근거가 확보되지 않아 정식 재창출 평가를 진행할 수 없습니다.

---

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200801301/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201109013/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201109014/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199200517/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200607737/EE);  |
| 예측 신규 적응증 | Hyperamylasemia |
| TxGNN 예측 점수 | 0.9963 |
| 근거 수준 | L5 이하 (모델 예측조차 없음) |
| 시판 현황 | 시판 중 (유효 허가 10건 / 전체 12건) |
| 허가증 수 | 12건 (유효 10건) |
| 권장 결정 | Hold |

---

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198301334 | 폭소린주사1그램(아목시실린나트륨) | 백색의 분말이 든 무색투명한 바이알 주사제 | 삼진제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198301334/EE) | 유효 |
| 199200516 | 아모크라주0.6그램(아목시실린나트륨-클라불란산칼륨5:1) | 무색투명한 바이알에 흰색 또는 미백색의 가루가 든 주사제 | 건일제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199200516/EE) | 유효 |
| 199200517 | 아모크라주1.2그램(아목시실린나트륨-클라불란산칼륨5:1) | 무색투명한 바이알에 흰색 또는 미백색의 가루가 든 주사제 | 건일제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199200517/EE) | 유효 |
| 200001259 | 썰타목스주1500mg(주사용아목시실린나트륨ㆍ설박탐나트륨) | 흰색 내지 황백색 가루가 든 바이알제 | 알보젠코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200001259/EE) | 유효 |
| 200001260 | 썰타목스주750mg(주사용아목시실린나트륨ㆍ설박탐나트륨) | 흰색 내지 황백색 가루가 든 바이알제 | 알보젠코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200001260/EE) | 유효 |

위 표는 허가 12건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

---

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 예측 결과가 없고, 허가 데이터·안전성 정보·임상 근거 모두 수집되지 않아 재창출 후보로서의 타당성을 판단할 수 없습니다.

**진행하려면 필요한 것:**
- **DrugBank ID 확인** — `AMOXICILLIN SODIUM`의 DrugBank 매핑 성공(query_log #2에서 result_count=1) 결과를 파이프라인에 반영하여 `drugbank_id` 필드 채우기
- **TxGNN 예측 재실행** — DrugBank ID 확보 후 KG 예측 및 DL 예측 재실행하여 `predicted_indications` 생성
- **MOA 데이터 수집** — DrugBank API에서 작용 기전 조회 (Data Gap DG002 해소)
- **안전성 데이터 수집** — MFDS 또는 국내 허가 현황 확인, 주요 경고·금기·DDI 수집 (Data Gap DG001 해소)
- **적응증 데이터 확인** — `original_indications` 배열이 비어 있으므로 허가사항 원문에서 기존 적응증 추출 필요

> ⚠️ **참고**: `query_log #2` (DrugBank 조회)에서 `result_count: 1`이 반환되었으나 `drugbank_id`가 `null`로 남아 있습니다. 파이프라인 매핑 단계에서 오류가 발생했을 가능성이 있으므로 먼저 이 부분을 점검하시기 바랍니다.
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

