---
layout: default
title: Ticagrelor
parent: 모델 예측만 (L5)
nav_order: 736
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-25
description: "Ticagrelor: 예측 신규 적응증 두개내 동맥경화증 (Intracranial Arteriosclerosis) (근거 수준 L5). 기존 적응증: 1. 다음의 성인 환자에서 아스피린과 병용하여, 혈전성 심혈관 사건 (심혈관 이상으로 인한 사망…"
monitor_inn: "TICAGRELOR"
predicted_indications: ["intracranial arteriosclerosis", "Monckeberg arteriosclerosis", "priapism", "ischemic disease", "May-Thurner syndrome", "livedo reticularis", "vascular ectasia", "angiodysplasia", "fibrocartilaginous embolism"]
---

# Ticagrelor
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **9** 건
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

## Ticagrelor: 급성 관상동맥증후군에서 두개내 동맥경화증으로
{: .text-alpha }

## 한 문장 요약

Ticagrelor는 혈소판 P2Y12 수용체를 가역적으로 차단하는 항혈소판제로, 원래 급성 관상동맥증후군 등 심혈관 허혈성 질환에 사용되었습니다.
TxGNN 모델은 **두개내 동맥경화증(Intracranial Arteriosclerosis)**에 효과가 있을 수 있다고 예측하며, 현재 **2건의 임상시험**과 **2편의 문헌**이 이 방향과 관련되어 있습니다.
다만 핵심 Phase 3 시험은 아직 결과가 없어, 직접적으로 효과를 입증한 근거는 부족합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 다음의 성인 환자에서 아스피린과 병용하여, 혈전성 심혈관 사건 (심혈관 이상으로 인한 사망, 심근경색,뇌졸중)의 발생률 감소 - 급성관상동맥증후군 - 심근경색의 병력(최소 1년 이상 이전에 발생)이 있는 혈전성 심혈관 사건의 발생 위험이 높은 환자 2. 다음의 혈전성 심혈관… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201801019/EE)) |
| 예측 신규 적응증 | 두개내 동맥경화증 (Intracranial Arteriosclerosis) |
| TxGNN 예측 점수 | 0.9997 |
| 근거 수준 | L5 (완료된 RCT가 없고, 관찰 연구와 진행 중인 Phase 3 시험만 있음) |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 18건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

Ticagrelor는 ADP가 매개하는 혈소판 활성화와 응집을 억제하는 가역적 P2Y12 수용체 길항제입니다. 상세한 작용 기전 데이터는 따로 확보하지 못했습니다. 위 내용은 약물의 알려진 약리 특성에 근거한 설명입니다.

두개내 동맥경화성 협착은 혈전성·색전성 뇌졸중의 위험을 동반합니다. 관상동맥질환과 마찬가지로 죽상경화 병변 위의 혈소판 의존적 혈전 형성이 재발 허혈 사건의 주요 원인입니다. 따라서 P2Y12 억제로 재발 허혈성 사건을 줄일 수 있다는 기전적 근거는 타당합니다.

다만 이 방향의 근거는 아직 제한적입니다. 진행 중인 Phase 3 시험(CAPTIVA), 소규모 유전자형 기반 P2Y12 억제제 선택 연구, 신경중재 시술에서의 용량 관련 문헌이 전부입니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT05047172](https://clinicaltrials.gov/study/NCT05047172) | Phase 3 | 진행 중 (모집 종료) | 1,683 | 두개내 혈관 죽상협착에서 rivaroxaban, ticagrelor 또는 병용이 clopidogrel보다 1년 내 허혈성 뇌졸중·뇌출혈·혈관성 사망을 더 줄이는지 평가 (CAPTIVA, 완료 예정 2027-01, 결과 미공개) |
| [NCT06714526](https://clinicaltrials.gov/study/NCT06714526) | 해당 없음 | 모집 중 | 100 | 증상성 두개내 죽상경화증에서 유전자형 기반 P2Y12 억제제 선택과 clopidogrel 표준 요법 비교 (파일럿 연구) |

CAPTIVA는 ticagrelor 단독 비교 시험이 아니므로, 질환과의 관련성은 직접적이지만 ticagrelor 효능에 대해서는 간접적인 근거입니다. 결과가 나오기 전까지는 L1 근거로 인정할 수 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [39658130](https://pubmed.ncbi.nlm.nih.gov/39658130/) | 2025 | 코호트 연구 | J Neurointerv Surg | 두개내 스텐트 시술에서 ticagrelor 60 mg 하루 2회 + 아스피린 81 mg 병용을 표준 아스피린 + clopidogrel 요법과 비교한 경험 보고 |
| [39862061](https://pubmed.ncbi.nlm.nih.gov/39862061/) | 2025 | 시험 설계 논문 | Int J Stroke | 증상성 두개내 동맥 협착에서 clopidogrel + 아스피린보다 우수한 이중 항혈전 조합을 찾는 CAPTIVA 시험의 설계와 초기 진행 상황 |

<!-- review:begin kr-lt-20261225-ticagrelor-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Ticagrelor을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01742117](https://clinicaltrials.gov/study/NCT01742117) | Tailored Antiplatelet Therapy Following PCI | Phase 4 | Completed | 5276 | Konyang University College of Medicine · Chonnam National University Hospital · Ajou University Hospital 외 1곳 | 2013-05 – 2020-10-31 |
| [NCT02494895](https://clinicaltrials.gov/study/NCT02494895) | Ticagrelor Monotherapy After 3 Months in the Patients Treated With New Generation Sirolimus Stent for Acute Coronary Syndrome (TICO Study) | Phase 4 | Unknown | 3056 | Division of Cardiology, Department of Internal Medicine, Yonsei University College of Medicine | 2015-08-01 – 2023-05 |
| [NCT02018055](https://clinicaltrials.gov/study/NCT02018055) | TicAgrelor Versus CLOpidogrel in Stabilized Patients With Acute Myocardial Infarction: TALOS-AMI | Phase 4 | Completed | 2590 | Seoul St.Mary's Hospital | 2014-02-14 – 2021-01-21 |
| [NCT04570345](https://clinicaltrials.gov/study/NCT04570345) | 3 Months Versus 12 Months Dual Antiplatelet Therapy After Drug-eluting Stent Implantation in STEMI | Phase 4 | Unknown | 1002 | Department of Internal Medicine,Dong-A University College of Medicine | 2021-01-01 – 2022-08 |
| [NCT02094963](https://clinicaltrials.gov/study/NCT02094963) | Safety and Efficacy of Ticagrelor Versus Clopidogrel in Asian/KOREAn Patients With Acute Coronary Syndromes Intended for Invasive Management | Phase 4 | Completed | 800 | Asan Medical Center · Keimyung University Dongsan Medical Center · Chungnam National University Hospital 외 7곳 | 2014-07-05 – 2018-11-01 |
| [NCT04734353](https://clinicaltrials.gov/study/NCT04734353) | Prasugrel 5 mg vs. Ticagrelor 60 mg in CHIP (E5TION) | Phase 4 | Unknown | 492 | Gyeongsang National University Changwon Hospital · Gyeongsang National University Hospita · Pusan National University Yangsan Hospital 외 5곳 | 2020-01-15 – 2022-06-15 |
| [NCT02224534](https://clinicaltrials.gov/study/NCT02224534) | Ticagrelor Versus Clopidogrel in Left Ventricular Remodeling After ST-segment Elevation Myocardial Infarction | Phase 4 | Unknown | 326 | Chonnam National University Hospital · Seoul National University Bundang Hospital · Changwon Samsung Medical Center 외 7곳 | 2014-10 – 2017-12 |
| [NCT05166538](https://clinicaltrials.gov/study/NCT05166538) | Dual Antiplatelet Therapy in Patients With Clopidogrel Resistance Following Off-Pump Coronary Artery Bypass | Phase 4 | Unknown | 204 | Severance Hospital, Yonsei University Health System | 2022-02-01 – 2023-12 |
| [NCT02037412](https://clinicaltrials.gov/study/NCT02037412) | Impact of Ticagrelor on the Endothelial Healing Following Drug-eluting Stent Implantation in the Patients With Acute Coronary Syndrome | Phase 4 | Terminated | 148 | Division of Cardiology, Yonsei Cardiovascular Hospital, Yonsei University College of Medicine | 2014-01 – 2016-09-30 |
| [NCT05210595](https://clinicaltrials.gov/study/NCT05210595) | Optimal Dosage of Ticagrelor in Korean Patients With AMI | Phase 4 | Unknown | 120 | DongA University Hospital | 2022-01-01 – 2023-12-31 |
| [NCT02026219](https://clinicaltrials.gov/study/NCT02026219) | Comparison of Clopidogrel and Ticagrelor on Microvascular Dysfunction in ST-Segment Elevation Myocardial Infarction | Phase 4 | Completed | 76 | Inha University Hospital | 2013-10 – 2014-12 |
| [NCT02487732](https://clinicaltrials.gov/study/NCT02487732) | Comparison of Ticagrelor vs. Prasugrel on Inflammation, Arterial Stiffness, Endothelial Function, and Circulating Endothelial Progenitor Cells in Diab… | Phase 4 | Completed | 60 | Korea University Anam Hospital | 2015-07 – 2017-01 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 40건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-ticagrelor-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201104578 | 브릴린타정90밀리그램(티카그렐러) | 노란색의 양면이 볼록한 원형의 필름코팅정 | 한국아스트라제네카(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201104578/EE) | 유효 |
| 201604907 | 브릴린타정60밀리그램(티카그렐러) | 분홍색의 양면이 볼록한 원형의 필름코팅정 | 한국아스트라제네카(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201604907/EE) | 유효 |
| 201801019 | 휴티카정60밀리그램(티카그렐러) | 분홍색의 양면이 볼록한 원형의 필름코팅정 | (주)휴온스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201801019/EE) | 유효 |
| 201901334 | 티카렉스정60밀리그램(티카그렐러) | 분홍색의 양면이 볼록한 원형의 필름코팅정 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201901334/EE) | 유효 |
| 201800904 | 브릴러정90밀리그램(티카그렐러) | 노란색의 양면이 볼록한 원형의 필름코팅정 | 국제약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201800904/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

허가 제품은 모두 60 mg과 90 mg 필름코팅정입니다(허가 건수와 상태는 빠른 개요와 위 표 참조). 이 중에는 수출용 허가도 있습니다.

<!-- review:begin kr-lic-20261124c-ticagrelor-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “전체 20건은 모두 단일제이며 60 mg과 90 mg 필름코팅정입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 이 자료에는 허가의 일부만 수록되어 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-ticagrelor-1 -->

<!-- review:begin kr-lic-20261125c-ticagrelor-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “이 중 2건은 수출용입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-25 데이터) 기준으로 수정했습니다: 이 페이지의 자료는 허가의 일부만 수록하고 있어(빠른 개요에 「최소 …건」으로 표시), 본문에 쓴 건수가 전체 건수가 아닙니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125c-ticagrelor-1 -->

<!-- review:begin kr-lf-20261225-ticagrelor-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Ticagrelor의 자료에는 허가 20건이 있고, 그중 18건이 유효하며 2건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M252586]티카그렐러 | 14 |
| 주성분 (MFDS 원문) | [M252585]티카그렐러 | 4 |
| 업체 | (주)휴온스 | 2 |
| 업체 | 한국코러스(주) | 2 |
| 업체 | 주식회사제뉴원사이언스 | 2 |
| 업체 | 국제약품(주) | 2 |
| 업체 | (주)종근당 | 2 |
| 업체 | 그 밖에 4종 | 8 |
| 제형 구성 | 단일제 | 18 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 18건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-ticagrelor-1 -->

## 안전성 고려사항

- **지식그래프 기반 금기 질환** (허가사항 본문이 아닌 약물-질환 관계 데이터): 간부전, 간질환, 담낭질환, 두개내 출혈. 두개내 출혈은 뇌혈관 질환 환자에게 특히 중요한 고려사항입니다.
- **약물 상호작용** (총 100건 확인, 일부만 기재):
  - **주요(Major)**: Clarithromycin
  - **중등도(Moderate)**: Acetylsalicylic acid, Morphine, Aprepitant, Dexamethasone, Budesonide, Simvastatin, Miconazole, Saxagliptin 등
  - **경미(Minor)**: Naloxegol, Prucalopride

허가사항의 경고 및 금기 본문은 허가증 PDF에서 직접 확인해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
기전상 타당하고 대규모 Phase 3 시험(CAPTIVA)이 진행 중이지만 결과가 아직 없고, 현재 근거는 소규모 관찰 연구와 설계 논문 수준입니다. 두개내 출혈이 지식그래프상 금기 질환으로 나타나는 점도 뇌혈관 질환 적용 시 신중한 평가가 필요합니다.

**진행하려면 필요한 것:**
- CAPTIVA 시험의 결과 공개 (완료 예정 2027년 1월)와 ticagrelor 투여군의 유효성·출혈 결과 확인
- 허가증 PDF에서 경고 및 금기 사항을 확인하고 두개내 출혈 위험 평가
- 상세 작용 기전 데이터 보완
- 두개내 동맥경화증 환자 대상 ticagrelor 용량과 병용 요법(아스피린 등)의 출혈 위험 평가

참고로 허혈성 질환 전반의 대규모 RCT 근거는 이미 기존 적응증(관상동맥질환)과 대부분 겹치므로 신규 재창출 신호로 보기는 어렵습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 단일·복합 표기: “전체 20건은 모두 단일제이며 60 mg과 90 mg 필름코팅정입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-25 | 허가 건수: “이 중 2건은 수출용입니다.” → 건수를 쓰지 않도록 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 18건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

