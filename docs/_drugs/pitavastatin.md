---
layout: default
title: Pitavastatin
parent: 모델 예측만 (L5)
nav_order: 607
drugbank_id: DB08860
evidence_level: L5
indication_count: 4
monitor_inn: "Pitavastatin"
predicted_indications: ["cholesterol-ester transfer protein deficiency", "HIV infectious disease", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "feline acquired immunodeficiency syndrome"]
last_modified_at: 2026-11-24
description: "Pitavastatin: 예측 신규 적응증 콜레스테롤 에스테르 전달 단백질 결핍증 (근거 수준 L5). 기존 적응증: 원발성 고콜레스테롤혈증(이형접합 가족형 및 비가족형, Fredrickson type lla) 및 혼합형…"
---

# Pitavastatin
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **4** 건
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

## Pitavastatin: 기존 허가 적응증에서 CETP 결핍증으로
{: .text-alpha }

## 한 문장 요약

Pitavastatin은 한국에서 다수의 허가증이 확인되는 스타틴 계열 약물입니다. 다만 이번 보고서용으로 모은 데이터에는 허가 적응증 본문이 없고 문서 링크만 있어, 기존 적응증은 확인하지 못했습니다. TxGNN 모델은 **CETP 결핍증(cholesterol-ester transfer protein deficiency)**에 효과가 있을 것으로 예측했습니다. 그러나 이 질환을 직접 다룬 **임상시험은 0건, 문헌도 0건**이라 근거는 모델 예측뿐입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 원발성 고콜레스테롤혈증(이형접합 가족형 및 비가족형, Fredrickson type lla) 및 혼합형 이상지질혈증 환자 (Fredrickson type llb)의 상승된 총 콜레스테롤, LDL-콜레스테롤, 아포-B 단백 및 트리글리세라이드치를 감소시키고 HDL-콜레스테롤을 증가시키는… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201500067/EE)) |
| 예측 신규 적응증 | 콜레스테롤 에스테르 전달 단백질 결핍증 |
| TxGNN 예측 점수 | 0.9998 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Pitavastatin 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “피타바스타틴은 콜레스테롤 생합성 경로의 속도 제한 단계인 HMG-CoA에서 메발론산으로의 전환을 촉매하는 효소인 3-하이드록시-3-메틸글루타릴-조효소 A(HMG-CoA) 환원효소의 억제제이다. 그 결과, LDL 수용체의 발현과 그에 따른 혈액에서 간으로의 LDL 흡수가 촉진되고, 이어서 혈장 TC가 감소한다.” 영어 원문: "Pitavastatin is an inhibitor of 3-hydroxy-3-methylglutaryl-coenzyme A (HMG-CoA) reductase, the enzyme that catalyzes the conversion of HMG-CoA to mevalonate, a rate-limiting step in the biosynthetic pathway for cholesterol. As a result, the expression of LDL-receptors followed by the uptake of LDL from blood to liver is accelerated and then the plasma TC decreases." ([DailyMed: Livalo (pitavastatin calcium) prescribing information, Kowa Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44dcbf97-99ec-427c-ba50-207e0069d6d2), 버전 2026-03-31; 확인일 2026-11-19). 일반적으로 Pitavastatin은 HMG-CoA 환원효소를 억제해 LDL 콜레스테롤을 낮추는 스타틴으로 알려져 있습니다. 이 예측은 지질 대사 경로 수준에서만 연결됩니다.

그러나 CETP 결핍증은 HDL 콜레스테롤이 크게 높아지는 유전 질환입니다. 많은 경우 양성이거나 오히려 동맥경화를 억제하는 지질 표현형이어서, 스타틴 치료가 필요한 질환으로 인정되지 않습니다. 0.9998이라는 높은 점수는 실제 치료 필요성보다 지질 경로상 네트워크 근접성을 반영한 것으로 보입니다. 따라서 기전상 타당성은 낮고 임상적 의미도 불분명합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-pitavastatin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Pitavastatin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT06722521](https://clinicaltrials.gov/study/NCT06722521) | GUIDE-CAC: Statin-Ezetimibe Without Aspirin vs. Statin Monotherapy With Aspirin in High Coronary Calcification | Phase 4 | Recruiting | 7435 | Asan Medical Center | 2025-07-09 – 2032-10-31 |
| [NCT02545231](https://clinicaltrials.gov/study/NCT02545231) | Effect of Low-dose vs. High-dose Pitavastatin on In-stent Restenosis | Phase 4 | Completed | 1000 | Korea University Anam Hospital | 2013-02 – 2020-08 |
| [NCT02940366](https://clinicaltrials.gov/study/NCT02940366) | Effect of High-dose Pitavastatin on Glucose Control in Patients With Metabolic Syndrome | Phase 4 | Unknown | 500 | Seoul National University Hospital | 2016-12-01 – 2019-11-30 |
| [NCT01871792](https://clinicaltrials.gov/study/NCT01871792) | Preventive Effect of Pitavastatin on Contrast-Induced Nephropathy in Patients With Renal Dysfunction | Phase 4 | Unknown | 404 | Gachon University Gil Hospital | 2013-06 – 2014-02 |
| [NCT02056847](https://clinicaltrials.gov/study/NCT02056847) | to Evaluate the Safety and Efficacy of Pitavastatin in Patients With IFG and Hyperlipidemia | Phase 4 | Completed | 313 | JW pharmaceutical | 2013-09 – 2017-05 |
| [NCT00640276](https://clinicaltrials.gov/study/NCT00640276) | Safety and Efficacy Study of Pitavastatin in Patient With a Metabolic Syndrome | Phase 4 | Completed | 187 | Seoul National University Bundang Hospital · Hanyang Univ. Guri Hospital | 2008-04 – 2011-06 |
| [NCT01502904](https://clinicaltrials.gov/study/NCT01502904) | Neointimal Coverage After Implantation of Biolimus Eluting Stent With Biodegradable Polymer: Optical Coherence Tomographic Assessment According to the… | Phase 4 | Completed | 120 | Severance Hospital | 2010-07 – 2015-06 |
| [NCT07442630](https://clinicaltrials.gov/study/NCT07442630) | Long-term Comparison of Pitavastatin/Ezetimibe and Pitavastatin in Patients With Hypercholesterolemia and Elevated Triglycerides | Phase 4 | Active Not Recruiting | 88 | The Catholic University of Korea, Yeouido St. Mary's Hospital | 2023-08-21 – 2026-11-30 |
| [NCT02144922](https://clinicaltrials.gov/study/NCT02144922) | Effect of Pitavastatin on Coronary Flow Reserve in Hypertensive Patients | Phase 4 | Completed | 85 | Asan Medical Center | 2014-05 – 2016-10 |
| [NCT00701285](https://clinicaltrials.gov/study/NCT00701285) | South Korean Pitavastatin Heart Failure Study | Phase 4 | Completed | 70 | SEOUL St. Mary's Hospital | 2008-07 – 2014-05 |
| [NCT06359353](https://clinicaltrials.gov/study/NCT06359353) | Effect of Pitavastatin on Bone | Phase 4 | Completed | 70 | Seoul National University Bundang Hospital | 2019-04-08 – 2023-12-19 |
| [NCT02863185](https://clinicaltrials.gov/study/NCT02863185) | Effect of Pitavastatin on Erythrocyte Membrane Fatty Acid Contents in Patients With Chronic Kidney Disease | Phase 4 | Completed | 45 | Won Suk An · Dong-A University | 2016-05-01 – 2020-12-31 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 21건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-pitavastatin-1 -->

## 한국 시판 정보

대표 허가 5건입니다. 허가증 목록에는 복합제(Pitavastatin+Fenofibrate 등)와 수출용 제품도 포함되어 있으며, 복합제 허가는 단일 성분 약물의 허가 설명에 사용하지 않았습니다.

<!-- review:begin kr-lic-20261124c-pitavastatin-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “단일 성분 제품 중 대표 5건입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목에는 단일 성분 제제와 복합 성분 제제가 함께 있습니다. 이 자료에는 허가의 일부만 수록되어 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-pitavastatin-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201500067 | 피타바스정4밀리그램(피타바스타틴칼슘) | 할선이 추가된 흰색의 원형 필름코팅정 | 초당약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201500067/EE) | 유효 |
| 201208724 | 피타듀스정2밀리그램(피타바스타틴칼슘) | 연한 분홍색의 원형 필름코팅정 | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201208724/EE) | 유효 |
| 201310714 | 피타듀스정4밀리그램(피타바스타틴칼슘) | 담황색의 원형 필름코팅정 | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201310714/EE) | 유효 |
| 202201915 | 로바로우정4밀리그램(피타바스타틴칼슘) | 중앙에 선이 있는 담황색의 원형필름코팅정 | 한국휴텍스제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202201915/EE) | 유효 |
| 201701318 | 피타스틴정2밀리그램(피타바스타틴칼슘) | 분할선이 있는 매우 엷은 황적색의 원형 필름코팅정 | 알리코제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201701318/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 참고: 다른 예측 적응증

1순위(CETP 결핍증) 외의 예측 중 근거가 있는 것은 아래 한 건입니다.

| 예측 적응증 | TxGNN 점수 | 근거 |
|-----------|-----------|------|
| HIV 감염 환자의 심혈관 질환 예방 | 0.9997 | 대규모 REPRIEVE 3상 RCT(NEJM 2023)에서 주요 심혈관 사건(MACE) 감소가 보고되었고, 후속 하위 분석과 리뷰가 다수 있습니다. |

- 이 건은 HIV 감염 자체의 치료가 아니라 HIV 환자의 심혈관 질환 예방입니다. 적응증 정의를 이렇게 구분해야 합니다.
- 이번에 확인된 임상시험 목록(NCT06317051)은 REPRIEVE가 아닌 다른 시험이라 직접 근거로 보기 어렵습니다.
- 이 건은 별도의 평가 대상으로 다루는 것이 적절합니다. 나머지 두 예측(희귀 신경발달 장애, 고양이 면역결핍증)은 근거가 없습니다. 이 점수는 TxGNN 모델(딥러닝)에서 나온 것으로, 모델이 관련 질환 간에 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아니며, 인간 대상 재창출과 관련성이 낮습니다.

<!-- review:begin kr-lf-20261225-pitavastatin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Pitavastatin의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M102119]피타바스타틴칼슘 | 12 |
| 주성분 (MFDS 원문) | [M102119]피타바스타틴칼슘\|[M269323]페노피브레이트과립 | 3 |
| 주성분 (MFDS 원문) | [M102119]피타바스타틴칼슘\|[M256159]페노피브레이트콜린 | 2 |
| 주성분 (MFDS 원문) | [M102119]피타바스타틴칼슘\|[M275387]페노피브레이트 과립 | 2 |
| 주성분 (MFDS 원문) | [M102119]피타바스타틴칼슘\|[M097492]에제티미브 | 1 |
| 업체 | 한림제약(주) | 3 |
| 업체 | 환인제약(주) | 2 |
| 업체 | 알리코제약(주) | 2 |
| 업체 | 초당약품공업(주) | 1 |
| 업체 | 대원제약(주) | 1 |
| 업체 | 그 밖에 11종 | 11 |
| 제형 구성 | 단일제 | 12 |
| 제형 구성 | 복합제 | 8 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-pitavastatin-1 -->

## 안전성 고려사항

- **약물 상호작용**: 데이터상 총 86건이 확인되었고, 목록에 제시된 20건 중 **Major** 등급은 Erythromycin입니다.
  - Moderate 등급에는 Rosuvastatin, Simvastatin(다른 스타틴), Metronidazole, Cobicistat, Eltrombopag, Chloroquine 등이 있습니다.
  - Warfarin과 Dicoumarol은 Minor 등급입니다.
  - 나머지 상호작용은 전체 목록에서 확인이 필요합니다.

경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
CETP 결핍증은 임상시험과 문헌이 모두 없고 모델 예측만 있어 근거 수준이 L5입니다. 이 질환은 스타틴 치료가 필요한 질환으로 인정되지 않으므로 지금 진행할 근거가 없습니다.

**진행하려면 필요한 것:**
- 한국 허가증 적응증 본문과 경고·금기 정보 (허가사항 PDF 확보)
- 작용 기전 데이터 (DrugBank 등)
- CETP 결핍증에서 스타틴의 임상적 필요성을 뒷받침하는 연구 (현재는 없음)
- 시판 상태와 취소 여부 확인
- 근거가 있는 HIV 환자 심혈관 예방 적응증은 별도 평가로 진행 (항레트로바이러스제와의 약물 상호작용, 당뇨 위험, 근육 관련 이상반응 모니터링 포함)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Livalo (pitavastatin calcium) prescribing information, Kowa Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44dcbf97-99ec-427c-ba50-207e0069d6d2) |
| 2026-11-24 | 단일·복합 표기: “단일 성분 제품 중 대표 5건입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

