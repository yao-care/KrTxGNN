---
layout: default
title: Phenobarbital
parent: 모델 예측만 (L5)
nav_order: 597
drugbank_id: DB01174
evidence_level: L5
indication_count: 3
monitor_inn: "Phenobarbital"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia", "beta-ketothiolase deficiency"]
last_modified_at: 2026-11-24
description: "Phenobarbital: 예측 신규 적응증 삼차신경 신생물 (근거 수준 L5). 기존 적응증: 불면, 진정, 간질"
---

# Phenobarbital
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

## Phenobarbital: 기존 허가 용도에서 삼차신경 신생물로
{: .text-alpha }

## 한 문장 요약

Phenobarbital은 국내에 정제 및 주사제가 허가되어 있는 바르비탈계 약물입니다(허가 건수와 상태는 빠른 개요 참조). 다만 허가 적응증 본문은 이번에 정리된 데이터에서 확인되지 않았습니다. TxGNN 모델은 **삼차신경 신생물(trigeminal nerve neoplasm)**을 최상위 후보로 예측했지만, 이를 직접 연구한 임상시험이나 문헌은 없어 근거는 **모델 예측 수준(L5)**에 그칩니다.

<!-- review:begin kr-lic-20261124c-phenobarbital-2 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “Phenobarbital은 국내에 단일성분 제제(정제 및 주사제) 7건이 허가되어 있는 바르비탈계 약물입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-phenobarbital-2 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 불면, 진정, 간질 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199403283/EE)) |
| 예측 신규 적응증 | 삼차신경 신생물 |
| TxGNN 예측 점수 | 0.9996 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 7건 / 전체 7건) |
| 허가증 수 | 7건 (유효 7건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Phenobarbital 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “신생아 발작 치료에 대한 페노바르비탈의 정확한 작용기전은 완전히 밝혀지지 않았으나, GABA A 수용체에 대한 작용을 통한 시냅스 억제의 증강이 관여하는 것으로 생각된다.” 영어 원문: "The precise mechanism of action for phenobarbital for the treatment of neonatal seizures is not fully understood, but it is thought to involve potentiation of synaptic inhibition through an action on the GABA A receptor." ([DailyMed: Sezaby (phenobarbital sodium) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8c7d0402-4977-4c25-bc4b-11db91339e9a), 버전 2026-10-23; 확인일 2026-11-19). 일반적으로 phenobarbital은 GABA-A 수용체의 양성 알로스테릭 조절제이자 항경련제로 알려져 있으나, 항종양 활성은 알려져 있지 않습니다.

기존 용도와 예측 질환 사이에도 신뢰할 만한 기전적 연결고리가 없습니다. 연결된 유일한 문헌은 Sturge-Weber 증후군 증례 보고(14례)로, 삼차신경 종양이 아닌 신경피부 혈관 기형 질환을 다룹니다. 여기서 phenobarbital은 발작 조절 목적으로 쓰였을 가능성이 높습니다. 높은 점수(0.9996)는 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성을 반영했을 가능성이 크며, 생물학적 근거나 실제 치료 관련성을 뜻하지는 않습니다. 설사 효과가 있더라도 동반된 발작의 증상 조절에 그칠 뿐, 질병 자체를 변화시키지는 않을 것입니다.

참고로 같은 예측 목록의 다른 후보는 다음과 같습니다.
- **삼차신경통** (점수 0.9988): GABA·글루타메이트 신호 조절이 관련된다는 간접적 근거는 있습니다. 그러나 확인된 문헌 대부분은 표준 치료제인 carbamazepine을 다루며 phenobarbital을 직접 평가하지 않았습니다. 이 질환 자체를 다룬 문헌이 있어 근거 수준은 L4로 평가되었으나, 직접 근거는 아닙니다.
- **베타-케토티올라제 결핍증** (점수 0.9981): 관련 근거가 전혀 없습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [9157801](https://pubmed.ncbi.nlm.nih.gov/9157801/) | 1997 | 증례 시리즈 | Anales espanoles de pediatria | Sturge-Weber 증후군 14례의 임상 특성과 치료 반응 검토. 삼차신경 종양을 직접 다룬 연구는 아님 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199403283 | 대원페노바르비탈정100밀리그람(수출용) | 백색의 원형 정제 | 대원제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199403283/EE) | 유효 |
| 201302662 | 대한루미날주10%(주사용페노바르비탈나트륨) | 무색 투명한 액을 충진한 무색투명한 유리앰플 | 대한약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201302662/EE) | 유효 |
| 201306822 | 제일페노바르비탈주사액(페노바르비탈나트륨)(앰플) | 무색의 맑은 액을 함유하는 앰플제 | (주)제일제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201306822/EE) | 유효 |
| 198401383 | 제일페노바르비탈주사액(페노바르비탈나트륨) | 무색투명한 액이 무색투명한 앰플에 든 주사제 | (주)제일제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198401383/EE) | 유효 |
| 197000212 | 하나페노바르비탈정 | 원형의 백색 정제 | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197000212/EE) | 유효 |

위 표는 허가 7건 중 5건입니다.

<!-- licenses:end -->

허가 건수와 상태는 빠른 개요에 있으며, 위에는 주요 5건만 나열했습니다. 나머지 2건은 수출용 제품(대한루미날주10% 수출용, 대원루미날주사200밀리그람 수출용)입니다.

<!-- review:begin kr-lic-20261124c-phenobarbital-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “전체 허가는 7건(모두 단일성분)이며, 위에는 주요 5건만 나열했습니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-phenobarbital-1 -->

<!-- review:begin kr-lf-20261225-phenobarbital-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Phenobarbital의 자료에는 허가 7건이 있고, 그중 7건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M217088]페노바르비탈나트륨 | 5 |
| 주성분 (MFDS 원문) | [M040685]페노바르비탈 | 2 |
| 업체 | 대원제약(주) | 2 |
| 업체 | 대한약품공업(주) | 2 |
| 업체 | (주)제일제약 | 2 |
| 업체 | 하나제약(주) | 1 |
| 제형 구성 | 단일제 | 7 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 7건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-phenobarbital-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건이 조회되었습니다. 주요(Major) 등급으로 확인된 항목은 morphine, morphine(리포좀), eliglustat, naldemedine, naloxegol, rolapitant 등입니다. 그 외 doxycycline, 코르티코스테로이드류(hydrocortisone, dexamethasone, prednisolone 등), pioglitazone, bupropion, aprepitant, metronidazole 등은 중등도(Moderate)입니다. Phenobarbital은 강한 CYP 효소 유도제이므로 병용약 농도 저하 가능성에 유의해야 합니다.
- 진정 및 의존성 위험이 있어, 삼차신경통의 기존 대안 약제 대비 불리한 후보로 평가됩니다.

경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
삼차신경 신생물에 대해 직접 연구한 임상시험과 문헌이 없고, 기전적 연결고리도 확인되지 않아 근거 수준은 L5입니다. 높은 TxGNN 점수만으로는 진행 근거가 되지 않습니다.

**진행하려면 필요한 것:**
- 식약처 허가사항(적응증, 경고, 금기) 원문 확인
- 상세 작용 기전(MOA) 데이터 확보
- 삼차신경 신생물 또는 삼차신경통에서 phenobarbital을 직접 평가한 연구 탐색
- 삼차신경통을 우선 후보로 재검토할 경우 carbamazepine 등 기존 표준 치료 대비 이점과 병용 시 상호작용 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Sezaby (phenobarbital sodium) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8c7d0402-4977-4c25-bc4b-11db91339e9a) |
| 2026-11-24 | 단일·복합 표기: “전체 허가는 7건(모두 단일성분)이며, 위에는 주요 5건만 나열했습니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-24 | 단일·복합 표기: “Phenobarbital은 국내에 단일성분 제제(정제 및 주사제) 7건이…” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 7건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

