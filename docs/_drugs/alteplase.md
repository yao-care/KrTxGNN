---
layout: default
title: Alteplase
parent: 모델 예측만 (L5)
nav_order: 49
evidence_level: L5
indication_count: 6
monitor_inn: "ALTEPLASE"
predicted_indications: ["heparin cofactor 2 deficiency", "congenital coronary artery anomaly", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2", "thrombophilia", "coronary stenosis"]
last_modified_at: 2026-11-24
description: "Alteplase: 예측 신규 적응증 헤파린 보조인자 2 결핍 (heparin cofactor 2 deficiency) (근거 수준 L5). 기존 적응증: 다음의 혈전용해 : 1. 급성심근경색증 2. 급성폐색전증 3. 급성허혈뇌졸중(증상 발현 후 4.5 시간…"
---

# Alteplase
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

## Alteplase: 조직 플라스미노겐 활성화제(혈전용해제) → 헤파린 보조인자 2 결핍 (heparin cofactor 2 deficiency)
{: .text-alpha }

## 한 문장 요약

Alteplase는 조직 플라스미노겐 활성화제 계열의 혈전용해제입니다.
TxGNN 모델은 **헤파린 보조인자 2 결핍(heparin cofactor 2 deficiency)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 임상시험과 문헌은 현재 **0건**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 다음의 혈전용해 : 1. 급성심근경색증 2. 급성폐색전증 3. 급성허혈뇌졸중(증상 발현 후 4.5 시간 이내에 적절한 영상기법(예, 두개골 CT 또는 출혈을 민감하게 진 단할 수 있는 다른 진단 영상방법)으로 두개 내 출혈이 없음을 확인 후 가능한 신속하게 투여한다. 치료 효 과는… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199504213/EE)) |
| 예측 신규 적응증 | 헤파린 보조인자 2 결핍 (heparin cofactor 2 deficiency) |
| TxGNN 예측 점수 | 0.9972 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Alteplase 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “알테플라제는 피브린 존재 시 증강되는 플라스미노겐의 플라스민 전환 특성을 갖는 효소(세린 프로테아제)이다. 피브린이 없는 경우에는 플라스미노겐을 제한적으로만 전환시킨다. 알테플라제는 혈전 내 피브린에 결합하여 포획된 플라스미노겐을 플라스민으로 전환시키며, 이로써 국소 섬유소용해를 개시한다.” 영어 원문: "Alteplase is an enzyme (serine protease) that has the property of fibrin-enhanced conversion of plasminogen to plasmin. It produces limited conversion of plasminogen in the absence of fibrin. Alteplase binds to fibrin in a thrombus and converts the entrapped plasminogen to plasmin, thereby initiating local fibrinolysis." ([DailyMed: Cathflo Activase (alteplase) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=91ecdef2-95ff-42dd-a31c-c8a09cab3ad9), 버전 2026-01-20; 확인일 2026-11-19). 알려진 정보에 따르면 Alteplase는 혈전을 용해하는 약물로, 급성 혈전성 사건 치료에 쓰입니다.

헤파린 보조인자 2 결핍은 유전성 혈전 소인(thrombophilia)의 하나입니다. 환자에게 급성 혈전증이 생기면 이론상 Alteplase로 혈전을 녹일 수 있습니다.

다만 Alteplase는 혈전 자체를 치료할 뿐 근본적인 결핍을 교정하지 않습니다. 이 질환과 관련된 임상시험이나 문헌도 제공되지 않아, 현재는 모델 예측 수준입니다.

<!-- review:begin kr-lt-20261225-alteplase-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Alteplase을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00148460](https://clinicaltrials.gov/study/NCT00148460) | Trial to Compare the Efficacy and Safety of a Single Bolus of TNK-tPA (Tenecteplase, Metalyse®) With Accelerated Infusion of Rt-PA (Alteplase, Actilys… | Phase 3 | Completed | 270 | Dongsan Medical Center · Chunnam University Hospital · Dong-A University Hospital 외 5곳 | 2001-03 – 2006-02 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-alteplase-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199504213 | 액티라제주사50밀리그램(알테플라제) | 이 약은 흰색 또는 옅은 노란색의 덩어리가 무색투명한 바이알에 든 주사제… | 한국베링거인겔하임(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199504213/EE) | 유효 |
| 199806573 | 액티라제주사20밀리그램(알테플라제) | 이 약은 흰색 또는 옅은 노란색의 덩어리가 무색투명한 바이알에 든 주사제… | 한국베링거인겔하임(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199806573/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-alteplase-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Alteplase의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M111221]알테플라제 | 2 |
| 업체 | 한국베링거인겔하임(주) | 2 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-alteplase-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건이 조회되었으며, 주요 등급(Major) 항목은 다음과 같습니다.
  - Deferasirox
  - Ibritumomab tiuxetan
  - Tositumomab 및 Tositumomab (I-131)
  - Abciximab
  - Acalabrutinib
  - Fondaparinux
  - Anisindione
  - Apixaban
- 중등도(Moderate) 항목으로는 Acetylsalicylic acid, Ibuprofen, Ketorolac, Fluvoxamine, Fosinopril, Aminocaproic acid, Aprotinin 등이 있습니다. 항응고제·항혈소판제·NSAID와의 병용 시 출혈 위험에 유의해야 합니다.

경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
이 질환을 직접 다룬 임상시험과 문헌이 없고, 모델 예측만 존재합니다. Alteplase는 근본 결핍을 교정하지 못하므로 기전상 근거도 제한적입니다.

**진행하려면 필요한 것:**
- 헤파린 보조인자 2 결핍 환자에서 Alteplase를 사용한 임상 근거 확보
- 상세한 약물 작용 기전(MOA) 데이터
- 허가사항(경고·금기) 확인 및 출혈 위험 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Cathflo Activase (alteplase) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=91ecdef2-95ff-42dd-a31c-c8a09cab3ad9) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

