---
layout: default
title: Atropine Sulfate
parent: 모델 예측만 (L5)
nav_order: 104
evidence_level: L5
indication_count: 2
drugbank_id: DB00572
monitor_inn: "Atropine"
predicted_indications: ["migraine disorder", "migraine with brainstem aura"]
last_modified_at: 2026-12-20
description: "Atropine Sulfate: 예측 신규 적응증 Migraine disorder (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Atropine Sulfate
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **2** 건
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

## Atropine Sulfate: Migraine disorder
{: .text-alpha }

---

## 한 문장 요약

Atropine Sulfate는 무스카린 수용체 길항제(항콜린성 약물)로, 서맥·유기인산 중독 해독·수술 전 처치 등에 사용되어 온 약물입니다.
이번 Evidence Pack에는 **TxGNN 예측 적응증이 생성되지 않았으며**, 한국 허가 이력 및 안전성 데이터 또한 수집되지 않아 정식 약물 재창출 평가를 진행할 수 없습니다.

---

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198100655/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202104961/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202500932/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196400054/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202502791/EE);  |
| 예측 신규 적응증 | Migraine disorder |
| TxGNN 예측 점수 | 0.9956 |
| 근거 수준 | L5 (모델 예측 부재, 실제 연구 근거 없음) |
| 한국 시판 현황 | 미출시 |
| 허가증 수 | 0건 |
| 권장 결정 | Hold |

---

## 데이터 현황

이번 Evidence Pack에는 약물 재창출 평가의 핵심 데이터 두 가지가 누락되어 있습니다.

첫째, **DrugBank ID가 확인되지 않았습니다.** DrugBank 조회는 성공(result_count: 1)으로 기록되었으나 `drugbank_id` 필드가 비어 있습니다. TxGNN 예측 파이프라인은 DrugBank ID를 기반으로 지식 그래프 탐색을 수행하므로, ID 매핑 실패 시 예측 후보가 생성되지 않습니다.

미국 FDA가 승인한 Atropine Sulfate 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “아트로핀은 평활근, 심근, 분비선 세포의 무스카린성 콜린 수용체와 말초 자율신경절 및 중추신경계에서 유기인계 중독으로 인한 과잉 아세틸콜린을 포함한 아세틸콜린의 작용을 경쟁적으로 차단한다.” 영어 원문: "Atropine competitively blocks the effects of acetylcholine, including excess acetylcholine due to organophosphorus poisoning, at muscarinic cholinergic receptors on smooth muscle, cardiac muscle, secretory gland cells, and in peripheral autonomic ganglia and the central nervous system." ([DailyMed: Atropen Auto-Injector (atropine) prescribing information, Meridian Medical Technologies LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e2d4307d-da8f-49f5-aac0-02355dd9ffb7), 버전 2022-09-15; 확인일 2026-12-20).

한국 허가 데이터 부재(미출시)와 맞물려, 현재 상태로는 약물 재창출 후보 타당성을 평가할 근거가 충분하지 않습니다.

---

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 196900033 | 대한아트로핀황산염주사액 | 무색투명한 액을 앰플에 충진한 것 | 대한약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196900033/EE) | 유효 |
| 197500147 | 제일아트로핀황산염주사액(수출용) | 무색 투명한 액이 든 갈색 투명한 앰플주사제 | (주)제일제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197500147/EE) | 유효 |
| 198100655 | 삼양아트로핀주사제 | 무색 또는 밝은 갈색의 액이 스테인리스 용기의 1회용 프리필드 자동주사기… | 삼양화학공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198100655/EE) | 유효 |
| 199403253 | 알콘아트로핀황산염1%점안제(아트로핀황산염수화물) | 무색의 용액이 무색투명한 플라스틱 용기에 든 점안제 | 한국알콘(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199403253/EE) | 유효 |
| 200400582 | 제일제약아트로핀황산염주사액0.1%(수출용) | 무색 투명한 액이 든 무색 투명한 앰플주사제 | (주)제일제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200400582/EE) | 유효 |

위 표는 허가 20건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

---

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 예측 적응증이 생성되지 않았고, 한국 허가 데이터 및 안전성 정보 모두 확인되지 않아 약물 재창출 평가를 진행할 수 없습니다.

**진행하려면 필요한 것:**
- DrugBank ID 확보 및 매핑 재시도 (`DB` 식별자 확인 후 TxGNN 예측 파이프라인 재실행)
- DrugBank API에서 MOA, 약물 분류, 독성 데이터 조회
- 한국 식약처(MFDS) 허가 데이터베이스에서 ATROPINE SULFATE 허가 현황 확인
- 허가사항 PDF 다운로드 및 파싱을 통해 경고·금기 정보 수집 (Data Gap DG001 해소)

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Atropen Auto-Injector (atropine) prescribing information, Meridian Medical Technologies LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e2d4307d-da8f-49f5-aac0-02355dd9ffb7) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

