---
layout: default
title: Dacarbazine
parent: 모델 예측만 (L5)
nav_order: 246
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Dacarbazine: 예측 신규 적응증 상부 기도·소화관 종양 (Upper Aerodigestive Tract Neoplasm) (근거 수준 L5). 기존 적응증: 악성흑색종, 호지킨병, 평활근육종을 포함한 연조직육종"
monitor_inn: "DACARBAZINE"
predicted_indications: ["upper aerodigestive tract neoplasm"]
---

# Dacarbazine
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

## Dacarbazine: 허가 적응증 확인 불가에서 상부 기도·소화관 종양으로
{: .text-alpha }

## 한 문장 요약

Dacarbazine은 알킬화 계열 세포독성 항암제로, 한국에서 단일 성분 주사제로 허가·시판 중입니다. 다만 허가 적응증 본문은 이 보고서용으로 수집된 데이터에 포함되지 않았습니다.
TxGNN 모델은 **상부 기도·소화관 종양(Upper Aerodigestive Tract Neoplasm)**에 효과가 있을 것으로 예측합니다(예측 점수 0.9926).
그러나 등록된 임상시험은 **0건**이며, 수집된 **20편의 문헌**은 대부분 흑색종, 수질성 갑상선암, 호지킨 림프종 등 다른 질환에 관한 간접 근거입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 악성흑색종, 호지킨병, 평활근육종을 포함한 연조직육종 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199601509/EE)) |
| 예측 신규 적응증 | 상부 기도·소화관 종양 (Upper Aerodigestive Tract Neoplasm) |
| TxGNN 예측 점수 | 0.9926 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Dacarbazine의 작용 기전(비공식 번역): “DNA 억제제”. 영어 원문: "DNA inhibitor" ([ChEMBL CHEMBL476 (dacarbazine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL476), CC BY-SA 3.0; 확인일 2026-11-19). 알려진 정보에 따르면 Dacarbazine은 간에서 대사 활성화되는 전구약물(prodrug)로, 활성 메틸화 물질(MTIC)이 DNA를 메틸화하여 빠르게 분열하는 세포에 독성을 나타내는 알킬화제입니다.

이런 일반적인 세포독성 효과는 상부 기도·소화관의 편평상피성 또는 점막 종양에도 이론상 적용될 수 있습니다. 그러나 이를 직접 뒷받침하는 근거는 없습니다. 높은 TxGNN 점수는 컴퓨터 예측일 뿐입니다.

수집된 문헌은 관련은 있지만 서로 다른 질환을 다룹니다. 흑색종(점막 전이와 두경부 침범 포함), 수질성 갑상선암(Dacarbazine + 5-FU), 두경부 악성 부신경절종, 두경부 호지킨 림프종(Dacarbazine은 ABVD 요법의 구성 약물)이 그 예입니다. 이들은 간접 신호일 뿐 상부 기도·소화관 암에 대한 효능을 입증하지 못합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

관련성이 비교적 높은 순서로 정리했습니다. 직접 근거는 없으며 모두 간접 근거입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [41481311](https://pubmed.ncbi.nlm.nih.gov/41481311/) | 2026 | RCT (Phase 3) | JAMA Oncol | 말단 흑색종 1차 치료에서 Toripalimab과 Dacarbazine 비교. Dacarbazine은 대조군이며 목표 적응증이 아님 |
| [7826911](https://pubmed.ncbi.nlm.nih.gov/7826911/) | 1994 | 임상연구 (소규모) | Ann Oncol | 진행성 수질성 갑상선암에서 Dacarbazine + 5-FU 화학요법 |
| [31621203](https://pubmed.ncbi.nlm.nih.gov/31621203/) | 2019 | 전향적 관찰연구 | Cancer Med | 두경부 점막 흑색종에서 탄소이온 방사선치료와 DAV(Dacarbazine, Nimustine, Vincristine) 병용 |
| [11815960](https://pubmed.ncbi.nlm.nih.gov/11815960/) | 2002 | 전임상 (마우스) | Cancer | 수질성 갑상선암 이종이식 모델에서 방사면역치료와 Dacarbazine 병용 효과 |
| [20564093](https://pubmed.ncbi.nlm.nih.gov/20564093/) | 2010 | 후향적 코호트 | Cancer | 두경부 부위를 침범한 호지킨 림프종의 특징과 예후 |
| [34654328](https://pubmed.ncbi.nlm.nih.gov/34654328/) | 2024 | 단일기관 증례군 | Ear Nose Throat J | 두경부 악성 부신경절종 6례의 임상병리 특징과 치료 |
| [20627492](https://pubmed.ncbi.nlm.nih.gov/20627492/) | 2010 | Review | Clin Oncol | 수질성 갑상선암의 진단과 치료 |
| [12113649](https://pubmed.ncbi.nlm.nih.gov/12113649/) | 2002 | Review | Am J Clin Dermatol | 흑색종 관리의 최신 개념 |
| [20138008](https://pubmed.ncbi.nlm.nih.gov/20138008/) | 2010 | Review | Transfus Apher Sci | HIV 감염과 호지킨 림프종 |
| [12845209](https://pubmed.ncbi.nlm.nih.gov/12845209/) | 2003 | 증례 | Onkologie | 흑색종의 식도·위·방광·편도 점막 전이 |

<!-- review:begin kr-lt-20261225-dacarbazine-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Dacarbazine을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01712490](https://clinicaltrials.gov/study/NCT01712490) | A Frontline Therapy Trial in Participants With Advanced Classical Hodgkin Lymphoma | Phase 3 | Completed | 1334 | Goyang-si · Hwasun-gun · Seocho-gu 외 5곳 | 2012-11-09 – 2026-02-02 |
| [NCT01327885](https://clinicaltrials.gov/study/NCT01327885) | Phase 3 Study to Compare the Efficacy and Safety of Eribulin With Dacarbazine in Subjects With Soft Tissue Sarcoma | Phase 3 | Completed | 452 | Daejeon · Seongnam · Seoul | 2011-03-10 – 2016-08-10 |
| [NCT01763164](https://clinicaltrials.gov/study/NCT01763164) | Study Comparing the Efficacy of MEK162 Versus Dacarbazine in Unresectable or Metastatic NRAS Mutation-positive Melanoma | Phase 3 | Completed | 402 | Asan Medical Center - PPDS · Samsung Medical Center - PPDS · Seoul National University Hospital 외 1곳 | 2013-07-12 – 2019-06-04 |
| [NCT03407144](https://clinicaltrials.gov/study/NCT03407144) | Safety and Efficacy of Pembrolizumab (MK-3475) in Children and Young Adults With Classical Hodgkin Lymphoma (MK-3475-667/KEYNOTE-667) | Phase 2 | Active Not Recruiting | 340 | Severance Hospital Yonsei University Health System ( Site 0221) · Samsung Medical Center ( Site 0222) | 2018-04-09 – 2027-02-12 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 4건이 확인되었고 그중 4건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-dacarbazine-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199601509 | 디티아이주(다카르바진)(수출명:DTIC-VHBforinjection100mg) | 흰색 또는 미황색의 동결건조 분말이 든 갈색 바이알 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199601509/EE) | 유효 |
| 199601511 | 디티아이주200밀리그람(다카르바진)(수출명:DTIC-VHBforinjection,Duticinforinjection) | 흰색 또는 미황색의 동결건조 분말이 든 갈색 바이알 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199601511/EE) | 유효 |

<!-- licenses:end -->

두 제품 모두 한국유나이티드제약(주)의 제품입니다(허가 건수와 상태는 빠른 개요와 위 표 참조).

<!-- review:begin kr-lic-20261124c-dacarbazine-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “두 제품 모두 한국유나이티드제약(주)의 단일 성분 제제이며 유효 상태입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-dacarbazine-1 -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 약물 (알킬화제) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요. 참고로 지식그래프상 혈소판감소증, 백혈구감소증, 빈혈이 금기 관련 질환으로 연결되어 있습니다. |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요. |
| 모니터링 항목 | CBC, 간기능, 신기능 (지식그래프상 금기 관련 질환에 근거) |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

<!-- review:begin kr-lf-20261225-dacarbazine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Dacarbazine의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M086213]다카르바진 | 2 |
| 업체 | 한국유나이티드제약(주) | 2 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-dacarbazine-1 -->

## 안전성 고려사항

- **지식그래프상 금기 관련 질환**: 신장 질환, 간 질환, 담낭 질환, 혈소판감소증, 빈혈, 대적혈구성 빈혈, 백혈구감소증, 간정맥 혈전증, 버드-키아리 증후군, 농뇨관(pyoureter). 이는 라벨 문구가 아니라 지식그래프(PrimeKG)의 약물-질환 연결에서 나온 정보입니다.
- **약물 상호작용**: 총 100건이 조회되었습니다. 등급이 확인된 항목은 다음과 같습니다.
  - 중등도(Moderate): Naltrexone
  - 경미(Minor): Levofloxacin
  - 등급 미상: Pantoprazole, Morphine, Metformin, Omeprazole, Palonosetron, Rosiglitazone, Lansoprazole, Vancomycin, Prednisone, Simvastatin 등

허가사항의 경고·금기 정보는 이번 데이터에 포함되지 않았으므로 허가사항을 직접 확인해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 높지만 임상시험이 없고, 문헌은 흑색종, 수질성 갑상선암, 호지킨 림프종 등 다른 질환에 관한 간접 근거뿐입니다. 근거 수준은 L4(기전 수준)에 머뭅니다. 허가 적응증 본문과 허가사항의 경고·금기 정보도 확보되지 않아 안전성 검토 단계로 넘어갈 수 없습니다.

**진행하려면 필요한 것:**
- 식약처(MFDS) 허가사항 PDF에서 적응증, 경고, 금기 정보 확보 (필수)
- DrugBank 등에서 상세 작용 기전(MOA) 데이터 확보
- 상부 기도·소화관 종양에 대한 Dacarbazine 단독 또는 병용요법의 직접 근거(임상시험, 후향 연구) 탐색
- 현재 표준치료 대비 Dacarbazine의 기대 이점 평가
- 간·신장 기능 이상과 혈액학적 이상이 있는 환자에 대한 안전성 모니터링 계획 수립

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL476 (dacarbazine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL476) |
| 2026-11-24 | 단일·복합 표기: “두 제품 모두 한국유나이티드제약(주)의 단일 성분 제제이며 유효 상태입니…” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 4건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

