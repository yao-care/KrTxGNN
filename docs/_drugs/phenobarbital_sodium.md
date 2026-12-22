---
layout: default
title: Phenobarbital Sodium
parent: 모델 예측만 (L5)
nav_order: 817
evidence_level: L5
indication_count: 3
drugbank_id: DB01174
monitor_inn: "Phenobarbital"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia", "beta-ketothiolase deficiency"]
last_modified_at: 2026-12-20
description: "Phenobarbital Sodium: 예측 신규 적응증 삼차신경 종양 (trigeminal nerve neoplasm) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Phenobarbital Sodium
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

## Phenobarbital Sodium: 삼차신경 종양 (trigeminal nerve neoplasm)
{: .text-alpha }

## 한 문장 요약

Phenobarbital Sodium은 GABA-A 수용체 활성을 높이는 바르비튜레이트계 항경련·진정제입니다.
TxGNN 모델은 **삼차신경 종양(trigeminal nerve neoplasm)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 임상시험과 문헌은 없어 근거 수준은 **L5**(모델 예측만 있음)입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199403283/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201302662/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201306822/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198401383/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197000212/EE);  |
| 예측 신규 적응증 | 삼차신경 종양 (trigeminal nerve neoplasm) |
| TxGNN 예측 점수 | 0.9996 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 7건 / 전체 7건) |
| 허가증 수 | 7건 (유효 7건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Phenobarbital Sodium 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “신생아 발작 치료에 대한 페노바르비탈의 정확한 작용기전은 완전히 밝혀지지 않았으나, GABA A 수용체에 대한 작용을 통한 시냅스 억제의 증강이 관여하는 것으로 생각된다.” 영어 원문: "The precise mechanism of action for phenobarbital for the treatment of neonatal seizures is not fully understood, but it is thought to involve potentiation of synaptic inhibition through an action on the GABA A receptor." ([DailyMed: Sezaby (phenobarbital sodium) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8c7d0402-4977-4c25-bc4b-11db91339e9a), 버전 2026-10-23; 확인일 2026-12-20). 일반적으로 알려진 바에 따르면 phenobarbital은 GABA-A 수용체의 양성 알로스테릭 조절제로, 항경련 및 진정 작용을 나타냅니다.

종양 억제와 연결되는 기전은 확인되지 않았습니다. 이 약은 병변과 관련된 발작 등의 증상을 조절할 수는 있어도 종양 자체를 치료한다고 보기는 어렵습니다. 높은 TxGNN 점수(0.9996)는 네트워크 기반 예측일 뿐, 임상적 뒷받침이 없습니다.

연결된 유일한 문헌(PMID 9157801)은 Sturge-Weber 증후군(신경피부 혈관 질환)에 관한 것으로, 삼차신경 종양을 직접 다루지 않아 간접적인 연관에 그칩니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [9157801](https://pubmed.ncbi.nlm.nih.gov/9157801/) | 1997 | 증례 시리즈 | Anales espanoles de pediatria | Sturge-Weber 증후군 14례의 임상 특성, 경과, 치료 반응 검토 (삼차신경 종양을 직접 다루지 않음) |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 197000212 | 하나페노바르비탈정 | 원형의 백색 정제 | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197000212/EE) | 유효 |
| 198401383 | 제일페노바르비탈주사액(페노바르비탈나트륨) | 무색투명한 액이 무색투명한 앰플에 든 주사제 | (주)제일제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198401383/EE) | 유효 |
| 199403283 | 대원페노바르비탈정100밀리그람(수출용) | 백색의 원형 정제 | 대원제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199403283/EE) | 유효 |
| 199403287 | 대원루미날주사200밀리그람(페노바르비탈나트륨)-수출용 | 무색투명한 앰플 | 대원제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199403287/EE) | 유효 |
| 201302662 | 대한루미날주10%(주사용페노바르비탈나트륨) | 무색 투명한 액을 충진한 무색투명한 유리앰플 | 대한약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201302662/EE) | 유효 |

위 표는 허가 7건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
삼차신경 종양을 직접 다룬 임상시험이나 문헌이 없고, 기전상 종양 억제와의 연결도 확인되지 않습니다. 높은 모델 점수만으로는 추가 개발을 정당화하기 어렵습니다.

**진행하려면 필요한 것:**
- 삼차신경 종양을 직접 대상으로 한 전임상 또는 임상 근거
- 작용 기전(MOA) 데이터 보완
- 허가사항(경고, 금기)의 안전성 정보 확인 및 정리

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Sezaby (phenobarbital sodium) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8c7d0402-4977-4c25-bc4b-11db91339e9a) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Sezaby (phenobarbital sodium) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8c7d0402-4977-4c25-bc4b-11db91339e9a) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

