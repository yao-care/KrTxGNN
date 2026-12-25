---
layout: default
title: Lorlatinib
parent: 모델 예측만 (L5)
nav_order: 484
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Lorlatinib: 예측 신규 적응증 치은 섬유종증 (fibromatosis, gingival) (근거 수준 L5). 기존 적응증: 역형성 림프종 인산화효소(ALK)-양성 전이성 비소세포폐암(NSCLC) 성인 환자의 치료"
monitor_inn: "LORLATINIB"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "hamartoma of lung", "lung benign neoplasm", "pulmonary sulcus neoplasm", "lung germ cell tumor", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "junctional epidermolysis bullosa", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome"]
---

# Lorlatinib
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

## Lorlatinib: ALK 양성 비소세포폐암에서 치은 섬유종증으로
{: .text-alpha }

## 한 문장 요약

Lorlatinib은 ALK/ROS1 티로신 키나제 억제제로, 한국에서 ALK 양성 비소세포폐암 치료에 허가되어 사용되고 있습니다.
TxGNN 모델은 **치은 섬유종증(fibromatosis, gingival)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 뒷받침하는 **임상시험은 0건**, **문헌도 0편**입니다.
따라서 이 예측은 모델 예측 단계(L5)에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 역형성 림프종 인산화효소(ALK)-양성 전이성 비소세포폐암(NSCLC) 성인 환자의 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202105597/EE)) |
| 예측 신규 적응증 | 치은 섬유종증 (fibromatosis, gingival) |
| TxGNN 예측 점수 | 0.9981 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Lorlatinib 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “로라티닙은 ALK 및 ROS1뿐만 아니라 TYK1, FER, FPS, TRKA, TRKB, TRKC, FAK, FAK2 및 ACK에 대해 시험관 내 활성을 갖는 키나제 억제제이다. 로라티닙은 크리조티닙 및 기타 ALK 억제제 투여 중 질병 진행 시점에 종양에서 검출된 일부 변이를 포함하여 ALK 효소의 여러 변이형에 대해 시험관 내 활성을 나타냈다.” 영어 원문: "Lorlatinib is a kinase inhibitor with in vitro activity against ALK and ROS1 as well as TYK1, FER, FPS, TRKA, TRKB, TRKC, FAK, FAK2, and ACK. Lorlatinib demonstrated in vitro activity against multiple mutant forms of the ALK enzyme, including some mutations detected in tumors at the time of disease progression on crizotinib and other ALK inhibitors." ([DailyMed: Lorbrena (lorlatinib) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2b34d62d-e02a-4af3-bc0d-1571dd4ee76d), 버전 2026-06-26; 확인일 2026-11-19). 알려진 정보에 따르면 Lorlatinib은 뇌 투과성이 있는 3세대 ALK/ROS1 티로신 키나제 억제제이며, ALK 양성 비소세포폐암에서 효능이 입증되어 있습니다.

그러나 치은 섬유종증은 ALK나 ROS1 신호 전달에 의해 유발되는 질환으로 알려져 있지 않습니다. 기존 적응증과 신규 적응증 사이에서 확인된 기전적 연결고리는 없습니다. 높은 TxGNN 점수(0.9981)는 TxGNN 모델(딥러닝)이 산출한 값으로, 관련 질환 사이에서 모델이 학습한 유사성을 반영할 수 있으나 생물학적 근거는 아니며, 이를 뒷받침하는 임상시험이나 문헌이 없습니다.

참고로 같은 예측 목록의 다른 후보들도 대부분 같은 한계를 보입니다. 폐 관련 후보는 승인된 폐암 적응증의 연장선에 가깝고, 신경모세포종 등은 다른 ALK 의존 종양에 대한 간접 근거만 있습니다. 이들은 엄밀한 의미의 재창출로 보기 어렵습니다.

<!-- review:begin kr-lt-20261225-lorlatinib-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Lorlatinib을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT03052608](https://clinicaltrials.gov/study/NCT03052608) | A Study Of Lorlatinib Versus Crizotinib In First Line Treatment Of Patients With ALK-Positive NSCLC | Phase 3 | Active Not Recruiting | 296 | The Catholic University of Korea, St. Vincents Hospital · Seoul National University Hospital · Division of Medical Oncology, Severance Hospital, Yonsei University Health System 외 2곳 | 2017-04-27 – 2028-12-31 |
| [NCT03612154](https://clinicaltrials.gov/study/NCT03612154) | Study of Lorlatinib in ROS1 Rearranged NSCLC | Phase 2 | Unknown | 35 | National Cancer Center | 2019-05-02 – 2023-12-31 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-lorlatinib-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202105597 | 로비큐아정100밀리그램(롤라티닙) | 어두운 분홍색의 타원형 필름코팅정 | 한국화이자제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202105597/EE) | 유효 |
| 202105596 | 로비큐아정25밀리그램(롤라티닙) | 밝은 분홍색의 원형 필름코팅정 | 한국화이자제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202105596/EE) | 유효 |

<!-- licenses:end -->

두 제품 모두 한국화이자제약(주)가 허가를 보유하고 있습니다.

<!-- review:begin kr-lf-20261225-lorlatinib-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Lorlatinib의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M281233]롤라티닙 | 2 |
| 업체 | 한국화이자제약(주) | 2 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-lorlatinib-1 -->

## 안전성 고려사항

- **약물 상호작용**: 데이터에서 총 100건의 상호작용이 확인되었습니다(DDInter 기준). 이 중 상위 20건의 주요 항목은 다음과 같습니다.
  - **Major**: Dexamethasone, Clarithromycin
  - **Moderate**: Hydrocortisone, Betamethasone, Triamcinolone, Bupropion, Aprepitant, Morphine, Cimetidine, Alosetron, Chlorpropamide, Glimepiride, Dapagliflozin, Empagliflozin, Saxagliptin, Linagliptin, Dronabinol, Eliglustat, Naldemedine, Naloxegol
- 경고 및 금기 사항은 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
치은 섬유종증에 대한 임상시험과 문헌이 전혀 없고, ALK/ROS1 억제와의 기전적 연결고리도 확인되지 않았습니다. 높은 모델 점수만으로는 진행 근거가 부족합니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기) 확인
- 작용 기전(MOA) 상세 데이터 보완
- 치은 섬유종증의 병태생리와 ALK/ROS1 경로의 연관성에 대한 전임상 근거
- 이 질환에 대한 문헌 및 임상시험 재검색
- 더 근거가 있는 후보(예: ALK 의존 종양) 우선 검토 고려

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Lorbrena (lorlatinib) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2b34d62d-e02a-4af3-bc0d-1571dd4ee76d) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

