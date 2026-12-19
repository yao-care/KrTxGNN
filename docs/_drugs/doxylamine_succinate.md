---
layout: default
title: Doxylamine Succinate
parent: 모델 예측만 (L5)
nav_order: 344
evidence_level: L5
indication_count: 1
drugbank_id: DB00366
monitor_inn: "Doxylamine"
predicted_indications: ["nasal cavity disease"]
last_modified_at: 2026-12-19
description: "Doxylamine Succinate: 예측 신규 적응증 비강 질환 (nasal cavity disease) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Doxylamine Succinate
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **1** 건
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

## Doxylamine Succinate: 비강 질환 (nasal cavity disease)
{: .text-alpha }

## 한 문장 요약

Doxylamine Succinate는 항콜린 작용을 가진 1세대 에탄올아민계 H1 수용체 길항제입니다.
TxGNN 모델은 **비강 질환(nasal cavity disease)**에 효과가 있을 수 있다고 예측하지만, 이 방향을 직접 지지하는 **임상시험은 0건**, **문헌도 0편**으로 현재 모델 예측 단계에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202500644/EE); 이 약은 불면증의 보조치료 및 진정에 사용합니다.; [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202600284/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202502598/EE); 이 약은 불면증 보조치료 및 진정에 사용합니다.; [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202600296/EE); htt |
| 예측 신규 적응증 | 비강 질환 (nasal cavity disease) |
| TxGNN 예측 점수 | 0.9936 |
| 근거 수준 | L5 |
| 한국 시판 현황 | ✓ 시판 중 |
| 허가증 수 | 최소 20건 (목록이 일부일 수 있음) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되어 있지 않습니다. 알려진 약리학적 정보에 따르면 Doxylamine은 항콜린 작용을 동반한 1세대 H1 수용체 길항제입니다. H1 수용체를 차단하면 히스타민이 매개하는 콧물, 재채기, 가려움, 코막힘을 줄일 수 있고, 항콜린 작용은 비강 분비물을 줄이는 데 기여할 수 있습니다. 따라서 알레르기성 비염이나 혈관운동성 비염 같은 비강 증상에는 기전상 적용 가능성이 있습니다.

다만 "비강 질환"은 범위가 넓고 특정되지 않은 분류입니다. 0.9936이라는 높은 점수는 모델 예측값일 뿐이며, 이를 뒷받침하는 임상시험이나 문헌은 이번에 정리된 데이터에 없습니다. ChEMBL(EMBL-EBI)에 등록된 Doxylamine Succinate의 작용 기전(비공식 번역): “Histamine H1 수용체 길항제”. 영어 원문: "Histamine H1 receptor antagonist" ([ChEMBL CHEMBL1200392 (doxylamine succinate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200392), CC BY-SA 3.0; 확인일 2026-12-19).

또한 1세대 항히스타민제는 이미 감기·알레르기용 복합 일반의약품에 널리 쓰이고 있습니다. 따라서 이 예측 신호는 새로운 재창출 기회라기보다 기존의 증상 완화 목적 사용을 반영한 것일 수 있습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198601284 | 아졸정(독시라민석시네이트) | 연한 청색의 타원형정제이다. | 알파제약(주) | — | 유효 |
| 198701478 | 자비론정(독시라민숙신산염) | 흰색의 타원형 정제 | (주)씨엠지제약 | — | 유효 |
| 198802479 | 스메르정(독시라민숙신산염) | 흰색의 타원형 정제 | 지엘파마(주) | — | 유효 |
| 198900711 | 아론정(독시라민숙신산염) | 흰색의 타원형 필름코팅정 | 알리코제약(주) | — | 유효 |
| 199102275 | 포린피아정(독시라민숙신산염) | 연청색의 타원형 정제 | (주)한국파비스제약 | — | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

위 표는 단일 성분 제제 중 허가 적응증 문구가 기재된 주요 허가만 나열한 것이며, 전체 허가 목록은 일부만 확인된 상태입니다.

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
비강 질환에 대한 예측 점수는 높지만 직접 연구가 전혀 없어 근거 수준이 L5입니다. 대상 질환 범위가 지나치게 넓고, 기존 감기·알레르기 복합제 사용과 구분되는 새로운 가치가 불분명합니다.

**진행하려면 필요한 것:**
- 허가사항(첨부문서)의 경고, 금기, 약물 상호작용 정보 확보 (안전성 검토의 선결 조건)
- 작용 기전(MOA) 데이터 확보 및 기전 연계 분석
- "비강 질환"을 알레르기성 비염 등 구체적인 질환으로 좁히고, 해당 질환에 대한 임상시험·문헌 검토
- 기존 감기·알레르기 복합 일반의약품 사용과의 차별성 평가

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1200392 (doxylamine succinate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200392) |
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1200392 (doxylamine succinate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200392) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

