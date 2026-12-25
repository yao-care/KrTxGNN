---
layout: default
title: Acetylsalicylic Acid
parent: 모델 예측만 (L5)
nav_order: 21
evidence_level: L5
indication_count: 7
monitor_inn: "acetylsalicylic acid"
predicted_indications: ["atrophoderma vermiculata", "ulerythema ophryogenesis", "heparin cofactor 2 deficiency", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2", "trigeminal autonomic cephalalgia", "thrombophilia"]
last_modified_at: 2026-11-25
description: "Acetylsalicylic Acid: 예측 신규 적응증 벌레먹은 모양 위축피부증 (atrophoderma vermiculata) (근거 수준 L5). 기존 적응증: 이 약은 심근경색, 뇌경색…"
---

# Acetylsalicylic Acid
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

## Acetylsalicylic acid(아스피린): 비스테로이드 소염진통·항혈소판제 → 벌레먹은 모양 위축피부증 (atrophoderma vermiculata)
{: .text-alpha }

## 한 문장 요약

Acetylsalicylic acid(아스피린)는 국내에서 여러 제조사가 허가받아 유통 중인 단일성분 의약품입니다. TxGNN 모델은 **벌레먹은 모양 위축피부증 (atrophoderma vermiculata)**에 효과가 있을 수 있다고 예측했으며, 예측 점수는 0.9959입니다. 그러나 이 질환을 직접 다룬 **임상시험과 문헌은 한 건도 확인되지 않아** 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 이 약은 심근경색, 뇌경색, 불안정형 협심증에서 혈전 생성 억제와 관상동맥 우회술(CABG) 또는 경피경관 관상동맥 성형술(PTCA) 후 혈전 생성 억제와 고위험군환자(허혈성 심장질환의 가족력, 고혈압, 고콜레스테롤혈증, 비만, 당뇨 등 복합적 위험인자를 가진 환자)에서 심혈관계 위험성 감소에 사용합니다.; 이 약은 두통, 치통, 인후통, 생리통, 근육 및 관절의 통증, 요통, 경미한 관절염 통증의 증상 완화와 감기로 인한 통증 및 열 증상의 완화에 사용합니다.; https://nedrug.mfds.go.kr/pbp/cmn/pdfD |
| 예측 신규 적응증 | 벌레먹은 모양 위축피부증 (atrophoderma vermiculata) |
| TxGNN 예측 점수 | 0.9959 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 aspirin and extended - release dipyridamole(Acetylsalicylic Acid 함유 복합제) 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “아스피린 아스피린은 혈소판 사이클로옥시게나아제를 비가역적으로 저해함으로써 혈소판 응집을 억제하며, 이에 따라 혈소판 응집 및 혈관수축의 강력한 유도물질인 트롬복산 A 2의 생성을 억제한다.” 영어 원문: "Aspirin Aspirin inhibits platelet aggregation by irreversible inhibition of platelet cyclooxygenase and thus inhibits the generation of thromboxane A 2, a powerful inducer of platelet aggregation and vasoconstriction." ([DailyMed: Aspirin And Extended - Release Dipyridamole Capsules, 25 Mg / 200 Mg (aspirin and extended - release dipyridamole) prescribing information, Major Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a6e652e1-b2e4-47ba-bed2-c5e902f8b8f1), 버전 2026-08-19; 확인일 2026-11-19). 일반적으로 아스피린은 COX를 억제해 프로스타노이드 합성을 줄이고, 혈소판 응집을 억제하며 소염·진통 작용을 나타내는 약물로 알려져 있습니다.

벌레먹은 모양 위축피부증은 모낭 주변 피부가 위축되는 드문 피부질환입니다. 혈소판이나 COX 경로와의 뚜렷한 기전적 연관성은 확인되지 않았습니다. 모낭 염증을 매개로 한 소염 작용이 이론적으로 거론될 수는 있으나 추측 수준입니다. 현재로서는 모델 점수 외에 이 예측을 뒷받침할 근거가 없습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-acetylsalicylic_acid-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Acetylsalicylic Acid을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02415400](https://clinicaltrials.gov/study/NCT02415400) | A Study of Apixaban in Patients With Atrial Fibrillation, Not Caused by a Heart Valve Problem, Who Are at Risk for Thrombosis (Blood Clots) Due to Hav… | Phase 4 | Completed | 4614 | Local Institution | 2015-06-04 – 2018-11-10 |
| [NCT02982850](https://clinicaltrials.gov/study/NCT02982850) | Dabigatran Versus Conventional Treatment for Prevention of Silent Cerebral Infarct in Atrial Fibrillation Associated With Valvular Disease | Phase 4 | Completed | 120 | Asan Medical Center | 2016-12 – 2020-10 |
| [NCT00915733](https://clinicaltrials.gov/study/NCT00915733) | Adjunctive Cilostazol Versus High Maintenance-dose ClopidogrEL in Acute Myocardial Infarction (AMI) Patients According to CYP2C19 Polymorphism | Phase 4 | Completed | 80 | Gyeongsang National University Hospital | 2009-05 – 2009-11 |
| [NCT04003844](https://clinicaltrials.gov/study/NCT04003844) | Study of Combined Therapy IVIG-SN 10% and Acetylsalicylic Acid in Kawasaki Disease | Phase 4 | Completed | 45 | Hallym University Sacred Heart Hospital · Asan Medical Center · Kyung Hee University Hospital at Gangdong 외 4곳 | 2019-02-01 – 2019-11-22 |
| [NCT01994720](https://clinicaltrials.gov/study/NCT01994720) | [SOCRATES -Acute Stroke Or Transient IsChaemic Attack TReated With Aspirin or Ticagrelor and Patient OutcomES] | Phase 3 | Completed | 13307 | Research Site | 2014-01-07 – 2016-03-02 |
| [NCT02313909](https://clinicaltrials.gov/study/NCT02313909) | Rivaroxaban Versus Aspirin in Secondary Prevention of Stroke and Prevention of Systemic Embolism in Patients With Recent Embolic Stroke of Undetermine… | Phase 3 | Terminated | 7213 | Donggu · Anyang-si · Goyang 외 5곳 | 2014-12-23 – 2018-02-15 |
| [NCT00496769](https://clinicaltrials.gov/study/NCT00496769) | A Phase III Study of Apixaban in Patients With Atrial Fibrillation | Phase 3 | Completed | 6421 | Local Institution | 2007-08-31 – 2017-05-25 |
| [NCT02556203](https://clinicaltrials.gov/study/NCT02556203) | Global Study Comparing a rivAroxaban-based Antithrombotic Strategy to an antipLatelet-based Strategy After Transcatheter aortIc vaLve rEplacement to O… | Phase 3 | Terminated | 1653 | Seoul | 2015-12-16 – 2018-11-27 |
| [NCT00565708](https://clinicaltrials.gov/study/NCT00565708) | Aspirin for Dukes C and High Risk Dukes B Colorectal Cancers | Phase 3 | Unknown | 1587 | Hallym University Sacred Heart Hospital · Severance Hospital | 2008-12 – 2024-06 |
| [NCT01294462](https://clinicaltrials.gov/study/NCT01294462) | Study to Assess Safety and Efficacy of Ticagrelor (AZD6140) Versus Clopidogrel in Asian/Japanese Patients With Non-ST or ST Elevation Acute Coronary S… | Phase 3 | Completed | 801 | Research Site | 2011-02 – 2012-07 |
| [NCT02293395](https://clinicaltrials.gov/study/NCT02293395) | A Study to Compare the Safety of Rivaroxaban Versus Acetylsalicylic Acid in Addition to Either Clopidogrel or Ticagrelor Therapy in Participants With… | Phase 2 | Completed | 3037 | Gwangju · Incheon · Seongnam 외 2곳 | 2015-04-20 – 2016-10-14 |
| [NCT02271399](https://clinicaltrials.gov/study/NCT02271399) | Comparative Study of Prophylactic Agent for Venous Thromboembolism After Total Knee Arthroplasty | Phase 2 | Completed | 156 | Department of Orthopaedic Surgery, Hanyang University, College of Medicine | 2014-10 – 2016-02 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 12건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-acetylsalicylic_acid-1 -->

## 한국 시판 정보

허가 건수와 상태는 빠른 개요와 아래 표에 있습니다. 아래는 주요 허가 5건입니다.

<!-- review:begin kr-lic-20261124c-acetylsalicylic_acid-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “아래는 주요 단일성분 허가 5건입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목에는 단일 성분 제제와 복합 성분 제제가 함께 있습니다. 이 자료에는 허가의 일부만 수록되어 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-acetylsalicylic_acid-1 -->

<!-- review:begin kr-lic-20261125c-acetylsalicylic_acid-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “유효 허가가 20건이며, 취소된 허가는 없습니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-25 데이터) 기준으로 수정했습니다: 이 페이지의 자료는 허가의 일부만 수록하고 있어(빠른 개요에 「최소 …건」으로 표시), 본문에 쓴 건수가 전체 건수가 아닙니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-12-01 수정: 고정된 허가 건수·상태 문구를 삭제했습니다. 최신 현황은 빠른 개요와 표를 참조하십시오. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125c-acetylsalicylic_acid-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201307928 | 에이스린장용정(아스피린) | 흰색의 원형 장용성 필름코팅정 | (주)한국파비스제약 | — | 유효 |
| 201308924 | 하원아스피린장용정100mg | 흰색의 원형 장용성 필름코팅정 | (주)하원제약 | — | 유효 |
| 201900178 | 서울아스피린장용정 | 흰색의 원형 장용성 필름코팅정제 | (주)서울제약 | — | 유효 |
| 201803431 | 마더스아스피린장용정100mg(아스피린) | 흰색의 원형 장용성 필름코팅정 | (주)마더스제약 | — | 유효 |
| 201803126 | 대웅바이오아스피린장용정100밀리그램 | 흰색의 원형 장용성 필름코팅정 | 대웅바이오(주) | — | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-acetylsalicylic_acid-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Acetylsalicylic Acid의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040355]아스피린 | 17 |
| 주성분 (MFDS 원문) | [M250716]클로피도그렐황산염\|[M040355]아스피린 | 1 |
| 주성분 (MFDS 원문) | [M040355]아스피린\|[M223183]카페인무수물 | 1 |
| 주성분 (MFDS 원문) | [M040631]탄산수소나트륨\|[M040355]아스피린\|[M096666]시트르산 | 1 |
| 업체 | (주)테라젠이텍스 | 2 |
| 업체 | (주)한국파비스제약 | 1 |
| 업체 | (주)하원제약 | 1 |
| 업체 | (주)서울제약 | 1 |
| 업체 | (주)마더스제약 | 1 |
| 업체 | 그 밖에 14종 | 14 |
| 제형 구성 | 단일제 | 17 |
| 제형 구성 | 복합제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-acetylsalicylic_acid-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 657건이 보고되어 있습니다. 주요(Major) 등급 상호작용으로는 acalabrutinib, acetazolamide, ketorolac, trastuzumab emtansine, ibuprofen, fondaparinux가 확인됩니다. 항응고제와 다른 NSAID를 병용할 때는 출혈 위험을 특히 주의해야 합니다.

경고와 금기 등 그 밖의 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 이 질환을 직접 연구한 임상시험이나 문헌이 없고, 기전적 연관성도 뚜렷하지 않아 모델 예측만 존재합니다(L5).

**진행하려면 필요한 것:**
- 피부 위축과 아스피린의 작용 경로(COX, 염증)를 연결하는 기전 근거 또는 전임상 연구
- 이 질환 환자를 대상으로 한 증례 보고, 관찰 연구 등 직접 근거
- 상세한 작용 기전 데이터와 허가사항의 경고·금기 정보 확보
- 근거가 축적되면 소규모 탐색 임상시험을 설계하되, 출혈 위험과 약물 상호작용 관리 계획을 포함

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Aspirin And Extended - Release Dipyridamole Capsules, 25 Mg / 200 Mg (aspirin and extended - release dipyridamole) prescribing information, Major Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a6e652e1-b2e4-47ba-bed2-c5e902f8b8f1) |
| 2026-11-24 | 단일·복합 표기: “아래는 주요 단일성분 허가 5건입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | 허가 건수: “유효 허가가 20건이며, 취소된 허가는 없습니다.” → 건수를 쓰지 않도록 수정(건수는 빠른 개요와 표) | 정정 (2026-12-01 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

