---
layout: default
title: Brigatinib
parent: 모델 예측만 (L5)
nav_order: 155
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Brigatinib: 예측 신규 적응증 치은 섬유종증 (fibromatosis, gingival) (근거 수준 L5). 기존 적응증: 역형성 림프종 인산화효소 (ALK) 양성 진행성 또는 전이성 비소세포성폐암 환자의 치료"
monitor_inn: "BRIGATINIB"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "hamartoma of lung", "lung benign neoplasm", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "lung germ cell tumor", "pulmonary sulcus neoplasm", "junctional epidermolysis bullosa", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome"]
---

# Brigatinib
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

## Brigatinib: ALK 양성 비소세포폐암에서 치은 섬유종증으로
{: .text-alpha }

## 한 문장 요약

Brigatinib(한국 제품명 알룬브릭)은 ALK 양성 비소세포폐암 치료에 사용되는 키나아제 억제제입니다. TxGNN 모델은 **치은 섬유종증(fibromatosis, gingival)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 뒷받침하는 **임상시험은 0건, 문헌도 0건**입니다. 이 예측은 모델 점수만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 역형성 림프종 인산화효소 (ALK) 양성 진행성 또는 전이성 비소세포성폐암 환자의 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201804848/EE)) |
| 예측 신규 적응증 | 치은 섬유종증 (fibromatosis, gingival) |
| TxGNN 예측 점수 | 0.9989 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 3건 / 전체 3건) |
| 허가증 수 | 3건 (유효 3건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Brigatinib 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “브리가티닙은 티로신 키나제 억제제(TKI)로, 임상적으로 도달 가능한 농도에서 ALK, ROS1, 인슐린 유사 성장인자-1 수용체(IGF-1R), FLT-3를 포함한 여러 키나제와 EGFR 결실 및 점돌연변이에 대해 시험관 내 활성을 나타낸다. 브리가티닙은 시험관 내 및 생체 내 분석에서 ALK의 자가인산화 및 ALK 매개 하위 신호전달 단백질인 STAT3, AKT, ERK1/2, S6의 인산화를 억제하였다.” 영어 원문: "Brigatinib is a tyrosine kinase inhibitor (TKI) with in vitro activity at clinically achievable concentrations against multiple kinases including ALK, ROS1, insulin-like growth factor-1 receptor (IGF-1R), and FLT-3 as well as EGFR deletion and point mutations. Brigatinib inhibited autophosphorylation of ALK and ALK-mediated phosphorylation of the downstream signaling proteins STAT3, AKT, ERK1/2, and S6 in in vitro and in vivo assays." ([DailyMed: Alunbrig (brigatinib) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0fe9ff20-d402-41f3-bc1e-7002ea7007db), 버전 2026-01-12; 확인일 2026-11-19). 알려진 정보에 따르면 brigatinib은 ALK, ROS1, EGFR 등을 억제하는 키나아제 억제제로 ALK 양성 비소세포폐암에서 효능이 입증되어 있습니다. 다만 이 정보는 이번에 정리한 데이터의 기전 항목이 아니라 분석 단계의 해석입니다.

ALK 등 키나아제 억제와 치은 섬유종증 사이에 확립된 연관성은 확인되지 않았습니다. 따라서 이 점수는 TxGNN 모델(딥러닝)에서 나온 것이며, 모델이 관련 질환 간에 학습한 유사성을 반영했을 수 있으나 생물학적 근거는 아닙니다. 기전상 타당성은 현재 입증되지 않았습니다.

참고로 같은 후보 목록에서 다른 예측 질환에 대한 간접 신호가 있습니다. NF2 관련 신경초종증(NF2-SWN)에서 brigatinib이 종양을 줄였다는 전임상 결과와 소규모 임상 보고가 있습니다. 이는 치은 섬유종증에 대한 근거가 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-brigatinib-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Brigatinib을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02737501](https://clinicaltrials.gov/study/NCT02737501) | ALTA-1L Study: A Study of Brigatinib Versus Crizotinib in Anaplastic Lymphoma Kinase Positive (ALK+) Advanced Non-small Cell Lung Cancer (NSCLC) Parti… | Phase 3 | Completed | 275 | National Cancer Center · Seoul National University Bundang Hospital · Chungbuk National University Hospital 외 5곳 | 2016-05-26 – 2021-01-29 |
| [NCT03596866](https://clinicaltrials.gov/study/NCT03596866) | A Study of Brigatinib Compared to Alectinib in Adults With Non-Small-Cell Lung Cancer | Phase 3 | Completed | 248 | National Cancer Center · Gachon University Gil Medical Center · The Catholic University of Korea St. Vincent's Hospital 외 7곳 | 2019-04-19 – 2024-09-18 |
| [NCT03535740](https://clinicaltrials.gov/study/NCT03535740) | A Study of Brigatinib in Participants With Anaplastic Lymphoma Kinase-Positive (ALK+), Advanced Non-Small-Cell Lung Cancer (NSCLC) Progressed on Alect… | Phase 2 | Completed | 103 | National Cancer Center · Gachon University Gil Medical Center · Korea University Anam Hospital 외 6곳 | 2019-01-31 – 2024-08-21 |
| [NCT04074993](https://clinicaltrials.gov/study/NCT04074993) | Brigatinib in ALK-positive NSCLC Identified Via Blood-based Assays | Phase 2 | Unknown | 35 | National Cancer Center | 2020-05-15 – 2025-03-31 |
| [NCT05361564](https://clinicaltrials.gov/study/NCT05361564) | A Window of Opportunity Study for Investigating Drug Tolerant Persister (DTP) to Preoperative Brigatinib in Resectable Non-small Cell Lung Cancer (NSC… | Phase 2 | Completed | 12 | Yonsei University Health System, Severance Hospital | 2022-09-19 – 2025-01-16 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 5건이 확인되었고 그중 5건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-brigatinib-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201804848 | 알룬브릭정180밀리그램(브리가티닙) | 흰색 또는 미색의 타원형 필름코팅정 | 한국다케다제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201804848/EE) | 유효 |
| 201804847 | 알룬브릭정90밀리그램(브리가티닙) | 흰색 또는 미색의 타원형 필름코팅정 | 한국다케다제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201804847/EE) | 유효 |
| 201804846 | 알룬브릭정30밀리그램(브리가티닙) | 흰색 또는 미색의 원형 필름코팅정 | 한국다케다제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201804846/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 표적치료제 (ALK 키나아제 억제제) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 |

<!-- review:begin kr-lf-20261225-brigatinib-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Brigatinib의 자료에는 허가 3건이 있고, 그중 3건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M265550]브리가티닙 | 3 |
| 업체 | 한국다케다제약(주) | 3 |
| 제형 구성 | 단일제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 3건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-brigatinib-1 -->

## 안전성 고려사항

**약물 상호작용**: 이번에 확인된 상호작용은 총 100건이며, 그중 일부만 아래에 정리했습니다. 확인된 항목 중 **Major(주요)** 등급은 다음과 같습니다.
- Aprepitant
- Dexamethasone
- Clarithromycin

**Moderate(중등도)** 등급 예시: Famotidine, Ranitidine, Rabeprazole, Cimetidine, Metformin, Pioglitazone, Loperamide, Morphine, Cisapride 등.

**관련 문헌상 안전성 참고**: brigatinib 투여 후 종양융해증후군이 발생한 증례(PMID 34987411)가 보고되어 있습니다. 심혈관 독성에 대한 약물감시 분석(PMID 34418561)도 있습니다.

허가사항상 경고와 금기는 이번 데이터에 포함되지 않았으므로 허가사항을 직접 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
치은 섬유종증에 대해서는 모델 예측 점수(0.9989)만 있고 임상시험과 문헌이 모두 없으며, 기전적 연결고리도 확인되지 않습니다. 허가사항의 경고·금기 정보도 확보되지 않아 안전성 검토를 시작할 수 없습니다.

**진행하려면 필요한 것:**
- 식약처(MFDS) 허가사항(첨부문서)에서 기존 적응증, 경고, 금기 확인
- DrugBank 등에서 작용 기전(MOA) 데이터 확보
- 치은 섬유종증과 키나아제 신호전달 경로의 연관성에 대한 전임상 근거 탐색
- 후보 목록 내 다른 예측 질환, 특히 NF2 관련 신경초종증처럼 근거가 상대적으로 있는 방향의 별도 평가 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Alunbrig (brigatinib) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0fe9ff20-d402-41f3-bc1e-7002ea7007db) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 3건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 5건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

