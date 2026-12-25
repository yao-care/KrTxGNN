---
layout: default
title: Warfarin Sodium
parent: 모델 예측만 (L5)
nav_order: 977
evidence_level: L5
indication_count: 7
drugbank_id: DB00682
monitor_inn: "Warfarin"
predicted_indications: ["heparin cofactor 2 deficiency", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2", "thrombophilia", "rheumatoid arthritis", "breast fibrocystic disease", "benign mammary dysplasia"]
last_modified_at: 2026-12-19
description: "Warfarin Sodium: 예측 신규 적응증 Heparin cofactor 2 deficiency (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Warfarin Sodium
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

## Warfarin Sodium: Heparin cofactor 2 deficiency
{: .text-alpha }

## 한 문장 요약

Warfarin Sodium은 비타민 K 의존성 응고인자(II, VII, IX, X)와 단백질 C·S의 합성을 억제하는 항응고제입니다.
TxGNN 모델은 **헤파린 보조인자 2 결핍증(heparin cofactor 2 deficiency)**에 효과가 있을 수 있다고 예측하며, 이를 직접 뒷받침하는 임상시험은 없고 **증례 보고 3편**만 확인됩니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198601052/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200502107/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200600456/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201905321/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198601051/EE) |
| 예측 신규 적응증 | Heparin cofactor 2 deficiency |
| TxGNN 예측 점수 | 0.9987 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 5건 / 전체 6건) |
| 허가증 수 | 6건 (유효 5건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되어 있지 않습니다. 알려진 정보에 따르면 warfarin은 비타민 K 의존성 응고인자와 단백질 C·S를 억제해 트롬빈 생성을 줄이는 항응고제입니다.

헤파린 보조인자 2 결핍증은 트롬빈 억제 기능이 약해지는 유전성 혈전성향증입니다. 따라서 트롬빈 생성을 낮추는 warfarin이 기전상 적용될 가능성은 있습니다.

다만 제시된 근거는 결핍 환자에서 혈전증이 발생한 증례 보고뿐입니다. warfarin의 효능을 통제된 방식으로 확인한 자료는 없습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [2033902](https://pubmed.ncbi.nlm.nih.gov/2033902/) | 1991 | 증례 보고 | Nihon Kyobu Shikkan Gakkai zasshi | 선천성 항트롬빈 II 결핍 환자에서 반복 혈전증과 폐경색이 발생했으며, warfarin을 7년간 투여한 뒤 헤파린으로 전환함 |
| [2214444](https://pubmed.ncbi.nlm.nih.gov/2214444/) | 1990 | 증례 보고 | Kyobu geka | 가족성 헤파린 보조인자 II 결핍 14세 환자에서 우심실 혈전이 발생해 수술로 제거함 |
| [11570053](https://pubmed.ncbi.nlm.nih.gov/11570053/) | 2001 | 증례 보고(가족 연구) | Journal of UOEH | 다발성 혈전증 가계에서 한 환자가 warfarin 시작 후에도 7세에 반대쪽 다리 심부정맥혈전증이 재발함 |

<!-- review:begin kr-lt-20261225-warfarin_sodium-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Warfarin Sodium을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT04258488](https://clinicaltrials.gov/study/NCT04258488) | Long-term Anticoagulation With Oral Factor Xa Inhibitor Versus Vitamin K Antagonist After Mechanical Aortic Valve Replacement | Phase 4 | Recruiting | 1300 | Buchen Sejong Hospital · Dong-A University Hospital · Keimyung University Dongsan Hospital 외 13곳 | 2022-02-21 – 2028-12-30 |
| [NCT07431762](https://clinicaltrials.gov/study/NCT07431762) | Comparison of Anti-Thrombotic Treatments Between Aspirin and Warfarin During Initial Six Months After Bioprosthetic Heart Valve Replacement | Phase 4 | Recruiting | 1058 | Asan Medical Center | 2026-06-05 – 2031-03-31 |
| [NCT05995600](https://clinicaltrials.gov/study/NCT05995600) | Comparison of Clopidogrel-based Antiplatelet Therapy Versus Warfarin as Secondary Prevention Strategy for AntiPhospholipid Syndrome-related STROKE | Phase 4 | Active Not Recruiting | 200 | Hallym University Sacred Heart Hospital · Busan Paik Hospital · Pusan National University Hospital 외 29곳 | 2024-02-20 – 2029-06 |
| [NCT03490994](https://clinicaltrials.gov/study/NCT03490994) | Rivaroxaban Once Daily Versus Dose-adjusted Vitamin K Antagonist on the Biomarkers in Acute Decompensated Heart Failure and Atrial Fibrillation (ROAD… | Phase 4 | Unknown | 150 | Division of Cardiology, Severance Cardiovascular Hospital, Yonsei University College of Medicine | 2018-04-10 – 2020-01 |
| [NCT02982850](https://clinicaltrials.gov/study/NCT02982850) | Dabigatran Versus Conventional Treatment for Prevention of Silent Cerebral Infarct in Atrial Fibrillation Associated With Valvular Disease | Phase 4 | Completed | 120 | Asan Medical Center | 2016-12 – 2020-10 |
| [NCT07081035](https://clinicaltrials.gov/study/NCT07081035) | Trial of Low-intensity Anticoagulation to Reduce GI or Other Bleeding Complications With Equivalent Therapeutic Efficacy in HeartMate 3 LVAD Patients | Phase 4 | Not Yet Recruiting | 94 | Asan Medical Center, University of Ulsan College of Medicine | 2025-10 – 2029-01 |
| [NCT01668901](https://clinicaltrials.gov/study/NCT01668901) | Warfarin Versus Aspirin in Patients With Atrial Fibrillation and Chronic Kidney Disease | Phase 4 | Withdrawn | 0 | Seoul Nationap University Hospital | 2012-09 – 2016-06 |
| [NCT00781391](https://clinicaltrials.gov/study/NCT00781391) | Global Study to Assess the Safety and Effectiveness of Edoxaban (DU-176b) vs Standard Practice of Dosing With Warfarin in Patients With Atrial Fibrill… | Phase 3 | Completed | 21105 | Busan · Daegu · Daejeon 외 6곳 | 2008-11 – 2013-05 |
| [NCT00412984](https://clinicaltrials.gov/study/NCT00412984) | Apixaban for the Prevention of Stroke in Subjects With Atrial Fibrillation | Phase 3 | Completed | 20976 | Local Institution | 2006-12-31 – 2011-05-25 |
| [NCT00262600](https://clinicaltrials.gov/study/NCT00262600) | Randomized Evaluation of Long Term Anticoagulant Therapy (RE-LY) With Dabigatran Etexilate | Phase 3 | Completed | 18113 | 1160.26.1585 Boehringer Ingelheim Investigational Site · 1160.26.1586 Boehringer Ingelheim Investigational Site · 1160.26.1584 Boehringer Ingelheim Investigational Site 외 9곳 | 2005-12 |
| [NCT00403767](https://clinicaltrials.gov/study/NCT00403767) | An Efficacy and Safety Study of Rivaroxaban With Warfarin for the Prevention of Stroke and Non-Central Nervous System Systemic Embolism in Patients Wi… | Phase 3 | Completed | 14269 | Anyang · Daegu · Daejeon 외 6곳 | 2006-12 – 2010-09 |
| [NCT00986154](https://clinicaltrials.gov/study/NCT00986154) | Comparative Investigation of Low Molecular Weight (LMW) Heparin/Edoxaban Tosylate (DU176b) Versus (LMW) Heparin/Warfarin in the Treatment of Symptomat… | Phase 3 | Completed | 8292 | Investigational Site 4513 · Investigational Site 4509 · Investigational Site 4501 외 4곳 | 2009-10 – 2013-04 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 29건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-warfarin_sodium-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198601051 | 대화와르파린나트륨정5밀리그람(수출명:COUFARIN) | (내수용) 분홍색의 원형정제 (수출용) 분홍색의 원형정제 | 대화제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198601051/EE) | 유효 |
| 198601052 | 대화와르파린나트륨정2밀리그램 | 백색의 원형정제 | 대화제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198601052/EE) | 유효 |
| 200502107 | 쿠파린정5밀리그램(와파린나트륨) | 연한분홍색의 원형 정제 | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200502107/EE) | 유효 |
| 200600456 | 쿠파린정2밀리그램(와파린나트륨) | 백색의 원형 정제 | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200600456/EE) | 유효 |
| 201905321 | 뉴파린정(와파린나트륨)(수출용) | 연한 분홍색의 원형 정제 | (주)아이월드제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201905321/EE) | 유효 |

위 표는 허가 6건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-warfarin_sodium-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Warfarin Sodium의 자료에는 허가 6건이 있고, 그중 5건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M081434]와파린나트륨 | 3 |
| 주성분 (MFDS 원문) | [M103721]와르파린나트륨 | 2 |
| 업체 | 대화제약(주) | 2 |
| 업체 | 하나제약(주) | 2 |
| 업체 | (주)아이월드제약 | 1 |
| 제형 구성 | 단일제 | 5 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 5건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-warfarin_sodium-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
이 질환에 대한 근거는 증례 보고 3편뿐이며, 그중 한 건에서는 warfarin 투여 중에도 혈전이 재발했습니다. 통제된 임상시험이나 비교 자료가 없어 효능과 안전성을 판단하기 어렵습니다.

**진행하려면 필요한 것:**
- 헤파린 보조인자 2 결핍증 환자를 대상으로 한 코호트 연구 또는 임상시험 자료
- 허가사항의 경고·금기 정보 확보 (출혈 위험, INR 모니터링 계획 포함)
- 상세한 작용 기전(MOA) 데이터 확보
- 이 질환에서 warfarin과 다른 항응고제(헤파린, 직접 경구 항응고제)를 비교하는 자료

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 5건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

