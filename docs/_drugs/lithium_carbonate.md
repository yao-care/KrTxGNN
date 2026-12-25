---
layout: default
title: Lithium Carbonate
parent: 모델 예측만 (L5)
nav_order: 481
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Lithium Carbonate: 예측 신규 적응증 가성무형성증 (Pseudoachondroplasia) (근거 수준 L5). 기존 적응증: 조증·조울증의 치료 및 예방적 유지치료"
monitor_inn: "LITHIUM CARBONATE"
predicted_indications: ["pseudoachondroplasia", "acromesomelic dysplasia, Hunter-Thompson type", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachyolmia", "myosclerosis", "brachyolmia-amelogenesis imperfecta syndrome", "brachydactyly-syndactyly syndrome", "Behr syndrome", "WHIM syndrome", "combined immunodeficiency due to moesin deficiency"]
---

# Lithium Carbonate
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

## 탄산리튬: 허가 적응증 정보 미확인에서 가성무형성증(Pseudoachondroplasia)으로
{: .text-alpha }

## 한 문장 요약

탄산리튬(Lithium Carbonate)은 한국에서 허가를 받아 시판 중인 약물이지만(허가 건수와 상태는 빠른 개요 참조), 이번 데이터에는 허가 적응증의 본문 내용이 포함되어 있지 않습니다.
TxGNN 모델은 **가성무형성증(Pseudoachondroplasia)**에 효과가 있을 수 있다고 예측하며, 예측 점수는 매우 높습니다(0.9998).
그러나 이를 지지하는 **임상시험은 0건**이고, 1순위 질환에 대한 **문헌도 0건**이어서 모델 예측 수준의 근거에 머물러 있습니다.

<!-- review:begin kr-lic-20261124c-lithium_carbonate-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “탄산리튬(Lithium Carbonate)은 한국에서 4건의 단일제 허가를 받아 시판 중인 약물이지만, 이번 데이터에는 허가 적응증의 본문 내용이 포함되어 있지 않습니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-lithium_carbonate-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 조증·조울증의 치료 및 예방적 유지치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201507389/EE)) |
| 예측 신규 적응증 | 가성무형성증 (Pseudoachondroplasia) |
| TxGNN 예측 점수 | 0.9998 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 4건 / 전체 4건) |
| 허가증 수 | 4건 (유효 4건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Lithium Carbonate의 작용 기전(비공식 번역): “이노시톨-1(또는 4)-모노포스파타제 1 억제제; 글리코겐 합성효소 키나아제-3 억제제”. 영어 원문: "Inositol-1(or 4)-monophosphatase 1 inhibitor; Glycogen synthase kinase-3 inhibitor" ([ChEMBL CHEMBL1200826 (lithium carbonate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200826), CC BY-SA 3.0; 확인일 2026-12-01). 일반적으로 리튬은 GSK-3β를 억제하고 Wnt/β-catenin 신호전달을 조절하는 것으로 알려져 있으며, 이론적으로는 연골세포 생물학에 영향을 줄 수 있습니다.

가성무형성증은 COMP 유전자 변이로 소포체 스트레스와 연골세포 사멸이 일어나는 질환입니다. 리튬과 이 질환을 직접 연결하는 경로는 이번 데이터에서 확인되지 않았습니다. 따라서 높은 TxGNN 점수는 계산 모델의 예측일 뿐, 기전상 타당성이 검증된 것은 아닙니다.

참고로 2~7순위 예측도 대부분 골격 이형성증 계열(말단중간부 이형성증 Hunter-Thompson형, 단완증 등)이며, 마찬가지로 임상 또는 문헌 근거가 없습니다. 이후 순위에는 Behr 증후군, WHIM 증후군, 모에신 결핍 복합면역결핍증이 포함됩니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 1순위 예측 질환(가성무형성증)에 대한 관련 문헌이 없습니다.

참고로 6순위 예측인 단완증-법랑질형성부전 증후군에서 검색된 1편은 유전성 골격 질환 치료 전반을 다룬 일반 리뷰이며, 리튬에 특화된 근거는 아닙니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [31888683](https://pubmed.ncbi.nlm.nih.gov/31888683/) | 2019 | Review | Orphanet J Rare Dis | 유전성 골격 질환의 치료 환경 변화를 개괄한 리뷰 (6순위 예측 질환 관련, 리튬 특이적 근거 아님) |

<!-- review:begin kr-lt-20261225-lithium_carbonate-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Lithium Carbonate을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00926835](https://clinicaltrials.gov/study/NCT00926835) | Effect of Antidepressants on the Treatment for Korean Major Depressive Disorder Patients | Phase 4 | Terminated | 692 | Clinical research center for depression | 2009-05 – 2015-07 |
| [NCT01254721](https://clinicaltrials.gov/study/NCT01254721) | A Comparison of the Effectiveness of Seroquel XR and Seroquel XR Plus Lithium in Patients With Acute Bipolar Mania: An Open-label, Randomized, Paralle… | Phase 4 | Terminated | 131 | Research Site | 2010-12 – 2012-10 |
| [NCT01543724](https://clinicaltrials.gov/study/NCT01543724) | Neural Correlates for Therapeutic Mechanisms of Lithium in Bipolar Disorder | Phase 4 | Withdrawn | 0 | Seoul National University Hospital | 2015-06-01 – 2017-12-31 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 3건이 확인되었고 그중 3건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-lithium_carbonate-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201507389 | 명인탄산리튬정150밀리그램 | 분홍색의 원형 정제 | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201507389/EE) | 유효 |
| 198500718 | 환인탄산리튬정 | 황색의 원형정제 | 환인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500718/EE) | 유효 |
| 198500638 | 명인탄산리튬정300밀리그램 | 연두색의 원형 정제 | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500638/EE) | 유효 |
| 197300172 | 리단정(탄산리튬) | 흰색 또는 거의 흰색의 정제 | 부광약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197300172/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-lithium_carbonate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Lithium Carbonate의 자료에는 허가 4건이 있고, 그중 4건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040628]탄산리튬 | 4 |
| 업체 | 명인제약(주) | 2 |
| 업체 | 환인제약(주) | 1 |
| 업체 | 부광약품(주) | 1 |
| 제형 구성 | 단일제 | 4 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 4건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-lithium_carbonate-1 -->

## 안전성 고려사항

허가사항 기반의 경고 및 금기 정보는 이번 데이터에 포함되어 있지 않으므로 허가사항을 참조하세요.

- **지식 그래프 기반 금기 질환** (허가 문구가 아닌 모델 지식 그래프의 약물-질환 관계): 신장 질환, 요관 농양, 인지 장애, 갑상선기능저하증, 점액부종, 선천성 갑상선기능저하증, 건선, 유사건선, 심장 돌연사, 심장 전도 질환, 요붕증(신경뇌하수체성·중추성 포함)
- **약물 상호작용**: 총 100건이 조회되었으며, 그중 일부를 아래에 정리했습니다.
  - **주요(Major)**: Bupropion, Lorcaserin
  - **중등도(Moderate)**: Acarbose, Famotidine, Albiglutide, Alogliptin, Metformin, Pioglitazone, Loperamide, Mesalazine, Morphine, Balsalazide, Metronidazole, Canagliflozin, Chlorpropamide, Potassium citrate, Clarithromycin
  - **경미(Minor)**: Doxycycline, Epinephrine, Acetylsalicylic acid
- 리튬은 치료 범위가 좁은 약물로 알려져 있어, 신규 적응증을 검토할 때는 혈중 농도 모니터링과 기형 유발 가능성(특히 사지·골격 질환 관련) 검토가 필요합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
가성무형성증을 포함한 상위 10개 예측 모두 임상시험과 직접 문헌이 없는 모델 예측(L5)입니다. 리튬과 해당 질환 사이의 기전적 연결도 이론적 추정에 불과하며, 허가 적응증과 안전성 정보도 아직 확보되지 않았습니다.

**진행하려면 필요한 것:**
- 한국 허가사항(적응증, 경고, 금기)의 본문 확보 및 분석
- 상세한 약물 작용 기전(MOA) 데이터 보완
- 가성무형성증 등 예측 질환에 대한 리튬 관련 전임상·기전 연구 문헌 조사
- 골격 질환 환자에서의 리튬 안전성(신기능, 갑상선, 심장 전도, 기형 유발성) 평가 계획

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-12-01 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL1200826 (lithium carbonate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200826) |
| 2026-11-24 | 단일·복합 표기: “탄산리튬(Lithium Carbonate)은 한국에서 4건의 단일제 허가…” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 4건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 3건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

