---
layout: default
title: Glimepiride
parent: 모델 예측만 (L5)
nav_order: 382
evidence_level: L5
indication_count: 9
monitor_inn: "GLIMEPIRIDE"
predicted_indications: ["classic stiff person syndrome", "focal stiff limb syndrome", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy", "pancreatic agenesis"]
last_modified_at: 2026-11-24
description: "Glimepiride: 예측 신규 적응증 고전형 전신 경직 증후군 (근거 수준 L5). 기존 적응증: 이 약은 제 2형 당뇨병 환자의 혈당조절을 향상시키기 위해 식사요법 및 운동요법의 보조제로 투여한다. 1…"
---

# Glimepiride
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

## Glimepiride: 제2형 당뇨병 치료제에서 전신 경직 증후군(Classic Stiff Person Syndrome)으로
{: .text-alpha }

## 한 문장 요약

Glimepiride는 설포닐우레아 계열 약물로, 한국에서 허가된 단일 성분 제제가 다수 유통되고 있습니다. 다만 이번 자료에는 허가 적응증의 본문 텍스트가 포함되어 있지 않아 구체적인 허가 적응증은 확인할 수 없습니다.
TxGNN 모델은 **고전형 전신 경직 증후군(Classic Stiff Person Syndrome)**에 효과가 있을 수 있다고 예측하지만, 이를 직접 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다. 따라서 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 이 약은 제 2형 당뇨병 환자의 혈당조절을 향상시키기 위해 식사요법 및 운동요법의 보조제로 투여한다. 1. 이 약은 단독요법으로 투여한다. 2. 이 약은 다음의 경우 병용요법으로 투여한다. 1) 경구용 혈당강하제로 혈당조절이 적절하게 이루어지지 않는 경우, 인슐린과 병용투여 2)… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202000415/EE)) |
| 예측 신규 적응증 | 고전형 전신 경직 증후군 |
| TxGNN 예측 점수 | 0.9975 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Glimepiride 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “글리메피리드는 주로 췌장 베타세포로부터 인슐린 분비를 자극하여 혈당을 낮춘다. 설포닐우레아는 췌장 베타세포 형질막의 설포닐우레아 수용체에 결합하여 ATP 민감성 칼륨 통로를 닫히게 하고, 이를 통해 인슐린 분비를 자극한다.” 영어 원문: "Glimepiride primarily lowers blood glucose by stimulating the release of insulin from pancreatic beta cells. Sulfonylureas bind to the sulfonylurea receptor in the pancreatic beta-cell plasma membrane, leading to closure of the ATP-sensitive potassium channel, thereby stimulating the release of insulin." ([DailyMed: Glimepiride 3 Mg (glimepiride) prescribing information, Lifsa Drugs LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=51157849-7990-4a8b-ae50-eda1baf93cfa), 버전 2024-08-20; 확인일 2026-11-19). 일반적으로 glimepiride는 췌장 베타세포의 KATP 채널을 차단해 인슐린 분비를 촉진하는 설포닐우레아 계열로 알려져 있으나, 이번 자료에서는 확인되지 않았습니다.

전신 경직 증후군은 자가면역 질환으로, 항 GAD65 항체와 관련이 있으며 제1형 당뇨병과 자주 동반됩니다. 따라서 이번 예측은 당뇨병 및 GAD 관련 유전자와의 네트워크상 근접성을 반영했을 가능성이 높습니다. 치료 기전에 근거한 것으로 보기는 어렵습니다.

설포닐우레아의 KATP 채널 차단이 GABA 신경전달 결핍이나 근육 경직을 개선한다는 근거는 알려져 있지 않습니다. 같은 점수(0.9975)를 보이는 국소 경직 사지 증후군(focal stiff limb syndrome)도 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성이 반영된 결과일 수 있으며, 생물학적 근거는 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-glimepiride-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Glimepiride을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00949442](https://clinicaltrials.gov/study/NCT00949442) | Lantus Versus NPH: Comparison in Insulin Naive People Not Adequately Controlled With at Least One Oral Anti Diabetics (OAD) Treatment | Phase 4 | Completed | 708 | Investigational Site Number 410005 · Investigational Site Number 410002 · Investigational Site Number 410006 외 3곳 | 2009-07 – 2012-07 |
| [NCT07365358](https://clinicaltrials.gov/study/NCT07365358) | Evaluate the Efficacy and Safety of Empagliflozin or Glimepiride Combination Therapy in Type 2 Diabetes Mellitus Patients | Phase 4 | Not Yet Recruiting | 200 | Kyung Hee University Hospital at Gangdong | 2026-03 – 2027-08 |
| [NCT00612144](https://clinicaltrials.gov/study/NCT00612144) | Study Comparing Efficacy and Safety of Amaryl M and Metformin Uptitraion to Type 2 DM | Phase 4 | Completed | 192 | Handok Pharmaceuticals, Co., LTD | 2007-12 – 2009-05 |
| [NCT01444248](https://clinicaltrials.gov/study/NCT01444248) | Compare the Compliance of Patients Treated With Once-daily (od) or Twice-daily (Bid) Glimepiride and Metformin Fixed Combination Therapy | Phase 4 | Completed | 168 | Handok Pharmaceuticals | 2010-08 – 2012-05 |
| [NCT02426294](https://clinicaltrials.gov/study/NCT02426294) | Comparison of Pioglitazone Versus Glimepiride in Type 2 Diabetes Inadequately Controlled With Metformin Plus Alogliptin | Phase 4 | Unknown | 154 | Pusan National University Hospital | 2015-02 – 2016-05 |
| [NCT02564926](https://clinicaltrials.gov/study/NCT02564926) | Foxiga Korea Local Phase 4 Study | Phase 4 | Completed | 125 | Research Site | 2016-01-05 – 2018-01-15 |
| [NCT00474838](https://clinicaltrials.gov/study/NCT00474838) | Study To Evaluate Beta Cell Function and Glycemic Outcome by Intensive Insulin Therapy | Phase 4 | Completed | 112 | Hanyang University Medical Center · The Catholic University of Korea Bucheon St.Mary's Hospital · Inha University Hospital 외 5곳 | 2007-04 – 2012-12 |
| [NCT00913367](https://clinicaltrials.gov/study/NCT00913367) | Efficacy/Safety Study of Amaryl®M 1/500 mg Twice Daily Versus Amaryl® 4 mg Both in Combination With Lantus® in Type 2 Diabetes Mellitus | Phase 4 | Completed | 110 | HeeYoung Lee | 2009-05 – 2010-11 |
| [NCT00708578](https://clinicaltrials.gov/study/NCT00708578) | Optimal Oral Hypoglycaemic Agents (OHA) for Combination With Insulin Glargine (Sulfonylurea vs. Metformin) | Phase 4 | Completed | 99 | Sanofi-Aventis Administrative Office | 2008-05 – 2009-12 |
| [NCT05975528](https://clinicaltrials.gov/study/NCT05975528) | Effect of Sodium-glucose Cotransporter-2 Inhibitor in Cellular Senescence in Patients With Cardiovascular Diseases or Type 2 Diabetes | Phase 4 | Unknown | 92 | Yonsei University College of Medicine | 2023-06-01 – 2025-12-31 |
| [NCT00858013](https://clinicaltrials.gov/study/NCT00858013) | Study of the Durability of Glycemic Control With Nateglinide | Phase 4 | Completed | 88 | Hanyang University Medical Center · Myongji Hospital · Inha University Hospital 외 4곳 | 2009-04-24 – 2014-06-25 |
| [NCT05663736](https://clinicaltrials.gov/study/NCT05663736) | Effect of Gemigliptin Versus Glimepiride on Cardiac Diastolic Function in Patients With Type 2 Diabetes | Phase 4 | Unknown | 80 | Seoul National University Bundang Hospital | 2020-01-01 – 2023-12-31 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 35건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-glimepiride-1 -->

## 한국 시판 정보

아래는 자료에 포함된 허가 중 일부이며, 전체 목록이 아닐 수 있습니다. 허가 건수와 상태는 빠른 개요와 아래 표에 있습니다. 허가 적응증 칸에는 본문 대신 허가 문서 링크만 제공되어 있어 내용을 기재하지 못했습니다.

<!-- review:begin kr-lic-20261124c-glimepiride-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “모두 단일 성분 제제로 분류되어 있습니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목에는 단일 성분 제제와 복합 성분 제제가 함께 있습니다. 이 자료에는 허가의 일부만 수록되어 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-glimepiride-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202000415 | 그루리스정4밀리그램(글리메피리드) | 담청색의 장방형 정제 | 한국휴텍스제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202000415/EE) | 유효 |
| 200402623 | 그리메피드정1밀리그램(글리메피리드) | 연한 분홍색의 장방형 정제 | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200402623/EE) | 유효 |
| 201903394 | 베아릴정1밀리그램(글리메피리드) | 담홍색의 장방형 정제 | 대웅바이오(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201903394/EE) | 유효 |
| 201603555 | 뉴글리필드정2밀리그램(글리메피리드) | 녹색의 장방형 정제 | 안국뉴팜(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201603555/EE) | 유효 |
| 200300409 | 유글렉스정2밀리그램(글리메피리드) | 녹색의 장방형 정제 | (주)대웅제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200300409/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-glimepiride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Glimepiride의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M086024]글리메피리드 | 15 |
| 주성분 (MFDS 원문) | [M223014]메트포르민염산염\|[M086024]글리메피리드 | 5 |
| 업체 | 한국휴텍스제약(주) | 1 |
| 업체 | (주)하원제약 | 1 |
| 업체 | 주식회사제뉴원사이언스 | 1 |
| 업체 | 한미약품(주) | 1 |
| 업체 | 대웅바이오(주) | 1 |
| 업체 | 그 밖에 15종 | 15 |
| 제형 구성 | 단일제 | 15 |
| 제형 구성 | 복합제 | 5 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-glimepiride-1 -->

## 안전성 고려사항

- **금기(지식 그래프 기반)**: 아래는 허가 문서가 아니라 TxGNN 지식 그래프의 약물-질병 금기 관계이며, 허가사항으로 확인된 내용은 아닙니다. 신장 질환, 간 질환, 담낭 질환, 울혈성 심부전, 뇌하수체 기능저하증(성장호르몬 결핍 및 저성선자극호르몬성 성선기능저하증 포함), 골다공증, 흉선 질환, 감염성 질환 등이 기록되어 있습니다.
- **약물 상호작용**: 조회된 상호작용은 총 100건이며, 이 중 20건이 제공되었습니다. 대부분 중등도입니다.
  - 중등도: phenylephrine, acebutolol, acetazolamide, famotidine, ranitidine, acitretin, formoterol, pseudoephedrine, ketorolac, epinephrine, ibuprofen, ethinylestradiol, hydrocortisone, albiglutide, salbutamol, ethanol, nitazoxanide, hydrochlorothiazide
  - 경미: 국소 hydrocortisone, 국소 alclometasone

허가사항의 경고 및 주의사항은 별도로 확인해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
전신 경직 증후군에 대한 임상시험과 문헌이 없고, 기전상 연결고리도 확인되지 않습니다. 높은 TxGNN 점수는 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성이 반영된 결과일 수 있으며, 생물학적 근거는 아닙니다. 같은 모델이 예측한 다른 후보(국소 경직 사지 증후군, 지방이영양증 계열, 췌장 무발생 등)도 모두 L5 수준이며, 췌장 무발생은 잔존 베타세포가 없어 기전상 효과를 기대하기 어렵습니다.

**진행하려면 필요한 것:**
- 허가 적응증과 경고·금기를 확인하기 위한 허가사항 본문 확보
- 작용 기전(MOA) 데이터 보강
- 전신 경직 증후군과 glimepiride를 연결하는 전임상 또는 임상 근거 탐색
- 근거 확보 전까지는 추가 투자 없이 보류

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Glimepiride 3 Mg (glimepiride) prescribing information, Lifsa Drugs LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=51157849-7990-4a8b-ae50-eda1baf93cfa) |
| 2026-11-24 | 단일·복합 표기: “모두 단일 성분 제제로 분류되어 있습니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

