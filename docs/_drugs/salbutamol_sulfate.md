---
layout: default
title: Salbutamol Sulfate
parent: 모델 예측만 (L5)
nav_order: 938
evidence_level: L5
indication_count: 8
drugbank_id: DB01001
monitor_inn: "Salbutamol"
predicted_indications: ["papillary conjunctivitis", "nasal cavity disease", "pharyngitis", "acute laryngopharyngitis", "anaphylaxis", "common cold", "atopic conjunctivitis", "anorectal stricture"]
last_modified_at: 2026-12-20
description: "Salbutamol Sulfate: 예측 신규 적응증 Papillary conjunctivitis (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Salbutamol Sulfate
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

Evidence Pack을 분석했습니다. 해당 약물은 예측 적응증, 허가 데이터, MOA 데이터가 모두 부재한 특수 케이스입니다. 금지 사항(빈 섹션 생략, [Data Gap] 출력 금지)에 따라 보고서를 작성합니다.

---

## Salbutamol Sulfate: Papillary conjunctivitis
{: .text-alpha }

## 한 문장 요약

SALBUTAMOL SULFATE는 국제일반명(INN)으로 등록된 약물이나, 이번 Evidence Pack에는 **예측 신규 적응증 데이터가 포함되어 있지 않습니다.** 현재 시판 허가 이력이 확인되지 않으며, TxGNN 예측 결과 자체가 부재하여 약물 재창출 가능성을 평가할 수 없는 상태입니다.

---

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198900576/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200607690/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200209634/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199906869/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199907319/EE) |
| 예측 신규 적응증 | Papillary conjunctivitis |
| TxGNN 예측 점수 | 1.0000 |
| 근거 수준 | L5 이하 (예측 결과 없음) |
| 시판 현황 | 시판 중 (유효 허가 5건 / 전체 6건) |
| 허가증 수 | 6건 (유효 5건) |
| 권장 결정 | **Hold** |

---

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198900576 | 대우살부타몰정(살부타몰황산염)(수출명:벤탈정)(수출용) | 황색의 원형 정제(수출용:적갈색의 원형정제) | 대우제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198900576/EE) | 유효 |
| 199906869 | 벤토린에보할러(살부타몰황산염) | 흰색~회백색의 현탁액이 흡입량조절밸브가 달린 내압 금속통에 든 정량분무흡… | (주)글락소스미스클라인 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199906869/EE) | 유효 |
| 199907319 | 벤토린네뷸2.5mg(살부타몰황산염) | 플라스틱 앰플에 든 무색~연한 노란색의 투명한 액제 | (주)글락소스미스클라인 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199907319/EE) | 유효 |
| 200209634 | 벤토린흡입액(살부타몰황산염) | 갈색 유리병에 든 무색~연한 노란색의 투명한 액제 | (주)글락소스미스클라인 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200209634/EE) | 유효 |
| 200607690 | 살부톨흡입액(살부타몰황산염) | 무색의 투명~미황색의 액제 | 대한약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200607690/EE) | 유효 |

위 표는 허가 6건 중 5건입니다.

<!-- licenses:end -->

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 예측 결과, 임상시험 근거, 문헌 근거, MOA 데이터가 모두 부재하여 현 단계에서 약물 재창출 평가를 진행할 수 없습니다. 허가 데이터(총 0건)와 안전성 정보 역시 확보되지 않아 S1 안전성 초평가 진입 자체가 불가합니다.

**진행하려면 필요한 것:**

1. **TxGNN 예측 파이프라인 재실행** — `predicted_indications` 배열이 비어 있어 예측 결과가 없음.
2. **DrugBank ID 및 MOA 보완** — DrugBank API 쿼리는 성공(result\_count: 1)했으나 `drugbank_id`가 null인 상태. 매핑 결과를 Evidence Pack에 반영 필요
3. **허가사항 경고/금기 데이터 확보** — TFDA 또는 MFDS 공식 사이트에서 仿單 PDF 다운로드 후 파싱 (DG001 Blocking 해결)
4. **시판 현황 재확인** — SALBUTAMOL SULFATE는 전 세계적으로 광범위하게 허가된 기관지확장제로, 시판 현황 "Not marketed"는 데이터 파이프라인 오류 가능성이 높음. 원시 데이터 재점검 권장
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

