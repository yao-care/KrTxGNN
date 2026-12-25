---
layout: default
title: Gefitinib
parent: 모델 예측만 (L5)
nav_order: 371
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Gefitinib: 예측 신규 적응증 치은 섬유종증 (Fibromatosis, gingival) (근거 수준 L5). 기존 적응증: EGFR TK 활성 변이가 있는 국소 진행성 또는 전이성 비소세포폐암의 치료"
monitor_inn: "GEFITINIB"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "hamartoma of lung", "lung benign neoplasm", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome", "lung germ cell tumor", "pulmonary sulcus neoplasm", "junctional epidermolysis bullosa"]
---

# Gefitinib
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

## Gefitinib: 비소세포폐암에서 치은 섬유종증으로
{: .text-alpha }

## 한 문장 요약

Gefitinib은 EGFR 티로신 키나제 억제제로, 한국에서 EGFR 변이 양성 비소세포폐암 치료에 사용되는 약물입니다. TxGNN 모델은 **치은 섬유종증(Fibromatosis, gingival)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 **임상시험과 문헌은 현재 0건**입니다. 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | EGFR TK 활성 변이가 있는 국소 진행성 또는 전이성 비소세포폐암의 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201502377/EE)) |
| 예측 신규 적응증 | 치은 섬유종증 (Fibromatosis, gingival) |
| TxGNN 예측 점수 | 0.9989 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 6건 / 전체 6건) |
| 허가증 수 | 6건 (유효 6건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 이 보고서에 수록되어 있지 않습니다. 다만 수집된 문헌에 따르면 gefitinib은 EGFR 티로신 키나제를 선택적으로 억제하여 세포 증식, 생존, 혈관신생에 관여하는 신호전달을 차단하는 약물입니다.

치은 섬유종증(유전성 치은 섬유종증)과 EGFR 억제 사이에 확립된 기전적 연관성은 확인되지 않았습니다. 이번 예측 점수는 TxGNN 모델(딥러닝)에서 나온 것으로, 관련 질환 사이에서 모델이 학습한 유사성을 반영할 수 있으며 생물학적 근거는 아닙니다. 임상시험이나 문헌의 뒷받침도 없습니다.

참고로 예측 순위 상위의 폐 관련 질환(폐 섬유종, 폐 과오종 등)은 gefitinib의 폐암 적응증과 관련된 질환 사이에서 TxGNN 모델(딥러닝)이 학습한 유사성을 반영했을 가능성이 높으며, 생물학적 근거는 아닙니다.

<!-- review:begin kr-lt-20261225-gefitinib-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Gefitinib을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00608868](https://clinicaltrials.gov/study/NCT00608868) | SELINE: Second-Line Iressa Phase IV Study in NSCLC Patients | Phase 4 | Completed | 156 | Research Site | 2007-01 – 2009-01 |
| [NCT02296125](https://clinicaltrials.gov/study/NCT02296125) | AZD9291 Versus Gefitinib or Erlotinib in Patients With Locally Advanced or Metastatic Non-small Cell Lung Cancer | Phase 3 | Completed | 674 | Research Site | 2014-12-03 – 2025-11-20 |
| [NCT02411448](https://clinicaltrials.gov/study/NCT02411448) | A Study of Ramucirumab (LY3009806) in Combination With Erlotinib in Previously Untreated Participants With EGFR Mutation-Positive Metastatic NSCLC (RE… | Phase 3 | Active Not Recruiting | 545 | Chungbuk National University Hospital · Seoul National University Bundang Hospital · The Catholic University Of Korea St. Vincent's Hospital 외 7곳 | 2015-05-06 – 2026-12 |
| [NCT02588261](https://clinicaltrials.gov/study/NCT02588261) | A Study of ASP8273 vs. Erlotinib or Gefitinib in First-line Treatment of Patients With Stage IIIB/IV Non-small Cell Lung Cancer Tumors With EGFR Activ… | Phase 3 | Terminated | 530 | Site KR82010 · Site KR82004 · Site KR82016 외 13곳 | 2016-02-11 – 2017-12-21 |
| [NCT03653546](https://clinicaltrials.gov/study/NCT03653546) | First Line Treatment in EGFR Mutation Positive Advanced NSCLC Patients With Central Nervous System (CNS) Metastases | Phase 2/3 | Completed | 492 | Korea site | 2018-10-29 – 2022-07-12 |
| [NCT01774721](https://clinicaltrials.gov/study/NCT01774721) | ARCHER1050: A Study of Dacomitinib vs. Gefitinib in 1st-Line Treatment Of Advanced NSCLC. | Phase 3 | Completed | 452 | Seoul | 2013-05-09 – 2022-01-27 |
| [NCT04248829](https://clinicaltrials.gov/study/NCT04248829) | Clinical Trial of YH25448(Lazertinib) as the First-line Treatment in Patients With EGFR Mutation Positive Locally Advanced or Metastatic NSCLC (LASER3… | Phase 3 | Completed | 393 | The Catholic University of Korea, Bucheon St. Mary's Hospital · National Cancer Center · CHA Bundang Medical Center, CHA University 외 19곳 | 2020-02-13 – 2026-04-22 |
| [NCT00455936](https://clinicaltrials.gov/study/NCT00455936) | First-line Gefitinib Versus Chemotherapy for Lung Adenocarcinoma in Never Smoker | Phase 3 | Completed | 315 | National Cancer Center, Korea · Samsung Medical Center · Asan Medical Center | 2005-10 – 2010-03 |
| [NCT01544179](https://clinicaltrials.gov/study/NCT01544179) | A Study of IRESSA Treatment Beyond Progression in Addition to Chemotherapy Versus Chemotherapy Alone | Phase 3 | Completed | 265 | Research Site | 2012-03-15 – 2019-11-20 |
| [NCT01017874](https://clinicaltrials.gov/study/NCT01017874) | A Study of Alimta/Cisplatin/Gefitinib for Asian Non-smoking Participants With Non Small Cell Lung Cancer | Phase 3 | Completed | 236 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2009-11 – 2014-10 |
| [NCT03381066](https://clinicaltrials.gov/study/NCT03381066) | A Phase III, Randomized, Multi-center Study to Determine the Efficacy of the Intercalating Combination Treatment of Chemotherapy and Gefitinib or Chem… | Phase 3 | Unknown | 225 | Department of Oncology, Yonsei University College of Medicine | 2018-04-10 – 2022-12 |
| [NCT00478049](https://clinicaltrials.gov/study/NCT00478049) | Iressa as Second Line Therapy in Advanced NSCLC-Asia | Phase 3 | Completed | 163 | Research Site | 2005-09 – 2009-02 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 39건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-gefitinib-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201502377 | 스펙사정250밀리그램(게피티니브) | 갈색의 원형 필름코팅정 | 일동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201502377/EE) | 유효 |
| 201503147 | 제피티닙정250밀리그램(게피티니브) | 갈색의 원형 필름코팅정제 | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201503147/EE) | 유효 |
| 201502268 | 이레피논정(게피티니브) | 갈색의 원형 필름코팅정 | 신풍제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201502268/EE) | 유효 |
| 201503506 | 이레티닙정250밀리그램(게피티니브) | 갈색의 원형 필름코팅정 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201503506/EE) | 유효 |
| 200307971 | 이레사정(게피티니브) | 갈색의 원형 필름코팅정 | 한국아스트라제네카(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200307971/EE) | 유효 |

위 표는 허가 6건 중 5건입니다.

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 표적치료제 (EGFR 티로신 키나제 억제제) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요. 문헌상 간질성 폐질환, 피부독성, QT 연장 관련 보고가 있어 호흡기·피부·심전도·간기능 관찰이 고려됩니다. |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 |

<!-- review:begin kr-lf-20261225-gefitinib-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Gefitinib의 자료에는 허가 6건이 있고, 그중 6건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M099313]게피티니브 | 6 |
| 업체 | 일동제약(주) | 1 |
| 업체 | 한미약품(주) | 1 |
| 업체 | 신풍제약(주) | 1 |
| 업체 | (주)종근당 | 1 |
| 업체 | 한국아스트라제네카(주) | 1 |
| 업체 | 그 밖에 1종 | 1 |
| 제형 구성 | 단일제 | 6 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 6건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-gefitinib-1 -->

## 안전성 고려사항

- **금기 관련 지식 그래프 신호**: 간 질환, 담낭 질환, 간질성 폐질환, 폐 섬유증, 염증 후 폐 섬유증이 약물-질환 금기 관계로 연결되어 있습니다. 이는 허가사항 문구가 아닌 지식 그래프 기반 정보입니다.
- **약물 상호작용**: 총 100건이 조회되었으며, 주요 항목은 다음과 같습니다.
  - 위산 억제제(중등도): famotidine, ranitidine, cimetidine, nizatidine, omeprazole, esomeprazole, lansoprazole, dexlansoprazole, pantoprazole, rabeprazole
  - CYP 관련 가능성이 있는 약물(중등도): clarithromycin, aprepitant, dexamethasone, miconazole, clotrimazole, naltrexone, troglitazone
  - 등급 미상: calcitriol, glimepiride
- **신규 적응증 관련 우려**: 피부독성이 흔한 약물이므로, 피부 기저막 질환 등 피부 취약 질환에서는 특히 주의가 필요합니다.

그 외 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
치은 섬유종증에 대해서는 TxGNN 점수(0.9989)만 있고 임상시험과 문헌이 전혀 없으며, EGFR 억제와의 기전적 연관성도 확립되지 않았습니다. 근거 수준은 L5로, 현재로서는 개발을 진행할 근거가 부족합니다.

**진행하려면 필요한 것:**
- EGFR 신호전달과 치은 섬유종증 병태생리의 연관성에 대한 기전 연구 및 전임상 근거
- 허가사항(경고·금기·적응증)의 확보 및 분석
- 작용 기전(MOA) 데이터 보완
- 폐 섬유증·간질성 폐질환 등 지식 그래프상 금기 신호의 검토
- 폐암 관련 예측 질환(폐구 신생물)은 기존 비소세포폐암 적응증과의 중복 여부 및 EGFR 변이 상태 기준을 별도로 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 6건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

