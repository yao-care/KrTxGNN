---
layout: default
title: Phenytoin Sodium
parent: 모델 예측만 (L5)
nav_order: 824
evidence_level: L5
indication_count: 3
drugbank_id: DB00252
monitor_inn: "Phenytoin"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia", "beta-ketothiolase deficiency"]
last_modified_at: 2026-12-20
description: "Phenytoin Sodium: 예측 신규 적응증 삼차신경 신생물 (trigeminal nerve neoplasm) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Phenytoin Sodium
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

## Phenytoin Sodium: 삼차신경 신생물 (trigeminal nerve neoplasm)
{: .text-alpha }

## 한 문장 요약

Phenytoin Sodium은 전압 의존성 나트륨 채널을 차단하는 계열의 약물입니다.
TxGNN 모델은 **삼차신경 신생물(trigeminal nerve neoplasm)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 임상시험이나 문헌은 확인되지 않았습니다. 현재 근거는 모델 예측 수준(L5)에 머뭅니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201106874/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500605/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198100305/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197500285/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197000104/EE);  |
| 예측 신규 적응증 | 삼차신경 신생물 (trigeminal nerve neoplasm) |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 7건 / 전체 7건) |
| 허가증 수 | 7건 (유효 7건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Phenytoin Sodium 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “페니토인이 치료 효과를 나타내는 정확한 기전은 확립되지 않았으나, 막 나트륨 채널의 전압 의존적 차단을 수반하여 지속적인 고빈도 신경세포 방전을 감소시키는 것으로 생각된다.” 영어 원문: "The precise mechanism by which phenytoin exerts its therapeutic effect has not been established but is thought to involve the voltage-dependent blockade of membrane sodium channels resulting in a reduction in sustained high-frequency neuronal discharges." ([DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, Coupler LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=618272bb-eda8-8f65-e063-6394a90a9beb), 버전 2026-11-30; 확인일 2026-12-20). 일반적으로 phenytoin은 전압 의존성 나트륨 채널을 차단하여 과흥분 상태의 신경막을 안정화하는 것으로 알려져 있으며, 이는 신경병성 통증을 줄일 수 있는 기전입니다.

그러나 이러한 기전이 종양 생물학에 영향을 준다는 근거는 없습니다. 매우 높은 예측 점수는 삼차신경통(삼차신경 병변에 동반될 수 있는 증상)과의 네트워크상 근접성에서 비롯되었을 가능성이 큽니다. 검색된 문헌 2편도 삼차신경통 치료 전반과 Sturge-Weber 증후군을 다루고 있어 삼차신경 신생물 자체를 연구한 것이 아닙니다. 따라서 기대할 수 있는 이점이 있다 해도 증상 완화에 그칠 것입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [17997704](https://pubmed.ncbi.nlm.nih.gov/17997704/) | 2007 | Review | Expert Review of Neurotherapeutics | 삼차신경통의 다양한 약물·수술 치료를 개관한 문헌으로, 삼차신경 신생물을 직접 다루지 않음 |
| [9157801](https://pubmed.ncbi.nlm.nih.gov/9157801/) | 1997 | Case series | Anales Espanoles de Pediatria | Sturge-Weber 증후군 14례의 임상 특성과 치료 반응 검토로, 삼차신경 신생물과 직접 관련 없음 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 197000104 | 부광페니토인캡슐100밀리그램 | 백색의 캅셀내 백색분말임 | 부광약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197000104/EE) | 유효 |
| 197500285 | 환인히단토인정(페니토인) | 백색원형의 정제임. | 환인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197500285/EE) | 유효 |
| 198100305 | 삼진페니토인나트륨주사100밀리그램 | 무색투명한 액이 충진된 갈색앰플제 | 삼진제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198100305/EE) | 유효 |
| 198100651 | 페니톤주(페니토인나트륨)(수출용) | 본품은 무색투명한 액을 함유한 갈색의 앰플제 | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198100651/EE) | 유효 |
| 198500605 | 명인페니토인정100밀리그램 | 흰색 원형의 정제 | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500605/EE) | 유효 |

위 표는 허가 7건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
삼차신경 신생물을 직접 연구한 임상시험이나 문헌이 없고, 항종양 기전을 뒷받침하는 근거도 없어 근거 수준은 L5입니다. 높은 예측 점수는 삼차신경통과의 연관성에서 비롯된 것으로 보이며, 기대 효과도 증상 완화에 한정됩니다.

**진행하려면 필요한 것:**
- 삼차신경 신생물에서 phenytoin의 효과를 직접 평가한 전임상 또는 임상 연구
- 작용 기전(MOA) 데이터 확보
- 허가사항(경고·금기) 확인 및 안전성 검토
- 약물 상호작용 정보 확인

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, Coupler LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=618272bb-eda8-8f65-e063-6394a90a9beb) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

