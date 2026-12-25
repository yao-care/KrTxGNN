---
layout: default
title: Celecoxib
parent: 모델 예측만 (L5)
nav_order: 199
evidence_level: L5
indication_count: 7
monitor_inn: "Celecoxib"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "hypermobility of coccyx", "brachyolmia", "rheumatoid nodulosis", "WHIM syndrome"]
last_modified_at: 2026-11-24
description: "Celecoxib: 예측 신규 적응증 말단중간이형성증 Hunter-Thompson형 (근거 수준 L5). 기존 적응증: 1. 골관절염(퇴행관절염)의 증상이나 징후의 완화 2. 류마티스관절염의 증상이나 징후의 완화 3…"
---

# Celecoxib
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **7** 건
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

## Celecoxib: 라이선스 적응증에서 말단중간이형성증 헌터-톰슨형으로
{: .text-alpha }

## 한 문장 요약

Celecoxib은 선택적 COX-2 억제제로, 한국에서 단일 성분 제제로 다수 허가되어 있습니다. 다만 허가 적응증 본문은 이번 데이터에 포함되어 있지 않습니다.
TxGNN 모델은 **말단중간이형성증 Hunter-Thompson형(acromesomelic dysplasia, Hunter-Thompson type)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 **임상시험과 문헌은 0건**입니다.
따라서 이 예측은 모델 점수만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 골관절염(퇴행관절염)의 증상이나 징후의 완화 2. 류마티스관절염의 증상이나 징후의 완화 3. 강직척추염의 증상 및 징후의 완화 4. 성인의 급성 통증 완화(수술후, 발치후 진통) 5. 원발월경통 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201902742/EE)) |
| 예측 신규 적응증 | 말단중간이형성증 Hunter-Thompson형 |
| TxGNN 예측 점수 | 0.9988 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Celecoxib 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “셀레콕시브는 진통, 항염증 및 해열 특성을 가진다. 셀레콕시브의 작용기전은 주로 COX-2 억제를 통한 프로스타글란딘 합성 억제에 기인하는 것으로 여겨진다. 셀레콕시브는 시험관 내에서 프로스타글란딘 합성의 강력한 억제제이다.” 영어 원문: "Celecoxib has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of celecoxib is believed to be due to inhibition of prostaglandin synthesis, primarily via inhibition of COX-2. Celecoxib is a potent inhibitor of prostaglandin synthesis in vitro." ([DailyMed: Vyscoxa (celecoxib) prescribing information, Carwin Pharmaceutical Associates, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5094d47e-f791-4190-9397-b7500143a74d), 버전 2025-07-31; 확인일 2026-11-19). 일반적으로 celecoxib은 COX-2를 선택적으로 억제해 프로스타글란딘 생성을 줄이는 소염진통제로 알려져 있으나, 이번 데이터에서는 확인되지 않았습니다.

이 질환은 CDMP1/GDF5 기능 소실 변이로 생기는 희귀 골격 이형성증이며, 연골 형성 과정의 BMP 신호에 영향을 줍니다. COX-2/프로스타글란딘 억제에서 이러한 유전적 성장인자 결함의 교정으로 이어지는 기전적 경로는 제공된 데이터로 뒷받침되지 않습니다.

높은 점수는 생물학적 근거라기보다 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성(예: 골격·근골격계 표현형 중복)을 반영했을 가능성이 큽니다. 같은 이유로 다른 상위 예측(brachyolmia 관련 질환, myosclerosis, 꼬리뼈 과가동성, 류마티스 결절증, WHIM 증후군)도 모두 L5이며 Hold입니다.

<!-- review:begin kr-lt-20261225-celecoxib-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Celecoxib을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00141102](https://clinicaltrials.gov/study/NCT00141102) | Study Of Celecoxib Or Diclofenac And Omeprazole For Gastrointestinal (GI) Safety In High GI Risk Patients With Arthritis | Phase 4 | Completed | 4484 | Pfizer Investigational Site | 2005-10 – 2009-05 |
| [NCT00500279](https://clinicaltrials.gov/study/NCT00500279) | Effects of Celecoxib On Restenosis After Coronary Intervention and Evolution of Atherosclerosis Trial | Phase 4 | Unknown | 900 | Seoul National University Bundang Hospital · Seuoul National University Hospital | 2006-11 – 2009-10 |
| [NCT00292721](https://clinicaltrials.gov/study/NCT00292721) | Effects of Celecoxib After Percutaneous Coronary Intervention | Phase 4 | Completed | 260 | Seoul National University Hospital | 2004-08 – 2008-10 |
| [NCT01111591](https://clinicaltrials.gov/study/NCT01111591) | Cyclooxygenase-2 Inhibitor for Adjuvant Anticancer Effect in Patients With Biliary-pancreas Cancer | Phase 4 | Unknown | 220 | Ho-Seong Han | 2008-11 – 2017-06 |
| [NCT07990515](https://clinicaltrials.gov/study/NCT07990515) | Preoperative Pregabalin Strategies for Pain Control After Arthroscopic Rotator Cuff Repair | Phase 4 | Not Yet Recruiting | 198 | Korea University Anam Hospital | 2027-02-01 – 2029-01-31 |
| [NCT02780323](https://clinicaltrials.gov/study/NCT02780323) | Study to Compare the Efficacy and Safety of CELBESTA® and CELEBREX® in Patients With Rheumatoid Arthritis | Phase 4 | Completed | 119 | Kyung Hee University Hospital | 2015-11-02 – 2017-12-26 |
| [NCT03067194](https://clinicaltrials.gov/study/NCT03067194) | The Study to Evaluate Efficacy and Safety of Celecoxib Capsule in Hand Osteoarthritis Patients | Phase 4 | Completed | 117 | Soon Chun Hyang University Hospital | 2016-12-27 – 2018-11-20 |
| [NCT02355236](https://clinicaltrials.gov/study/NCT02355236) | Gastro-protective Effect and Pain Relief Effect of Naxozol Compared to Celecoxib in Patients With Osteoarthritis | Phase 4 | Unknown | 106 | Hallym University Medical Center · Inje University Ilsan Paik Hospital · Seoul National University Bundang Hospital 외 7곳 | 2015-02 – 2015-12 |
| [NCT03404479](https://clinicaltrials.gov/study/NCT03404479) | Trial to Evaluate Efficacy and Safety of Combination of Diacerein and Celecoxib Administered in Patients With Knee OA | Phase 4 | Unknown | 90 | Seoul ST. Mary's Hospital · Korea University Guro Hospital | 2018-01-25 – 2019-01-02 |
| [NCT00882388](https://clinicaltrials.gov/study/NCT00882388) | The Effect of Celecoxib on the Antiplatelet Effect of Aspirin and Clopidogrel in Normal Volunteers | Phase 4 | Completed | 40 | Seoul National University Hospital | 2005-03 – 2005-06 |
| [NCT03190603](https://clinicaltrials.gov/study/NCT03190603) | Effects of Nonsteroidal Anti-inflammatory Drug (NSAID) on Inflammatory Lesion of Axial Spondyloarthritis | Phase 4 | Completed | 12 | Armed Forces Capital Hospital | 2018-06-01 – 2018-06-05 |
| [NCT00687388](https://clinicaltrials.gov/study/NCT00687388) | The Clinical Efficacy of Non-steroidal Anti-inflammation Drugs in Patients With Benign Prostatic Hyperplasia | Phase 4 | Withdrawn | 0 | Severance Hospital · Samsung Medical Center · Asan Medical Center | 2008-05 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 32건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-celecoxib-1 -->

## 한국 시판 정보

목록은 일부일 수 있으며, 아래는 주요 5건입니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201902742 | 셀렉시브캡슐100mg(세레콕시브) | 흰색 내지 미황색의 가루가 충전된 상하 푸른색 줄이 있는 흰색의 캡슐제이… | 국제약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201902742/EE) | 유효 |
| 201405736 | 유콕스캡슐200밀리그램(세레콕시브) | 흰색 또는 엷은 노란색의 분말이 충전된 상하 노란색 줄이 있는 흰색의 경… | (주)유한양행 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201405736/EE) | 유효 |
| 201500145 | 유니브렉스캡슐200밀리그램(세레콕시브) | 내수용 : 흰색 내지 연노랑색의 분말이 충진된 상하 황색줄이 있는 흰색의… | 한국유니온제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201500145/EE) | 유효 |
| 201601081 | 베아콕시브캡슐100밀리그램(세레콕시브) | 흰색 내지 미황색의 분말이 충전된 상하 푸른색줄이 있는 흰색의 경질캡슐제 | 대웅바이오(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201601081/EE) | 유효 |
| 202002057 | 랙시브정100밀리그램(세레콕시브) | 흰색의 원형 필름코팅정 | (주)한국피엠지제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202002057/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-celecoxib-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Celecoxib의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M089149]세레콕시브 | 17 |
| 주성분 (MFDS 원문) | [M265871]당귀·모과·방풍·속단·오가피·우슬·위령선·육계·진교·천궁·천마·홍화25%에탄올연조엑스(3.5→1)\|[M089149]세레콕시브 | 3 |
| 업체 | 한국유니온제약(주) | 2 |
| 업체 | 유니메드제약(주) | 2 |
| 업체 | 국제약품(주) | 1 |
| 업체 | (주)유한양행 | 1 |
| 업체 | 대웅바이오(주) | 1 |
| 업체 | 그 밖에 13종 | 13 |
| 제형 구성 | 단일제 | 17 |
| 제형 구성 | 복합제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-celecoxib-1 -->

## 안전성 고려사항

허가사항의 경고·금기 정보는 이번 데이터에 포함되어 있지 않습니다. 안전성 정보는 허가사항을 참조하세요.

**약물 상호작용** (총 100건 조회, 아래는 일부):
- **Major**: Eliglustat
- **Moderate**: Hydrocortisone, Metformin, Cimetidine, Levofloxacin, Metronidazole, Naltrexone, Mesalazine, Balsalazide, Olsalazine 등
- 설포닐우레아(Glimepiride, Glipizide, Glyburide, Chlorpropamide, Acetohexamide)와 Nateglinide, Exenatide 등 혈당강하제도 Moderate 수준으로 보고되었습니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 예측 점수는 매우 높지만 이 질환을 직접 다룬 임상시험이나 문헌이 없고 기전적 연결고리도 확인되지 않아, 모델 예측만 존재하는 L5 단계입니다.
- 허가사항의 경고·금기 정보가 없어 안전성 검토도 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 식약처(MFDS) 허가사항 문서에서 적응증, 경고, 금기 확인
- 작용 기전(MOA) 데이터 확보 (DrugBank 조회)
- 이 질환(GDF5/BMP 경로 관련)에 대한 전임상·기전 연구 문헌 검토
- 다른 상위 예측 중 근거 가능성이 있는 후보(꼬리뼈 과가동성, 류마티스 결절증)는 별도 문헌 조사 후 재평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Vyscoxa (celecoxib) prescribing information, Carwin Pharmaceutical Associates, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5094d47e-f791-4190-9397-b7500143a74d) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

