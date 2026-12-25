---
layout: default
title: Adenosine
parent: 모델 예측만 (L5)
nav_order: 27
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Adenosine: 예측 신규 적응증 각차단 (obsolete bundle branch block) (근거 수준 L5). 기존 적응증: (주사제) 2, 4, 8 mL 1. Wolff-Parkinson-White(WPW) 증후군을 포함한…"
monitor_inn: "ADENOSINE"
predicted_indications: ["obsolete bundle branch block"]
---

# Adenosine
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

## Adenosine: 기존 허가 적응증에서 각차단(구 분류 용어)으로
{: .text-alpha }

## 한 문장 요약

Adenosine은 국내에서 주사제로 허가되어 시판 중인 약물입니다(복합제를 포함한 허가 건수와 상태는 빠른 개요 참조). 다만 이번 보고서에 사용한 데이터에는 허가 적응증이 본문 없이 허가 문서 링크로만 들어 있어, 기존 적응증의 구체적 내용은 확인하지 못했습니다.
TxGNN 모델은 **각차단(Bundle Branch Block, 현재는 폐기된 용어로 분류됨)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 **임상시험은 0건, 문헌도 0건**입니다. 따라서 모델 예측만 있는 단계입니다.

<!-- review:begin kr-lic-20261124b-adenosine-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “Adenosine은 국내에서 주사제로 4건이 허가되어 시판 중인 약물입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 허가 건수가 자료와 맞지 않아, 건수를 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124b-adenosine-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | (주사제) 2, 4, 8 mL 1. Wolff-Parkinson-White(WPW) 증후군을 포함한 발작심실상성빈맥의 정상적인 동율동으로의 신속 한 전환 2. 심전도로 진단되지 않은 복합형 심실상성빈맥의 진단보조 (주사제) 10, 30 mL 심근 신티그래피시, 운동이 불가능하거나… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199701930/EE)) |
| 예측 신규 적응증 | 각차단 (obsolete bundle branch block) |
| TxGNN 예측 점수 | 0.9994 |
| 근거 수준 | L5 (모델 예측만 있음) |
| 한국 시판 현황 | 시판 중 (유효 허가 5건 / 전체 6건) |
| 허가증 수 | 6건 (유효 5건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 DrugBank 기반의 상세한 작용 기전 데이터는 수집되지 않았습니다. 아래 내용은 Adenosine의 알려진 약리 특성에 근거한 해석입니다. Adenosine은 방실결절과 심방 조직의 A1 수용체에 작용합니다. 칼륨 유출을 늘리고 칼슘 유입을 줄여 전도를 늦추는 방식입니다. 이 점수는 TxGNN 모델(딥러닝)에서 나온 것이며, 모델이 관련 질환 사이에서 학습한 유사성을 반영할 수 있으나 생물학적 근거는 아닙니다.

그러나 이 예측의 타당성은 낮다고 판단합니다.

- 해당 질환명은 폐기된(obsolete) 용어여서 매핑 자체가 불확실할 수 있습니다.
- 각차단은 심실 내 전도 장애입니다. 방실결절 전도를 늦추는 Adenosine의 작용이 치료적 이점으로 이어진다고 볼 근거가 분명하지 않습니다.
- Adenosine은 전도 이상을 드러내기 위한 진단 목적으로 쓰일 수는 있으나, 이는 치료 적응증이 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-adenosine-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Adenosine을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01331902](https://clinicaltrials.gov/study/NCT01331902) | Comparison of Hyperemic Efficacy Between Nicorandil and Adenosine for Fractional Flow Reserve (FFR) Measurement | Phase 4 | Unknown | 200 | Cardiovascular Center, Seoul National University Hospital | 2011-03 – 2011-09 |
| [NCT01680081](https://clinicaltrials.gov/study/NCT01680081) | Adenosine-induced Stress Dynamic Myocardial Perfusion Imaging With Dual-source CT | Phase 4 | Terminated | 51 | Severance hospital | 2012-01-30 – 2016-07-11 |
| [NCT01918111](https://clinicaltrials.gov/study/NCT01918111) | Effects of REnal Denervation for Resistant Hypertension on Exercise Diastolic Function and Regression of Atherosclerosis and the Evaluation of NEW Met… | Phase 4 | Terminated | 16 | Severance hospital | 2013-08 – 2016-05-27 |
| [NCT01932112](https://clinicaltrials.gov/study/NCT01932112) | Adenosine Effect on Persistent Pulmonary Vein Isolation Line Evaluation (APPLE Trial) | Phase 3 | Completed | 378 | Seoul st Mary's Hospital | 2012-11 – 2015-05 |
| [NCT03236311](https://clinicaltrials.gov/study/NCT03236311) | A Dose Titration Study to Assess the Effects of SAR407899 in Patients With MVA and/or Persistent Stable Angina Despite Angiographically Successful PCI | Phase 2 | Terminated | 10 | Investigational Site Number 4100002 | 2017-10-12 – 2018-07-23 |
| [NCT04401657](https://clinicaltrials.gov/study/NCT04401657) | FFR and Inducible Myocardial Ischemia During Adenosine Stress Testing | N/A | Unknown | 150 | Asan Medical Center | 2020-05-08 – 2022-03-31 |
| [NCT03235700](https://clinicaltrials.gov/study/NCT03235700) | Hyperemic Efficacy of IV Adenosine in HFrEF | N/A | Unknown | 125 | Sejong general hospital, 91-121 Sosa 2-Dong, Sosa-Gu | 2017-03-01 – 2020-02-28 |
| [NCT04822649](https://clinicaltrials.gov/study/NCT04822649) | Exercise Capacity According to Coronary Microvascular Dysfunction and Body Composition | N/A | Recruiting | 100 | Korea University Anam Hospital | 2021-04-15 – 2025-12-31 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 8건이 확인되었고 그중 8건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-adenosine-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199701930 | 데노신주사(아데노신) | 무색의 투명한 용액이 든 무색의 바이알 | (주)비씨월드제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199701930/EE) | 유효 |
| 201308667 | 동구아데노신주90mg(수출용) | 무색의 투명한 용액이 든 무색의 바이알 | (주)동구바이오제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201308667/EE) | 유효 |
| 200707725 | 데노신주사2mL(아데노신)(앰플)(수출용) | 무색 앰플에 든 무색 투명한 주사액 | (주)비씨월드제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200707725/EE) | 유효 |
| 200603927 | 아데노코주사(아데노신) | 무색의 투명한 용액이 든 무색의 바이알 | (주)사노피-아벤티스코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200603927/EE) | 유효 |

위 표는 허가 6건 중 4건입니다.

<!-- licenses:end -->

제조사는 (주)비씨월드제약, (주)동구바이오제약, (주)사노피-아벤티스코리아입니다. 4건 중 2건은 수출용 허가입니다.

<!-- review:begin kr-lf-20261225-adenosine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Adenosine의 자료에는 허가 6건이 있고, 그중 5건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M050911]아데노신 | 4 |
| 주성분 (MFDS 원문) | [M204304]피리독신염산염\|[M081378]오로트산카르니틴\|[M096429]시아노코발라민\|[M246203]DL-카르니틴염산염\|[M050911]아데노신\|[M081379]항독성간장엑스 | 1 |
| 업체 | (주)비씨월드제약 | 2 |
| 업체 | (주)동구바이오제약 | 1 |
| 업체 | (주)사노피-아벤티스코리아 | 1 |
| 업체 | 대한뉴팜(주) | 1 |
| 제형 구성 | 단일제 | 4 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 5건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-adenosine-1 -->

## 안전성 고려사항

허가사항의 경고·금기 본문은 이번에 확보하지 못했으므로 허가 문서에서 직접 확인해야 합니다.

- **약물 상호작용**: 총 100건이 조회되었고, 그중 일부를 아래에 정리했습니다.
  - **주요(Major)**: Cisapride, Dolasetron, Papaverine
  - **중등도(Moderate)**: Famotidine, Clarithromycin, Granisetron, Levofloxacin, Ondansetron, Palonosetron
  - 그 외 Pantoprazole, Morphine, Metformin, Omeprazole, Epinephrine 등은 위험 등급이 불명입니다.
- **지식 그래프상 금기 관련 질환** (허가 문서 기재가 아니라 TxGNN 지식 그래프 기반):
  - 호흡기: 만성폐쇄성폐질환, 천식, 폐기종, 호흡부전
  - 심장 전도·판막: 방실차단, 洞기능부전증후군, 대동맥판 협착, 승모판 협착, 폐동맥판 폐쇄부전
  - 기타 심혈관·자율신경: 급성 관상동맥증후군, 관상동맥질환, 심낭염, 저혈압성 질환, 자율신경계 질환, 호너 증후군

특히 방실차단과 洞기능부전증후군이 금기 관련 질환으로 올라 있다는 점은 전도 장애를 대상으로 한 재창출에 불리한 신호입니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
최상위 예측인 각차단은 임상시험과 문헌이 모두 없는 모델 예측(L5)일 뿐입니다. 폐기된 질환 용어이고 기전상 치료적 근거도 약해, 재창출 후보로 진행하기 어렵습니다.

**참고: 예측 2위 (카테콜라민성 다형성 심실빈맥, CPVT)**
점수는 0.9994이며, 근거 수준은 L4로 상대적으로 높습니다. 문헌 10편이 확인되었으나 대부분 기전 연구 또는 일반 리뷰이고, 임상시험은 없습니다.
- 직접적인 임상 신호는 CPVT 환자에서 아데노신 삼인산(ATP)이 양방향 심실빈맥을 종료시킨 증례 보고 1건(PMID [18313614](https://pubmed.ncbi.nlm.nih.gov/18313614/))뿐입니다.
- 이는 급성 종료 관찰일 뿐이며, 만성 예방 효과나 표준 치료(베타차단제, flecainide, ICD, 교감신경 차단술) 대비 이점을 보여주지는 않습니다.
- 2025년 유럽 부정맥학회 합의문(PMID [40165484](https://pubmed.ncbi.nlm.nih.gov/40165484/))은 약물 유발검사의 진단적 역할을 다루며, 치료 근거는 아닙니다.

**진행하려면 필요한 것:**
- 4건의 허가 문서에서 기존 적응증, 경고, 금기 본문 확인
- DrugBank에서 상세 작용 기전 데이터 확보
- 각차단 대신 CPVT 등 근거가 더 있는 후보를 우선 검토하고, 급성 종료 목적의 임상 근거를 체계적으로 검토
- 전도 장애 관련 금기(방실차단, 洞기능부전증후군 등)를 고려한 안전성 평가
- Cisapride, Dolasetron, Papaverine 등 주요 상호작용 약물에 대한 병용 주의 계획

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 허가 건수: “Adenosine은 국내에서 주사제로 4건이 허가되어 시판 중인 약물입니다.” → 자료 기준으로 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 5건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 8건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

