---
layout: default
title: Ceftolozane Sulfate
parent: 모델 예측만 (L5)
nav_order: 216
evidence_level: L5
indication_count: 10
drugbank_id: DB09050
monitor_inn: "Ceftolozane"
predicted_indications: ["gonococcal urethritis", "Ureaplasma urethritis", "uterine inflammatory disease", "xanthogranulomatous pyelonephritis", "hyperamylasemia", "polyclonal hyperviscosity syndrome", "urogenital tuberculosis", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease"]
last_modified_at: 2026-12-19
description: "Ceftolozane Sulfate: 예측 신규 적응증 임질성 요도염 (gonococcal urethritis) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Ceftolozane Sulfate
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **10** 건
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

## Ceftolozane Sulfate: 임질성 요도염 (gonococcal urethritis)
{: .text-alpha }

## 한 문장 요약

Ceftolozane Sulfate는 세균의 세포벽 합성을 억제하는 세팔로스포린계 베타락탐 항생제입니다.
TxGNN 모델은 **임질성 요도염(gonococcal urethritis)**에 효과가 있을 수 있다고 예측하지만(점수 0.9989), 이를 뒷받침하는 임상시험과 문헌은 현재 없습니다. 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201701737/EE) |
| 예측 신규 적응증 | 임질성 요도염 (gonococcal urethritis) |
| TxGNN 예측 점수 | 0.9989 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Ceftolozane Sulfate의 작용 기전(비공식 번역): “세균 페니실린 결합 단백질 억제제”. 영어 원문: "Bacterial penicillin-binding protein inhibitor" ([ChEMBL CHEMBL1213250 (ceftolozane sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1213250), CC BY-SA 3.0; 확인일 2026-12-19). 다만 Ceftolozane은 세팔로스포린계 베타락탐 항생제로, 세균의 페니실린 결합 단백질을 억제하여 세포벽 합성을 방해합니다. 따라서 세균성 요로생식기 감염에 대한 예측은 생물학적으로 가능성이 있습니다.

그러나 이번에 정리된 자료에는 임질균(*Neisseria gonorrhoeae*)에 대한 활성 자료가 없습니다. 임질의 표준 치료는 효능이 입증된 다른 세팔로스포린(예: ceftriaxone)에 의존합니다. 높은 예측 점수는 모델 산출값일 뿐이며, 임상적 타당성을 의미하지 않습니다.

참고로 같은 모델이 예측한 다른 항목(Ureaplasma 요도염, 요로결핵 등)은 세포벽 구조나 내성 기전상 베타락탐의 활성을 기대하기 어렵습니다. 이는 요도염·요로생식기 감염이라는 범주 수준의 연관성이 반영된 결과일 가능성이 있습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201701737 | 저박사주 | 흰색 내지 노란색을 띠는 가루가 무색투명한 바이알에 든 주사제 | 한국엠에스디(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201701737/EE) | 유효 |

<!-- licenses:end -->

이 허가는 복합제 허가이며, 단일 성분 Ceftolozane의 허가 현황을 나타내지 않습니다.

<!-- review:begin kr-lf-20261225-ceftolozane_sulfate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Ceftolozane Sulfate의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M117355]타조박탐나트륨\|[M264866]세프톨로잔황산염 | 1 |
| 업체 | 한국엠에스디(주) | 1 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-ceftolozane_sulfate-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
임질성 요도염에 대한 임상시험과 문헌이 없고 모델 예측만 있어 근거 수준이 L5입니다. 임질균에 대한 활성 자료도 없으며, 표준 치료제가 이미 확립되어 있습니다.

**진행하려면 필요한 것:**
- *Neisseria gonorrhoeae*에 대한 in vitro 감수성(MIC) 자료
- 상세한 작용 기전 데이터
- 허가사항 원문(경고·금기)의 확보 및 안전성 검토
- 기존 표준 치료(예: ceftriaxone) 대비 필요성에 대한 근거

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1213250 (ceftolozane sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1213250) |
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1213250 (ceftolozane sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1213250) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

