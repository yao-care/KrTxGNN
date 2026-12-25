---
layout: default
title: Fentanyl
parent: 모델 예측만 (L5)
nav_order: 343
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Fentanyl: 예측 신규 적응증 신원성 항이뇨 부적절 증후군 (Nephrogenic Syndrome of Inappropriate Antidiuresis) (근거 수준 L5). 기존 적응증: (서방성 경피 흡수제) 장시간 지속적인 마약성 진통제 투여를 필요로 하는 만성 통증의 완화"
monitor_inn: "FENTANYL"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "Tourette syndrome"]
---

# Fentanyl
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **2** 건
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

## Fentanyl: 통증 치료에서 신원성 항이뇨 부적절 증후군으로
{: .text-alpha }

## 한 문장 요약

Fentanyl은 강력한 아편유사제 진통제로, 한국에서 패취, 주사, 설하정, 구강정 등 다양한 제형으로 허가되어 시판되고 있습니다. TxGNN 모델은 **신원성 항이뇨 부적절 증후군(Nephrogenic Syndrome of Inappropriate Antidiuresis)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 지지하는 **임상시험은 0건, 문헌도 0편**이며 모델 예측 점수만 있는 상태입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | (서방성 경피 흡수제) 장시간 지속적인 마약성 진통제 투여를 필요로 하는 만성 통증의 완화 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202100399/EE)) |
| 예측 신규 적응증 | 신원성 항이뇨 부적절 증후군 (Nephrogenic Syndrome of Inappropriate Antidiuresis) |
| TxGNN 예측 점수 | 0.9946 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 18건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Fentanyl 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “펜타닐시트르산염 주사액은 오피오이드 효능제로, 치료적 가치가 있는 주된 작용은 진통 및 진정이다.” 영어 원문: "Fentanyl Citrate Injection is an opioid agonist, whose principal actions of therapeutic value are analgesia and sedation." ([DailyMed: fentanyl citrate prescribing information, Phlow Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58dcd3f7-e3d8-4929-a186-8f680a51ff11), 버전 2026-10-23; 확인일 2026-11-19). 일반적으로 fentanyl은 mu-아편유사제 수용체 작용제로 알려져 있으며, 아편유사제는 바소프레신 분비와 신장의 수분 처리에 영향을 줄 수 있습니다.

그러나 신성 항이뇨 부적절 증후군은 신장의 바소프레신 V2 수용체(AVPR2) 기능획득 돌연변이로 발생하며, 순환 바소프레신과 무관하게 작용합니다. 따라서 fentanyl과의 약리학적 연결고리가 뚜렷하지 않습니다. 오히려 아편유사제는 SIADH 유사 효과와 관련되어 있어 상태를 악화시킬 가능성도 있습니다. 이 점수는 TxGNN 모델(딥러닝)에서 나온 것이며, 관련 질환 사이에서 모델이 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아닙니다.

참고로 두 번째 예측 질환인 **뚜렛 증후군**(TxGNN 점수 0.9905)도 임상시험과 문헌 근거가 없습니다. 내인성 아편유사제 체계가 도파민 분비를 조절한다는 점은 알려져 있으나, 순수 mu-작용제인 fentanyl을 쓸 치료적 근거는 확립되어 있지 않습니다. 의존성과 남용 가능성 때문에 소아·청소년에게 흔한 만성 신경발달 질환에는 부적합한 후보입니다.

<!-- review:begin kr-lt-20261225-fentanyl-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Fentanyl을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT07990515](https://clinicaltrials.gov/study/NCT07990515) | Preoperative Pregabalin Strategies for Pain Control After Arthroscopic Rotator Cuff Repair | Phase 4 | Not Yet Recruiting | 198 | Korea University Anam Hospital | 2027-02-01 – 2029-01-31 |
| [NCT01127100](https://clinicaltrials.gov/study/NCT01127100) | Gabapentin Versus Transdermal Fentanyl Matrix for Chronic Neuropathic Pain | Phase 4 | Completed | 108 | Seoul National University, College of Medicine, Department of Orthopedic Surgery, SMG-SNU Boramae Medical Center | 2010-05 – 2011-11 |
| [NCT01373021](https://clinicaltrials.gov/study/NCT01373021) | The Effect of Dexmedetomidine on Postoperative Analgesia | Phase 4 | Completed | 95 | Seoul national university hospital | 2011-06 – 2012-02 |
| [NCT01902524](https://clinicaltrials.gov/study/NCT01902524) | Efficacy and Safety Study of Fentanyl Transdermal Patch for Treatment of Chronic Pain | Phase 4 | Completed | 65 | Asan Medical Center | 2005-10 – 2006-11 |
| [NCT01547416](https://clinicaltrials.gov/study/NCT01547416) | The Effect of Combined General/Epidural Anesthesia Versus General Anesthesia on Diaphragmatic Function | Phase 4 | Completed | 50 | Severence Hospital, Yonsei University Health System | 2011-11 – 2012-05 |
| [NCT03019562](https://clinicaltrials.gov/study/NCT03019562) | Oxycodone vs. Fentanyl in Early Postoperative Pain After Total Hip Replacement | Phase 4 | Unknown | 46 | Kyung Hee University Hospital | 2016-12 – 2017-12 |
| [NCT01308320](https://clinicaltrials.gov/study/NCT01308320) | Dose-dependent Effect of Fentanyl on Cough Attenuation During Emergence From General Anaesthesia | Phase 4 | Completed | 42 | Severance Hospital | 2010-02 – 2010-07 |
| [NCT02651311](https://clinicaltrials.gov/study/NCT02651311) | Ultrasound Guided Intermediate Cervical Plexus Block for Congenital Muscular Torticollis | Phase 4 | Completed | 32 | Ajou University School of Medicine | 2016-01-16 – 2016-12-15 |
| [NCT02084355](https://clinicaltrials.gov/study/NCT02084355) | Study of Opioid Rotation Versus Opioid Escalation in Patients With Moderate to Severe Cancer Pain | Phase 3 | Unknown | 136 | Gyeongsang National University Hospital | 2014-04 – 2016-01 |
| [NCT02444897](https://clinicaltrials.gov/study/NCT02444897) | The Comparison Between Epidural and Intravenous Patient-controlled Analgesia for Laparoscopic Gastrectomy | Phase 3 | Completed | 60 | Keimyung University Dongsan Medical Center | 2013-09 – 2014-12 |
| [NCT01703351](https://clinicaltrials.gov/study/NCT01703351) | Prospective Randomized Trial Comparing the Effectiveness of Continuous Paravertebral Infusion of Local Anesthetics Versus Intravenous Patient-controll… | Phase 2 | Completed | 79 | Department of Thoracic and Cardiovascular Surgery, Yonsei University College of Medicine | 2012-10-04 – 2015-11-06 |
| [NCT07821307](https://clinicaltrials.gov/study/NCT07821307) | Opiranserin Injections PCA Regimens for Postoperative Pain | Phase 2 | Completed | 66 | Samsung Medical Center | 2025-07-22 – 2026-01-09 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 39건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-fentanyl-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202100399 | 펜타덤패취50μg/h(펜타닐)(수출용) | 반투명한 필름이 약물 저장부 점착제와 부착되어 있는 각이 둥글고 네모난… | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202100399/EE) | 유효 |
| 201403356 | 명문펜타닐패취50㎍/h(펜타닐)(수출용) | 모서리가 둥근 반투명의 직사각형 패취 | 명문제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201403356/EE) | 유효 |
| 201601706 | 펜타칸설하정 267마이크로그램(펜타닐시트르산염) | 흰색의 볼록한 삼각형 모양의 필름코팅정 | (주)한국팜비오 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201601706/EE) | 유효 |
| 201506803 | 펜타덤패취100㎍/h(펜타닐) | 반투명한 필름이 약물 저장부 점착제와 부착되어 있는 각이 둥글고 네모난… | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201506803/EE) | 유효 |
| 199704613 | 하나구연산펜타닐주사 | 갈색 유리앰플, 갈색 유리바이알 또는 플라스틱제수성주사제용기에 무색투명한… | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199704613/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-fentanyl-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Fentanyl의 자료에는 허가 20건이 있고, 그중 18건이 유효하며 2건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M223286]펜타닐시트르산염 | 10 |
| 주성분 (MFDS 원문) | [M230151]펜타닐 | 7 |
| 주성분 (MFDS 원문) | [M261073]펜타닐 | 1 |
| 업체 | 한림제약(주) | 5 |
| 업체 | 명문제약(주) | 4 |
| 업체 | (주)한국팜비오 | 2 |
| 업체 | (주)비씨월드제약 | 2 |
| 업체 | 하나제약(주) | 1 |
| 업체 | 그 밖에 4종 | 4 |
| 제형 구성 | 단일제 | 18 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 18건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-fentanyl-1 -->

## 안전성 고려사항

- **약물 상호작용**: 데이터 조회 결과 총 100건이 확인되었으며, 주요 항목은 다음과 같습니다.
  - **Major**: Alvimopan, Aprepitant, Bupropion, Clarithromycin, Clotrimazole, Dexamethasone, Dexfenfluramine, Dolasetron, Fenfluramine, Granisetron, Lorcaserin
  - **Moderate**: Atropine, Cimetidine, Clidinium, Dicyclomine, Dronabinol, Eluxadoline, Glycerol phenylbutyrate, Glycopyrronium, Hyoscyamine
- **지식 그래프 기반 금기 질환(참고용, 허가사항 문구 아님)**: 고혈압, 기립성 저혈압, 저혈압, QT 연장 증후군, torsades de pointes, 간부전, 간질환, 신장질환, 췌장염, 담낭질환, 염증성 장질환, 천식, 만성폐쇄성폐질환(COPD), 불안장애, 양성 전립선 비대증, 물질 남용/의존 등

구체적인 경고 및 금기 사항은 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 점수는 높지만 임상시험과 문헌 근거가 전혀 없고(L5), 신원성 항이뇨 부적절 증후군의 병태생리(AVPR2 기능획득 돌연변이)와 fentanyl의 약리 사이에 타당한 기전적 연결이 없습니다. 아편유사제 특성상 오히려 증상을 악화시킬 수 있고, 의존성·남용 위험도 큽니다.

**진행하려면 필요한 것:**
- 허가사항(MFDS 첨부문서) 확인: 허가 적응증, 경고, 금기
- 작용 기전(MOA) 데이터 보완
- AVPR2 경로 및 아편유사제-바소프레신 상호작용에 대한 전임상·기전 근거
- 임상시험 및 문헌 근거 확보 (현재 없음)
- 뚜렛 증후군 등 다른 예측 질환도 동일하게 근거 보강 필요

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: fentanyl citrate prescribing information, Phlow Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58dcd3f7-e3d8-4929-a186-8f680a51ff11) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 18건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

