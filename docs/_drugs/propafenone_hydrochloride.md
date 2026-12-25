---
layout: default
title: Propafenone Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 784
evidence_level: L5
indication_count: 6
drugbank_id: DB01182
monitor_inn: "Propafenone"
predicted_indications: ["manic bipolar affective disorder", "periodic paralysis with transient compartment-like syndrome", "Prinzmetal angina", "arrhythmogenic right ventricular cardiomyopathy", "nephrogenic syndrome of inappropriate antidiuresis", "trichotillomania"]
last_modified_at: 2026-12-19
description: "Propafenone Hydrochloride: 예측 신규 적응증 조증 양극성 정동장애 (manic bipolar affective disorder) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Propafenone Hydrochloride
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **6** 건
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

## Propafenone Hydrochloride: 조증 양극성 정동장애 (manic bipolar affective disorder)
{: .text-alpha }

## 한 문장 요약

Propafenone Hydrochloride는 나트륨 채널을 차단하는 클래스 Ic 항부정맥제입니다.
TxGNN 모델은 **조증 양극성 정동장애(manic bipolar affective disorder)**에 효과가 있을 수 있다고 예측하지만, 이 방향을 치료적으로 지지하는 임상시험은 없습니다. 확보된 **문헌 3편**은 모두 이상반응 또는 약물 상호작용에 관한 보고입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201400277/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201310300/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201400279/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201400278/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201310293/EE) |
| 예측 신규 적응증 | 조증 양극성 정동장애 (manic bipolar affective disorder) |
| TxGNN 예측 점수 | 0.9980 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 5건 / 전체 7건) |
| 허가증 수 | 7건 (유효 5건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Propafenone Hydrochloride 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “프로파페논은 국소마취 효과 및 심근막에 대한 직접적인 안정화 작용을 가진 Class 1C 항부정맥제이다. 프로파페논의 전기생리학적 효과는 단상 활동전위의 상승 속도(Phase 0) 감소로 나타난다.” 영어 원문: "Propafenone is a Class 1C antiarrhythmic drug with local anesthetic effects, and a direct stabilizing action on myocardial membranes. The electrophysiological effect of propafenone manifests itself in a reduction of upstroke velocity (Phase 0) of the monophasic action potential." ([DailyMed: propafenone hydrochloride prescribing information, Northstar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2ecd6452-ccc3-493f-9a4a-69f0fbf67a42), 버전 2026-06-04; 확인일 2026-12-19). 일반적으로 알려진 바에 따르면 propafenone은 나트륨 채널 차단 작용과 약한 베타 차단 작용을 가진 항부정맥제이며, 조증에 대한 확립된 항조증 기전은 없습니다.

확보된 문헌은 치료 효과가 아니라 해로운 신호를 보여 줍니다. propafenone에 이차적으로 발생한 조증 증례 보고가 있고, venlafaxine과의 상호작용으로 인한 기질성 정신병 증례(CYP2D6 매개 가능성)도 보고되었습니다. 따라서 이 예측은 재창출 기회라기보다 정신과적 부작용 가능성이라는 안전성 쟁점에 가깝습니다. 매우 높은 TxGNN 점수는 임상 자료로 뒷받침되지 않습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [2579063](https://pubmed.ncbi.nlm.nih.gov/2579063/) | 1985 | 증례 보고 | The Journal of Clinical Psychiatry | propafenone 투여 후 이차적으로 발생한 조증 1례. 항우울제 bupropion과 화학적으로 유사하여 정동 관련 부작용 가능성이 제기됨 |
| [11949740](https://pubmed.ncbi.nlm.nih.gov/11949740/) | 2001 | 증례 보고 | International Journal of Psychiatry in Medicine | 양극성 정동장애 환자에서 venlafaxine-propafenone 상호작용으로 인한 기질성 정신병 |
| [32124390](https://pubmed.ncbi.nlm.nih.gov/32124390/) | 2020 | 종설 | Pharmacological Reports | 항정신병약과 심혈관계 약물 간 해로운 상호작용 평가 |

<!-- review:begin kr-lt-20261225-propafenone_hydrochloride-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Propafenone Hydrochloride을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT07270848](https://clinicaltrials.gov/study/NCT07270848) | Dronedarone Rhythm Intervention for Early Atrial Fibrillation | Phase 4 | Not Yet Recruiting | 1898 | Inha University Hospital · Korea University Ansan Hospital · Soonchunhyang University Bucheon Hospital 외 13곳 | 2026-01-01 – 2028-12 |
| [NCT02633774](https://clinicaltrials.gov/study/NCT02633774) | Comparison of Brain Perfusion in Rhythm Control and Rate Control of Persistent Atrial Fibrillation | N/A | Unknown | 200 | Severance Cardiovascular Hospital, Yonsei University Health System | 2015-11 – 2020-11 |
| [NCT01991119](https://clinicaltrials.gov/study/NCT01991119) | Efficacy of Propafenone Versus Dronedarone for the Maintenance of Sinus Rhythm in Patients With Atrial Fibrillation | N/A | Completed | 98 | Cardiac and Vascular Center | 2011-05 – 2013-10 |
| [NCT03561935](https://clinicaltrials.gov/study/NCT03561935) | Beta-blocker vs. Ic Antiarrhythmic Drug for PVC | N/A | Withdrawn | 0 | Seoul St Mary's Hospital | 2015-06 – 2019-11-01 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 4건이 확인되었고 그중 4건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-propafenone_hydrochloride-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201310293 | 프로페논정300mg(프로파페논염산염) | 흰색 원형의 필름코팅정 | (주)하원제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201310293/EE) | 유효 |
| 201310300 | 프로페논정(프로파페논염산염) | 흰색의 원형 필름코팅정 | (주)하원제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201310300/EE) | 유효 |
| 201400277 | 리트모놈SR서방캡슐425밀리그램(프로파페논염산염) | 흰색 내지 거의 흰색의 양면이 볼록한 원형의 서방형 마이크로정제를 포함하… | 한국애보트(유) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201400277/EE) | 유효 |
| 201400278 | 리트모놈SR서방캡슐225밀리그램(프로파페논염산염) | 흰색 내지 거의 흰색의 양면이 볼록한 원형의 서방형 마이크로정제를 포함하… | 한국애보트(유) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201400278/EE) | 유효 |
| 201400279 | 리트모놈SR서방캡슐325밀리그램(프로파페논염산염) | 흰색 내지 거의 흰색의 양면이 볼록한 원형의 서방형 마이크로정제를 포함하… | 한국애보트(유) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201400279/EE) | 유효 |

위 표는 허가 7건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-propafenone_hydrochloride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Propafenone Hydrochloride의 자료에는 허가 7건이 있고, 그중 5건이 유효하며 2건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M222902]프로파페논염산염 | 5 |
| 업체 | 한국애보트(유) | 3 |
| 업체 | (주)하원제약 | 2 |
| 제형 구성 | 단일제 | 5 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 5건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-propafenone_hydrochloride-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요. 다만 위 문헌에서 조증 유발 증례와 다른 약물(venlafaxine)과의 상호작용에 의한 정신병 증례가 보고되어, 정신과적 이상반응에 유의해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
직접적으로 이 질환을 치료 대상으로 연구한 임상시험이나 문헌이 없고, 확보된 보고는 오히려 조증 유발과 같은 해로움을 시사합니다. 근거 수준은 L5이며, 높은 예측 점수만으로는 진행 근거가 부족합니다.

**진행하려면 필요한 것:**
- 허가사항의 경고·금기 및 상호작용 정보 확보(허가 문서 PDF 분석)
- 작용 기전(MOA) 자료 확보와 기전적 연관성 분석
- 조증에 대한 치료 효과를 직접 평가한 전임상 또는 임상 자료
- 정신과적 이상반응 신호에 대한 추가 안전성 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: propafenone hydrochloride prescribing information, Northstar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2ecd6452-ccc3-493f-9a4a-69f0fbf67a42) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 5건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 4건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

