---
layout: default
title: Pyrazinamide
parent: 모델 예측만 (L5)
nav_order: 639
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-01
monitor_inn: "PYRAZINAMIDE"
predicted_indications: ["infectious otitis media", "middle ear disease", "otosalpingitis", "chronic otitis media", "suppurative otitis media", "non-suppurative otitis media", "middle ear cholesterol granuloma", "allergic otitis media", "Lyme disease", "infectious otitis interna"]
description: "Pyrazinamide: 예측 신규 적응증 감염성 중이염 (infectious otitis media) (근거 수준 L5). 기존 적응증: ○ 유효균종 결핵균 ○ 적응증 폐결핵 및 기타 결핵증"
---

# Pyrazinamide
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **10** 건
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

## Pyrazinamide: 감염성 중이염 (infectious otitis media)
{: .text-alpha }

## 한 문장 요약

Pyrazinamide는 항결핵제로, 원래 결핵 치료에 사용되어 온 약물입니다(한국 허가증에는 적응증 텍스트가 문서 링크로만 제공됨).
TxGNN 모델은 **감염성 중이염(Infectious Otitis Media)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 뒷받침하는 임상시험과 문헌은 **0건**입니다.
다만 같은 계열의 중이 질환 예측(중이질환, 만성 중이염 등)에서는 결핵성 중이염 증례 보고가 확인되나, 이는 기존 항결핵 사용 범위에 해당합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | ○ 유효균종 결핵균 ○ 적응증 폐결핵 및 기타 결핵증 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197800131/EE)) |
| 예측 신규 적응증 | 감염성 중이염 (infectious otitis media) |
| TxGNN 예측 점수 | 0.9996 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 4건 / 전체 5건) |
| 허가증 수 | 5건 (유효 4건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Pyrazinamide의 작용 기전(비공식 번역): “지방산 합성효소 억제제; 70S 리보솜 억제제”. 영어 원문: "Fatty acid synthase inhibitor; 70S ribosome inhibitor" ([ChEMBL CHEMBL614 (pyrazinamide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL614), CC BY-SA 3.0; 확인일 2026-11-19). 알려진 정보에 따르면, Pyrazinamide는 결핵균(*Mycobacterium tuberculosis*)에 활성을 가진 살균성 항마이코박테리아제이며, 병용 항결핵 요법의 구성 성분으로 사용됩니다.

따라서 이 예측은 **결핵성 중이염**이라는 드문 아형에 한해서만 기전상 의미가 있습니다. 일반적인 세균성·바이러스성 중이염 병원체에는 활성이 없어, 높은 TxGNN 점수는 임상적·문헌적 뒷받침이 없는 모델 예측일 뿐입니다.

상위 10개 예측 중 대부분이 중이·내이 질환이며, 그중 중이질환(0.9992), 만성 중이염, 화농성 중이염은 결핵성 중이염 증례 보고가 있어 간접적으로만 연결됩니다. 이는 새로운 재창출 신호라기보다 기존 항결핵 요법의 범위 안에 있는 사용입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

감염성 중이염에 대한 직접 문헌은 없습니다. 아래는 관련 중이 질환 예측(중이질환, 만성·화농성 중이염)에서 확인된 주요 문헌입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [26785789](https://pubmed.ncbi.nlm.nih.gov/26785789/) | 2013 | 증례 보고 | Int J Mycobacteriol | 비강·중이 결핵 55세 여성이 rifampicin, isoniazid, pyrazinamide 9개월 치료 후 1년간 재발 없음 |
| [15168420](https://pubmed.ncbi.nlm.nih.gov/15168420/) | 2004 | 증례 보고 | Am J Kidney Dis | 신장이식 수혜자에서 반복된 경험적 항생제 치료 후 진단된 결핵성 중이염 |
| [41783873](https://pubmed.ncbi.nlm.nih.gov/41783873/) | 2026 | 증례 보고 | Cureus | 결핵성 중이염은 드물고 진단이 지연되기 쉬움; 이루(otorrhea)로 발현한 증례 |
| [8011030](https://pubmed.ncbi.nlm.nih.gov/8011030/) | 1994 | 임상 관찰 | Laryngorhinootologie | 두경부 결핵 12례 중 1례가 중이 침범 |
| [21439219](https://pubmed.ncbi.nlm.nih.gov/21439219/) | 2011 | 동물 연구 | JAALAS | 결핵균 감염 마우스에서 사경 발생, 항결핵 병용 치료군 포함 (간접 근거) |

<!-- review:begin kr-lt-20261225-pyrazinamide-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Pyrazinamide을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT04485156](https://clinicaltrials.gov/study/NCT04485156) | Treatment Shortening of Drug-Sensitive Pulmonary Tuberculosis Using High Dose Rifampicin (Hi-DoRi-3) | Phase 3 | Not Yet Recruiting | 926 | Division of Pulmonology and Critical Care Medicine, Department of Internal Medicine and Lung Institute of Medical Research Center, Seoul National University College of Medicine | 2020-09 – 2026-12 |
| [NCT02619994](https://clinicaltrials.gov/study/NCT02619994) | Treatment Shortening of MDR-TB Using Existing and New Drugs | Phase 2 | Completed | 214 | Division of Pulmonology and Critical Care Medicine, Department of Internal Medicine and Lung Institute of Medical Research Center, Seoul National University College of Medicine | 2016-01 – 2021-06 |
| [NCT00816426](https://clinicaltrials.gov/study/NCT00816426) | Measurement of Anti-TB Drugs in Lung Tissue From Patients Having Surgery to Treat Tuberculosis | Phase 1 | Completed | 19 | Pusan National Unversity Hospital (PNUH) · Asan Medical Center · National Medical Center | 2008-12-29 – 2017-12-29 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 3건이 확인되었고 그중 3건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-pyrazinamide-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 197800131 | 유한피라진아미드정250밀리그램 (피라진아미드) | 백색의 원형정제임. | (주)유한양행 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197800131/EE) | 취하 |
| 197800132 | 유한피라진아미드정500밀리그램(피라진아미드) | 백색의 원형정제임. | (주)유한양행 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197800132/EE) | 유효 |
| 199402351 | 코러스피라진아미드정(수출용) | 백색의 원형정제 | 한국코러스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199402351/EE) | 유효 |
| 199402370 | 코러스피라진아미드정500mg(수출용) | 흰색의 장방형 정제 | 한국코러스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199402370/EE) | 유효 |

위 표는 허가 5건 중 4건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-pyrazinamide-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Pyrazinamide의 자료에는 허가 5건이 있고, 그중 4건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040746]피라진아미드 | 3 |
| 주성분 (MFDS 원문) | [M020042]리팜피신\|[M040746]피라진아미드\|[M223170]이소니아지드\|[M223143]에탐부톨염산염 | 1 |
| 업체 | 한국코러스(주) | 2 |
| 업체 | (주)유한양행 | 1 |
| 업체 | (주)비씨월드제약 | 1 |
| 제형 구성 | 단일제 | 3 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 4건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-pyrazinamide-1 -->

## 안전성 고려사항

- **금기 관련 질환(지식그래프 기반, 허가 문구 아님)**: 간부전, 급성 간부전, 간염 등 간질환, 포르피린증, 담낭질환, 당뇨병 및 당뇨병성 케톤산증, 통풍, 말초신경병증, 물질 남용/의존, 느린 아세틸화 체질
- **약물 상호작용**: 총 56건이 확인되었습니다. 중등도로 분류된 항목은 Picosulfuric acid, Naltrexone입니다. 그 외 Pantoprazole, Omeprazole, Lansoprazole, Famotidine, Ranitidine, Prednisone, Prednisolone, Metronidazole, Vancomycin, Streptomycin, Amphotericin B, Glyburide, Acetylsalicylic acid 등은 등급이 미분류(Unknown)입니다.

경고 및 금기의 정식 내용은 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
감염성 중이염 예측은 임상시험·문헌 근거가 전혀 없는 모델 예측(L5)이며, 기전상 결핵성 중이염에만 해당하여 이미 기존 항결핵 요법의 범위입니다. 일반적인 중이염 병원체에는 활성이 없습니다.

**진행하려면 필요한 것:**
- 허가증 문서에서 적응증, 경고, 금기 확인 (안전성 선별 진행을 위한 필수 사항)
- 상세한 작용 기전 데이터 (MOA) 확보
- 결핵성 중이염과 일반 중이염을 구분한 질환 정의 및 대상 집단 설정
- 직접적인 임상 근거(관찰 연구 또는 임상시험) 확보
- 중이 국소 투여 등 투여 경로 적합성 검토 (현재 한국 허가 제형은 경구 정제뿐)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL614 (pyrazinamide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL614) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 4건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 3건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

