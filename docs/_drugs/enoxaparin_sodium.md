---
layout: default
title: Enoxaparin Sodium
parent: 모델 예측만 (L5)
nav_order: 365
evidence_level: L5
indication_count: 1
drugbank_id: DB01225
monitor_inn: "Enoxaparin"
predicted_indications: ["thrombophilia due to protein C deficiency, autosomal recessive"]
last_modified_at: 2026-12-19
description: "Enoxaparin Sodium: 예측 신규 적응증 상염색체 열성 단백질 C 결핍에 의한 혈전성향증 (thrombophilia due to protein C deficiency, autosomal recessive) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Enoxaparin Sodium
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

## Enoxaparin Sodium: 상염색체 열성 단백질 C 결핍에 의한 혈전성향증 (thrombophilia due to protein C deficiency, autosomal recessive)
{: .text-alpha }

## 한 문장 요약

Enoxaparin Sodium은 저분자량 헤파린 계열의 항응고제입니다.
TxGNN 모델은 **상염색체 열성 단백질 C 결핍에 의한 혈전성향증(thrombophilia due to protein C deficiency, autosomal recessive)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 **임상시험과 문헌은 각각 0건**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200700538/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200603899/EE) |
| 예측 신규 적응증 | 상염색체 열성 단백질 C 결핍에 의한 혈전성향증 (thrombophilia due to protein C deficiency, autosomal recessive) |
| TxGNN 예측 점수 | 0.9958 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Enoxaparin Sodium 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “에녹사파린은 항혈전 특성을 가진 저분자량 헤파린이다.” 영어 원문: "Enoxaparin is a low molecular weight heparin which has antithrombotic properties." ([DailyMed: Lovenox (enoxaparin sodium) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5017a927-2a24-4f27-89f9-27c805bf7d59), 버전 2026-05-28; 확인일 2026-12-19). 다만 일반적으로 알려진 바에 따르면 enoxaparin은 저분자량 헤파린으로, 항트롬빈의 작용을 증강시켜 주로 Xa 인자를 억제합니다.

단백질 C가 결핍되면 Va 및 VIIIa 인자의 불활성화가 줄어 혈전이 생기기 쉬운 상태가 됩니다. Enoxaparin은 응고 과정에서 단백질 C 결함보다 하위 단계에 작용하므로, 기전상 적용 가능성은 있습니다. 그러나 이는 제공된 자료로 검증되지 않은 가설 수준입니다.

TxGNN 점수는 매우 높지만 모델 예측값일 뿐 임상 근거가 아닙니다. 이 예측을 검토하려면 중증 선천성 단백질 C 결핍에서의 항응고 치료에 관한 증례 보고와 가이드라인 등 문헌을 먼저 확인해야 합니다.

<!-- review:begin kr-lt-20261225-enoxaparin_sodium-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Enoxaparin Sodium을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00622648](https://clinicaltrials.gov/study/NCT00622648) | Study to Evaluate the Mortality Reduction of Enoxaparin in Hospitalized Acutely Ill Medical Receiving Enoxaparin | Phase 4 | Completed | 8329 | Sanofi-Aventis Administrative Office | 2008-01 – 2010-12 |
| [NCT01021488](https://clinicaltrials.gov/study/NCT01021488) | Rosuvastatin for Preventing Deep Vein Thrombosis | Phase 4 | Unknown | 180 | Hallym University Sacred Heart Hospital, Department of Cardiology and Orthopedic Surgery | 2009-10 – 2012-03 |
| [NCT01063426](https://clinicaltrials.gov/study/NCT01063426) | Re-STOP DVT: Reload of High Dose Atorvastatin for Preventing Deep Vein Thrombosis in Statin Users | Phase 4 | Unknown | 180 | Hallym University Sacred Heart Hospital, Department of Cardiology and Orthopedic Surgery | 2009-11 – 2012-03 |
| [NCT00077805](https://clinicaltrials.gov/study/NCT00077805) | PREVAIL: PREvention of VTE After Acute Ischemic Stroke With LMWH Enoxaparin ( - VTE: Venous Thromboembolism - LMWH: Low Molecular Weight Heparin) | Phase 4 | Completed | – | Sanofi-Aventis | 2003-08 |
| [NCT00077792](https://clinicaltrials.gov/study/NCT00077792) | Enoxaparin and Thrombolysis Reperfusion for Acute Myocardial Infarction Treatment Thrombolysis in Myocardial Infarction - Study 25 (ExTRACT-TIMI25) | Phase 3 | Completed | 20506 | Sanofi-Aventis Administrative Office | 2002-10 – 2006-12 |
| [NCT00571649](https://clinicaltrials.gov/study/NCT00571649) | Venous Thromboembolic Event (VTE) Prophylaxis in Medically Ill Patients | Phase 3 | Completed | 8101 | Gyeongi-do · Seoul National University Hospital · Seoul Metropolitan Boramae Hospital 외 3곳 | 2007-12 – 2010-11 |
| [NCT00457002](https://clinicaltrials.gov/study/NCT00457002) | Study of Apixaban for the Prevention of Thrombosis-related Events in Patients With Acute Medical Illness | Phase 3 | Completed | 6758 | Local Institution | 2007-06 – 2011-05 |
| [NCT00643201](https://clinicaltrials.gov/study/NCT00643201) | Efficacy and Safety Study of Apixaban for the Treatment of Deep Vein Thrombosis or Pulmonary Embolism | Phase 3 | Completed | 5614 | Local Institution | 2008-07 – 2013-03 |
| [NCT00439777](https://clinicaltrials.gov/study/NCT00439777) | Oral Direct Factor Xa Inhibitor Rivaroxaban in Patients With Acute Symptomatic Pulmonary Embolism - The EINSTEIN PE Study | Phase 3 | Completed | 4833 | Seoul · Daegu · Taegu | 2007-03 – 2011-12 |
| [NCT00679588](https://clinicaltrials.gov/study/NCT00679588) | Evaluation of AVE5026 as Compared to Enoxaparin for the Prevention of Venous Thromboembolism in Patients Undergoing Major Abdominal Surgery | Phase 3 | Completed | 4413 | Investigational Site Number 410007 · Investigational Site Number 410006 · Investigational Site Number 410001 외 7곳 | 2008-04 – 2010-08 |
| [NCT00440193](https://clinicaltrials.gov/study/NCT00440193) | Oral Direct Factor Xa Inhibitor Rivaroxaban in Patients With Acute Symptomatic Deep Vein Thrombosis - The EINSTEIN DVT Study | Phase 3 | Completed | 3449 | Daegu · Seoul · Taegu | 2007-03 – 2010-04 |
| [NCT00452530](https://clinicaltrials.gov/study/NCT00452530) | Study of an Investigational Drug for the Prevention of Thrombosis-related Events Following Knee Replacement Surgery | Phase 3 | Completed | 3221 | Local Institution | 2007-06 – 2009-01 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 17건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-enoxaparin_sodium-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200603899 | 크렉산주(에녹사파린나트륨) | 이 약은 고무마개로 막힌 유리관(프리필드실린지시스템의 일부분) 속에 들어… | (주)사노피-아벤티스코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200603899/EE) | 유효 |
| 200700538 | 크녹산주(에녹사파린나트륨) | 이 약은 고무마개로 막힌 유리관 (프리필드실린지 시스템의 일부분) 속에… | (주)유영제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200700538/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-enoxaparin_sodium-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Enoxaparin Sodium의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M089183]에녹사파린나트륨 | 1 |
| 주성분 (MFDS 원문) | [M201201]에녹사파린나트륨 | 1 |
| 업체 | (주)유영제약 | 1 |
| 업체 | (주)사노피-아벤티스코리아 | 1 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-enoxaparin_sodium-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

신규 적응증을 검토할 경우 신생아·소아 용량, 출혈 위험, 단백질 C 결핍 환자에서 와파린 유발 피부 괴사와의 관련성을 반드시 살펴야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
이 예측을 뒷받침하는 임상시험과 문헌이 없고 모델 점수만 있어 근거 수준은 L5입니다. 허가사항의 경고·금기 정보와 작용 기전 데이터도 없어 안전성 검토를 시작할 수 없습니다.

**진행하려면 필요한 것:**
- 허가사항(첨부문서) 확보 및 경고·금기 정보 분석
- 작용 기전(MOA) 데이터 확보
- 중증 선천성 단백질 C 결핍에서의 항응고 치료 관련 문헌(증례 보고, 가이드라인 포함) 정리
- 신생아·소아 용량, 출혈 위험, 와파린 병용 관련 안전성 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Lovenox (enoxaparin sodium) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5017a927-2a24-4f27-89f9-27c805bf7d59) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

