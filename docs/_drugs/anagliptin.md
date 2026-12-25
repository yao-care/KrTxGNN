---
layout: default
title: Anagliptin
parent: 모델 예측만 (L5)
nav_order: 73
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-25
description: "Anagliptin: 예측 신규 적응증 옵시스모이형성증 (Opsismodysplasia) (근거 수준 L5). 기존 적응증: 제2형 당뇨병 (허가 적응증 원문은 데이터에 없으며, DPP-4 억제제로서의 임상 용도 정보에 근거)"
monitor_inn: "ANAGLIPTIN"
predicted_indications: ["opsismodysplasia", "thiamine-responsive dysfunction syndrome", "classic stiff person syndrome", "focal stiff limb syndrome", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy"]
---

# Anagliptin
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

## Anagliptin: 제2형 당뇨병에서 옵시스모이형성증(Opsismodysplasia)으로
{: .text-alpha }

## 한 문장 요약

Anagliptin은 DPP-4 억제제 계열의 약물로, 원래 제2형 당뇨병 치료에 사용되었습니다.
TxGNN 모델은 **옵시스모이형성증(Opsismodysplasia)**에 효과가 있을 수 있다고 예측하지만, 현재 이 방향을 지지하는 **임상시험은 0건, 문헌도 0편**입니다. 모델 예측만 존재하는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 제2형 당뇨병 (허가 적응증 원문은 데이터에 없으며, DPP-4 억제제로서의 임상 용도 정보에 근거) |
| 예측 신규 적응증 | 옵시스모이형성증 (Opsismodysplasia) |
| TxGNN 예측 점수 | 0.9943 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 6건 / 전체 6건) |
| 허가증 수 | 6건 (유효 6건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Anagliptin의 작용 기전(비공식 번역): “디펩티딜 펩티다아제 IV 저해제”. 영어 원문: "Dipeptidyl peptidase IV inhibitor" ([ChEMBL CHEMBL1929396 (anagliptin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1929396), CC BY-SA 3.0; 확인일 2026-11-19). 알려진 정보에 따르면 Anagliptin은 DPP-4(dipeptidyl peptidase 4)를 표적으로 하는 억제제이며, 인크레틴 분해를 억제하는 방식으로 제2형 당뇨병에서 사용됩니다. 일본에서 승인되어 있고, 한국에는 단일제와 메트포르민 복합제가 허가되어 있습니다.

옵시스모이형성증은 INPPL1(SHIP2) 기능 소실 변이로 발생하는 희귀 골격이형성증으로, PI3K/AKT 신호전달과 뼈 성장에 영향을 줍니다. DPP-4 억제와 INPPL1 기능, 골격 발달을 잇는 알려진 경로는 없습니다. 따라서 기전상 연관성은 확립되지 않았으며, 높은 TxGNN 점수(0.994)는 계산상의 예측일 뿐입니다.

참고로 같은 약물의 다른 예측 후보(점수 순)는 다음과 같습니다. 모두 임상시험과 문헌 근거가 없고 L5, Hold입니다.

| 순위 | 예측 질환 | TxGNN 점수 | 기전 연관성 |
|------|---------|-----------|-----------|
| 2 | 티아민 반응성 기능장애 증후군 | 0.9940 | 확립된 연관성 없음 |
| 3 | 국소 강직 사지 증후군 | 0.9938 | CD26/DPP-4의 면역 조절 역할에 근거한 간접적·추측적 가설 |
| 4 | 고전적 강직인간 증후군 | 0.9938 | 위와 동일한 추측적 가설. 당뇨병 동반이 흔해 안전성 고려는 필요하나 효능 신호는 아님 |
| 5 | 약물 유발 국소 지방이영양증 | 0.9914 | 대사·지방 신호전달에 근거한 약한 간접 가설 |
| 6 | 원심성 지방이영양증 | 0.9911 | 약한 간접 가설 |
| 7 | 압력 유발 국소 지방위축증 | 0.9908 | 확립된 연관성 없음 |
| 8 | 특발성 국소 지방이영양증 | 0.9902 | 약한 간접 가설 |

<!-- review:begin kr-lt-20261225-anagliptin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Anagliptin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT07442006](https://clinicaltrials.gov/study/NCT07442006) | Glycemic Variability of Combination Therapies in T2DM | Phase 4 | Recruiting | 178 | The Catholic University of Korea, Bucheon St. Mary's Hospital, Principal Investigator | 2025-10-29 – 2027-03-31 |
| [NCT04810507](https://clinicaltrials.gov/study/NCT04810507) | MAGE of Anagliptin Compared With Sitagliptin With Type 2 Diabetes Mellitus | Phase 4 | Completed | 89 | Kangdong Sacred Heart Hospital | 2018-11-09 – 2021-01-05 |
| [NCT01529541](https://clinicaltrials.gov/study/NCT01529541) | Efficacy and Safety of CWP-0403 Compared to Sitagliptin in Patients With Type 2 Diabetes Mellitus Insufficiently Controlled With Metformin Alone | Phase 3 | Completed | 200 | Kangbuk Samsung Hospital | 2011-05 – 2013-10 |
| [NCT01529528](https://clinicaltrials.gov/study/NCT01529528) | A Study to Efficacy and Safety of CWP-0403 in Type 2 Diabetes Mellitus Patients | Phase 3 | Completed | 117 | Kangbuk Samsung Hospital | 2011-05 – 2012-11 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 4건이 확인되었고 그중 4건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-anagliptin-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201502790 | 가드렛정100mg(아나글립틴) | 연한 노란색의 원형 필름코팅정 | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201502790/EE) | 유효 |
| 201600170 | 가드메트정100/1000밀리그램 | 진한 노란색의 장방형 필름코팅정제 | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201600170/EE) | 유효 |
| 201600172 | 가드메트정100/500밀리그램 | 연한 노란색의 장방형 필름코팅정제 | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201600172/EE) | 유효 |
| 201600171 | 가드메트정100/850밀리그램(아나글립틴, 메트포르민) | 노란색의 타원형 필름코팅정제 | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201600171/EE) | 유효 |

위 표는 허가 6건 중 4건입니다.

<!-- licenses:end -->

위 표의 허가는 모두 제이더블유중외제약(주)의 제품입니다(허가 건수와 상태는 빠른 개요와 위 표 참조).

<!-- review:begin kr-lic-20261125b-anagliptin-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “4건 모두 제이더블유중외제약(주)의 유효한 허가입니다.” 식품의약품안전처 의약품안전나라(nedrug) 현행 허가 목록(2026-11-25 데이터) 기준으로 수정했습니다: 2026-03 이후 엠파가드정(아나글립틴, 엠파글리플로진) 제품이 새로 허가되어 건수가 맞지 않습니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-12-01 수정: 고정된 허가 건수·상태 문구를 삭제했습니다. 최신 현황은 빠른 개요와 표를 참조하십시오. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125b-anagliptin-1 -->

<!-- review:begin kr-lf-20261225-anagliptin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Anagliptin의 자료에는 허가 6건이 있고, 그중 6건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M223014]메트포르민염산염\|[M262009]아나글립틴 | 3 |
| 주성분 (MFDS 원문) | 아나글립틴/엠파글리플로진 | 2 |
| 주성분 (MFDS 원문) | [M262009]아나글립틴 | 1 |
| 업체 | 제이더블유중외제약(주) | 6 |
| 제형 구성 | 복합제 | 5 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 6건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-anagliptin-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
옵시스모이형성증에 대한 예측은 TxGNN 점수만 높을 뿐, 임상시험과 문헌 근거가 전혀 없고 DPP-4 억제와 INPPL1/SHIP2 기능 사이의 기전적 연결도 확립되지 않았습니다. 허가 정보와 안전성 정보도 충분히 확보되지 않아 현재로서는 다음 단계로 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- 한국 허가사항(첨부문서)의 적응증, 경고, 금기 정보 확보
- 상세한 작용 기전(MOA) 데이터 확보
- DPP-4 억제와 PI3K/AKT·SHIP2 신호전달 또는 골격 발달의 연관성을 검증하는 전임상·기전 연구
- 질환 모델에서의 효능 검증 및 관련 문헌 체계적 검토
- 상위 후보 중 면역 기전 가설(강직인간 증후군군)이 있는 질환은 CD26/DPP-4 면역 조절 가설에 대한 별도 검증

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL1929396 (anagliptin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1929396) |
| 2026-12-01 | 허가 정보: “4건 모두 제이더블유중외제약(주)의 유효한 허가입니다.” → 자료 기준으로 수정(건수는 빠른 개요와 표) | 정정 (2026-12-01 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 6건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 4건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

