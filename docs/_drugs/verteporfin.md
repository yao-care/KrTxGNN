---
layout: default
title: Verteporfin
parent: 모델 예측만 (L5)
nav_order: 783
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Verteporfin: 예측 신규 적응증 핵 DNA 이상에 의한 미토콘드리아 산화적 인산화 장애 (Mitochondrial oxidative phosphorylati… (근거 수준 L5). 기존 적응증: 다음 환자의 광역학요법(Photodynamic Therapy) 1. 연령 관련…"
monitor_inn: "VERTEPORFIN"
predicted_indications: ["mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies"]
---

# Verteporfin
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

## Verteporfin: 맥락막 신생혈관(허가 적응증 원문 미확인)에서 핵 DNA 이상에 의한 미토콘드리아 산화적 인산화 장애로
{: .text-alpha }

## 한 문장 요약

Verteporfin은 광역학 요법에 쓰이는 광감작제로, 한국 허가 자료의 제품은 주사제(비쥬다인주사)입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). 다만 이번 데이터에서는 허가 적응증 본문이 링크로만 제공되어 구체적인 내용을 확인하지 못했습니다.
TxGNN 모델은 **핵 DNA 이상에 의한 미토콘드리아 산화적 인산화 장애**에 효과가 있을 수 있다고 예측합니다.
그러나 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**이며 모델 예측만 있는 상태입니다.

<!-- review:begin kr-lic-20261201s-verteporfin-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Verteporfin은 광역학 요법에 쓰이는 광감작제로, 한국에서 주사제(비쥬다인주사)로 허가·시판되고 있습니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-verteporfin-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 다음 환자의 광역학요법(Photodynamic Therapy) 1. 연령 관련 황반변성(age-related macular degeneration)에 의한 주로 전형적이거나 또는 잠재적 타입의황반하 맥락막 신생혈관(subfoveal choroidal… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200307797/EE)) |
| 예측 신규 적응증 | 핵 DNA 이상에 의한 미토콘드리아 산화적 인산화 장애 (Mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies) |
| TxGNN 예측 점수 | 0.9949 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Verteporfin의 작용 기전(비공식 번역): “DNA 억제제”. 영어 원문: "DNA inhibitor" ([ChEMBL CHEMBL5314346 (verteporfin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL5314346), CC BY-SA 3.0; 확인일 2026-11-19). 알려진 정보에 따르면 Verteporfin은 벤조포르피린 유도체 광감작제입니다. 빛으로 활성화되면 활성산소종(ROS)이 생성되어 국소 혈관이 폐쇄되며, 이 원리로 광역학 요법에 사용됩니다. 전임상 연구에서는 빛 활성화 없이도 YAP-TEAD 전사 복합체를 억제할 수 있음이 보고되었습니다.

그러나 이 두 기전 모두 핵 DNA 이상에 의한 산화적 인산화(OXPHOS) 결손과의 연결은 입증되지 않았습니다. 예측 점수가 높은 것은 TxGNN 모델(딥러닝)이 관련 질환 간에 학습한 유사성을 반영한 결과일 수 있으며, 생물학적 근거는 아닙니다.

오히려 빛으로 생성되는 ROS가 미토콘드리아 기능 이상을 악화시킬 가능성이 있습니다. 또한 전신 질환인 미토콘드리아 질환은 국소 광역학 치료에 적합하지 않습니다. 이러한 우려는 추정 단계이며 검증되지 않았습니다.

<!-- review:begin kr-lt-20261225-verteporfin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Verteporfin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01846273](https://clinicaltrials.gov/study/NCT01846273) | Visual Outcome in Patients With Symptomatic Macular Polypoidal Choroidal Vasculopathy (PCV) Treated With Either Ranibizumab as Monotherapy or Combined… | Phase 4 | Completed | 321 | Novartis Investigative Site | 2013-08-07 – 2017-03-02 |
| [NCT00674323](https://clinicaltrials.gov/study/NCT00674323) | Efficacy and Safety of Verteporfin Added to Ranibizumab in the Treatment of Symptomatic Macular Polypoidal Choroidal Vasculopathy | Phase 4 | Completed | 61 | Novartis Investigative Site | 2008-04 |
| [NCT01922102](https://clinicaltrials.gov/study/NCT01922102) | Efficacy and Safety of Ranibizumab 0.5 vs Verteporfin PDT in Patients With Visual Impairment Due to Choroidal Neovascularization Secondary to Patholog… | Phase 3 | Completed | 457 | Novartis Investigative Site | 2013-09-11 – 2016-09-14 |
| [NCT01217944](https://clinicaltrials.gov/study/NCT01217944) | Efficacy and Safety of Ranibizumab in Patients With Visual Impairment Due to Choroidal Neovascularization Secondary to Pathologic Myopia | Phase 3 | Completed | 277 | Novartis Investigative Site | 2010-10 – 2012-08 |
| [NCT01325181](https://clinicaltrials.gov/study/NCT01325181) | Ranibizumab Versus Low-fluence Photodynamic Therapy in the Treatment of Chronic Central Serous Chorioretinopathy | Phase 1/2 | Completed | 34 | • Department of Ophthalmology, Seoul National University College of Medicine | 2009-07 – 2012-09 |
| [NCT01360151](https://clinicaltrials.gov/study/NCT01360151) | Aqueous Humor Level of Cytokines in Polypoidal Choroidal Vasculopathy and Change of Cytokines After Photodynamic Therapy | N/A | Unknown | 16 | Won Ki Lee | 2011-02 – 2011-05 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 6건이 확인되었고 그중 6건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-verteporfin-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200307797 | 비쥬다인주사(베르테포르핀) | 무색투명한 바이알에 암녹색의 동결건조 분말이 든 주사제 | 디케이에스에이치코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200307797/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-verteporfin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Verteporfin의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M091377]베르테포르핀 | 1 |
| 업체 | 디케이에스에이치코리아(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-verteporfin-1 -->

## 안전성 고려사항

- **지식 그래프상 금기 질환**: 유전성 포르피린증, 포르피린 대사 질환, 포르피린증, 간 질환, 담낭 질환. 이는 허가사항 본문이 아니라 TxGNN 지식 그래프(PrimeKG)의 약물-질환 금기 연결에서 가져온 정보입니다.
- **약물 상호작용**: 데이터상 총 100건이 확인되었으며, 아래는 그중 일부입니다. 대부분 중등도(Moderate)입니다.
  - 테트라사이클린계: Doxycycline, Tetracycline, Minocycline (외용 포함)
  - 설포닐유레아계 혈당강하제: Chlorpropamide, Glimepiride, Glipizide, Glyburide, Tolazamide, Acetohexamide, Tolbutamide
  - 기타: Acetylsalicylic acid, Levofloxacin, Mannitol, Sulfasalazine, Beta carotene, Papaverine
  - 경미(Minor): Polymyxin B

허가사항의 경고 및 금기 항목은 반드시 식약처 허가사항을 직접 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 점수는 높지만 지지하는 임상시험과 문헌이 전혀 없으며, 기전적 연결도 확인되지 않았습니다. 광 활성화로 생성되는 ROS가 미토콘드리아 기능 이상을 악화시킬 수 있고, 전신 질환에 국소 광역학 치료를 적용하기도 어렵습니다.

**진행하려면 필요한 것:**
- 식약처 허가사항(경고·금기 포함) 원문 확보 및 분석
- 상세한 작용 기전(MOA) 데이터 확보 (DrugBank 조회)
- 미토콘드리아 OXPHOS 결손 모델에서의 전임상 근거 (YAP-TEAD 억제 등 빛 비의존적 기전 포함)
- 투여 경로 적합성 평가 (현재 평가 보류 상태)
- 관련 임상시험 및 문헌 재검색

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL5314346 (verteporfin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL5314346) |
| 2026-12-01 | „허가·시판되고 있음“ → 허가 자료의 제품 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 6건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

