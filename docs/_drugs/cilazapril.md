---
layout: default
title: Cilazapril
parent: 모델 예측만 (L5)
nav_order: 213
evidence_level: L5
indication_count: 3
monitor_inn: "cilazapril"
predicted_indications: ["pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "malignant hypertensive renal disease"]
last_modified_at: 2026-11-24
description: "Cilazapril: 예측 신규 적응증 원인이 불분명한 다요인성 폐고혈압 (pulmonary hypertension with unclear multifactorial mechanism) (근거 수준 L5). 기존 적응증: 본태고혈압, 신성고혈압"
---

# Cilazapril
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

## Cilazapril: ACE 억제제 → 원인이 불분명한 다요인성 폐고혈압 (pulmonary hypertension with unclear multifactorial mechanism)
{: .text-alpha }

## 한 문장 요약

Cilazapril은 안지오텐신 전환효소(ACE)를 억제하는 약물로, 고혈압과 울혈성 심부전 치료에 사용됩니다.
TxGNN 모델은 **원인이 불분명한 다요인성 폐고혈압(pulmonary hypertension with unclear multifactorial mechanism)**에 효과가 있을 수 있다고 예측합니다.
다만 이 예측을 직접 뒷받침하는 임상시험이나 문헌은 현재 확인되지 않았습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 본태고혈압, 신성고혈압 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199300660/EE)) |
| 예측 신규 적응증 | 원인이 불분명한 다요인성 폐고혈압 (pulmonary hypertension with unclear multifactorial mechanism) |
| TxGNN 예측 점수 | 0.9920 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 3건 / 전체 3건) |
| 허가증 수 | 3건 (유효 3건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Cilazapril의 작용 기전(비공식 번역): “안지오텐신 전환효소 억제제”. 영어 원문: "Angiotensin-converting enzyme inhibitor" ([ChEMBL CHEMBL515606 (cilazapril): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL515606), CC BY-SA 3.0; 확인일 2026-11-19). 일반적으로 알려진 ACE 억제제의 약리에 따르면, cilazapril은 안지오텐신 II의 생성을 줄여 혈관 수축과 혈관 리모델링을 완화할 수 있습니다.

폐동맥에서도 이러한 혈관 긴장도와 구조 변화가 병태에 관여할 수 있어, 기전상 폐고혈압에 적용될 가능성은 있습니다. 그러나 이는 일반적인 약리 원리에 근거한 추정일 뿐이며, 이 질환을 직접 다룬 연구로 확인된 바는 없습니다.

참고로 이 데이터에는 폐고혈압의 다른 하위 유형(저산소증·폐질환 동반형)에 대한 전임상 연구가 있으나, 이는 본 예측 질환을 직접 연구한 것이 아니므로 근거 수준 판정에는 반영하지 않았습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199300660 | 제일실라자프릴정1.0밀리그램(실라자프릴수화물) | 미황색의 원형필름코팅정 | 제일약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199300660/EE) | 유효 |
| 199300654 | 제일실라자프릴정2.5밀리그램(실라자프릴수화물) | 담홍색의 원형필름코팅정 | 제일약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199300654/EE) | 유효 |
| 199300655 | 제일실라자프릴정0.5밀리그램(실라자프릴수화물) | 백색의원형필름코팅정 | 제일약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199300655/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-cilazapril-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Cilazapril의 자료에는 허가 3건이 있고, 그중 3건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M222868]실라자프릴수화물 | 3 |
| 업체 | 제일약품(주) | 3 |
| 제형 구성 | 단일제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 3건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-cilazapril-1 -->

## 안전성 고려사항

- **약물 상호작용**: 약리학 데이터상 표적은 안지오텐신 전환효소(ACE)이며, 개별 약물 간 상호작용 등급 정보는 없습니다.

그 외 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 점수는 높지만 이 질환을 직접 다룬 임상시험이나 문헌이 없어 모델 예측만 존재하는 L5 단계입니다. 허가사항의 경고·금기 정보와 작용 기전 데이터도 확보되지 않았습니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기) 문서 확보 및 분석
- DrugBank 등에서 작용 기전(MOA) 데이터 확보
- 해당 폐고혈압 유형에 대한 전임상·임상 연구 탐색
- 전신 저혈압, 신기능, 고칼륨혈증 등 ACE 억제제 관련 안전성 평가 계획

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL515606 (cilazapril): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL515606) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 3건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

