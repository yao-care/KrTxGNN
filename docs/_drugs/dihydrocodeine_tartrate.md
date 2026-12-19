---
layout: default
title: Dihydrocodeine Tartrate
parent: 모델 예측만 (L5)
nav_order: 323
evidence_level: L5
indication_count: 8
drugbank_id: DB01551
monitor_inn: "Dihydrocodeine"
predicted_indications: ["nasal cavity disease", "allergic urticaria", "papillary conjunctivitis", "faucial diphtheria", "cervical disc degenerative disorder", "headache disorder", "cold urticaria", "trigeminal autonomic cephalalgia"]
last_modified_at: 2026-12-19
description: "Dihydrocodeine Tartrate: 예측 신규 적응증 비강 질환 (nasal cavity disease) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Dihydrocodeine Tartrate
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

## Dihydrocodeine Tartrate: 비강 질환 (nasal cavity disease)
{: .text-alpha }

## 한 문장 요약

Dihydrocodeine Tartrate는 mu-오피오이드 수용체 작용제 계열의 반합성 오피오이드로, 진해 및 진통 작용을 가진 약물입니다.
TxGNN 모델은 **비강 질환(nasal cavity disease)**에 효과가 있을 수 있다고 예측하지만, 현재 이 질환을 직접 다룬 **임상시험은 0건, 문헌도 0편**입니다.
따라서 이 예측은 모델 점수에만 근거한 초기 단계의 가설입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197200376/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201501949/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201405776/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201505485/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202600066/EE);  |
| 예측 신규 적응증 | 비강 질환 (nasal cavity disease) |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 |
| 허가증 수 | 최소 20건 (목록이 일부만 제시되었을 수 있음) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Dihydrocodeine Tartrate의 작용 기전(비공식 번역): “뮤 오피오이드 수용체 작용제”. 영어 원문: "Mu opioid receptor agonist" ([ChEMBL CHEMBL2062266 (dihydrocodeine bitartrate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2062266), CC BY-SA 3.0; 확인일 2026-12-19). 알려진 정보에 따르면 Dihydrocodeine은 반합성 오피오이드로 mu-오피오이드 수용체 작용제이며, 진해 및 진통 효과를 나타냅니다.

상기도 질환에서 기침이나 통증을 완화하는 증상 완화 효과는 이론적으로 생각해 볼 수 있습니다. 그러나 이는 질병 자체를 치료하는 기전이 아니며, 추측 수준에 머무릅니다.

이 예측을 뒷받침하는 임상시험이나 문헌이 제시되지 않았으므로, 높은 TxGNN 점수는 모델 기반 예측일 뿐 실제 효능을 입증하지 않습니다.

## 한국 시판 정보

이번 보고서를 위해 정리된 자료에는 허가증이 최소 20건 포함되어 있으며, 목록이 일부일 수 있습니다. 이 중 단일성분 제제는 1건이고 나머지 19건은 복합제입니다. 아래는 단일성분 허가입니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 196900130 | 코푸시럽 | 갈색의 플라스틱병 또는 알루미늄호일 포장에 들어있는 엷은 적색의 방향성… | (주)유한양행 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196900130/EE) | 유효 |

위 표는 허가 최소 20건 중 1건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
비강 질환에 대한 임상시험과 문헌이 전혀 없고, 근거는 TxGNN 모델 점수뿐이어서 근거 수준은 L5입니다. 기전 근거도 증상 완화 수준의 추측에 그칩니다.

**진행하려면 필요한 것:**
- 비강 질환에서 Dihydrocodeine을 직접 평가한 임상시험 또는 문헌
- 작용 기전(MOA) 데이터 확보
- 허가사항(경고, 금기)의 확인 및 안전성 검토
- 오피오이드 계열의 의존성 및 남용 위험을 고려한 위험·편익 평가

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL2062266 (dihydrocodeine bitartrate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2062266) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

