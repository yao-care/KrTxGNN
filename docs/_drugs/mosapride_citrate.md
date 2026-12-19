---
layout: default
title: Mosapride Citrate
parent: 모델 예측만 (L5)
nav_order: 648
evidence_level: L5
indication_count: 1
drugbank_id: DB11675
monitor_inn: "Mosapride"
predicted_indications: ["insomnia (disease)"]
last_modified_at: 2026-12-19
description: "Mosapride Citrate: 예측 신규 적응증 불면증 (insomnia (disease)) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Mosapride Citrate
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

## Mosapride Citrate: 불면증 (insomnia (disease))
{: .text-alpha }

## 한 문장 요약

Mosapride Citrate는 위장관 운동을 촉진하는 약물로, 한국에서 단일 성분 제제로 널리 시판되고 있습니다.
TxGNN 모델은 **불면증(insomnia)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 임상시험과 문헌은 **없습니다**.
따라서 이 예측은 모델 출력 단계에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200702965/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200100564/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200100565/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200606308/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200606318/EE);  |
| 예측 신규 적응증 | 불면증 (insomnia (disease)) |
| TxGNN 예측 점수 | 0.9987 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 |
| 허가 수 | 최소 20건 (목록이 일부만 포함되었을 수 있음) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 이 보고서에 정리된 자료에는 없습니다. 일반적인 약리학 지식에 따르면 mosapride는 선택적 5-HT4 수용체 작용제이며, 활성 대사체는 5-HT3 길항 작용도 가지는 위장관 운동 촉진제입니다. 이는 제공된 데이터가 아닌 일반 지식에 근거한 설명입니다.

불면증과의 연결 고리는 추측 수준입니다. 세로토닌 신호가 수면-각성 조절에 관여할 수 있고, 장-뇌 축을 통해 위장관 불편감이 줄면 수면 방해가 완화될 수 있다는 가설이 가능합니다. 다만 이를 지지하는 데이터는 이번 자료에 없습니다.

TxGNN의 높은 점수(0.9987)는 모델 내부의 연결 구조(예: 세로토닌 관련 표적의 공유)를 반영했을 가능성이 있으며, 실제 치료 신호와는 구분해야 합니다.

## 한국 시판 정보

허가 목록은 일부만 포함되었을 수 있으며, 아래는 주요 5건입니다. 허가 적응증 텍스트는 데이터에 본문이 아닌 링크만 기록되어 있어 요약하지 않았습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200100564 | 가스모틴산제(모사프리드시트르산염수화물) | 이 약은 흰색의 산제로서, 무향이고 단맛이 있다 | (주)대웅제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200100564/EE) | 유효 |
| 200100565 | 가스모틴정5밀리그램(모사프리드시트르산염수화물) | 이약은 분할선을 가진 흰색의 장방형 필름코팅정제이다 | (주)대웅제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200100565/EE) | 유효 |
| 200606308 | 프라임모사프리드정5밀리그램(모사프리드시트르산염수화물) | 흰색의 장방형 필름코팅정제 | 한국프라임제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200606308/EE) | 유효 |
| 200606318 | 모사프론정(모사프리드시트르산염수화물) | 흰색의 장방형 필름코팅정제 | 동국제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200606318/EE) | 유효 |
| 200606321 | 모사무라정(모사프리드시트르산염수화물) | 흰색의 장방형 필름코팅정제 | 오스틴제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200606321/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
불면증을 직접 다룬 임상시험이나 문헌이 없고, 근거는 TxGNN 모델 점수뿐이므로 근거 수준은 L5입니다. 기전 데이터와 안전성 정보도 부족해 현 단계에서는 진행을 보류합니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기) 확보 및 안전성 검토
- DrugBank 등을 통한 작용 기전 데이터 확보
- 5-HT4/5-HT3 경로와 수면 조절의 연관성을 다룬 전임상·기전 연구 조사
- 불면증 대상 임상시험 또는 관찰 연구 문헌 탐색
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

