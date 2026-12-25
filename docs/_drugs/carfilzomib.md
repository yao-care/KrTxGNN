---
layout: default
title: Carfilzomib
parent: 모델 예측만 (L5)
nav_order: 185
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Carfilzomib: 예측 신규 적응증 CMM7 (피부 악성 흑색종 아형으로 추정되나 명칭이 모호함) (근거 수준 L5). 기존 적응증: 이전에 한 가지 이상의 치료를 받은 다발성골수종 환자의 치료를 위한 다음 약물과의 병용요법: •…"
monitor_inn: "CARFILZOMIB"
predicted_indications: ["CMM7", "pediatric leptomeningeal melanoma", "epithelioid cell uveal melanoma", "vulvar melanoma (disease)", "melanoma"]
---

# Carfilzomib
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **5** 건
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

## Carfilzomib: 다발골수종에서 CMM7로
{: .text-alpha }

## 한 문장 요약

Carfilzomib은 비가역적 프로테아좀 억제제로, 한국에서 키프롤리스주(암젠코리아)로 허가되어 시판 중입니다. TxGNN 모델은 **흑색종(Melanoma)**에 효과가 있을 수 있다고 예측하지만, 현재 **임상시험은 0건**이며 **전임상·in silico 중심 문헌 4편**만 있어 근거는 매우 제한적입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 이전에 한 가지 이상의 치료를 받은 다발성골수종 환자의 치료를 위한 다음 약물과의 병용요법: • 레날리도마이드 및 덱사메타손 또는 • 덱사메타손 또는 • 다라투무맙 및 덱사메타손 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201701541/EE)) |
| 예측 신규 적응증 | CMM7 (피부 악성 흑색종 아형으로 추정되나 명칭이 모호함) |
| TxGNN 예측 점수 | 0.9937 |
| 근거 수준 | L5 (CMM7 기준) |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

참고: 상위 5개 예측은 모두 흑색종 계열입니다 (CMM7, 소아 연수막 흑색종, 상피양 세포 포도막 흑색종, 외음부 흑색종, 흑색종). 문헌 근거가 있는 항목은 5순위 "흑색종(점수 0.9903)"뿐이며, 이 항목의 근거 수준은 L4입니다. 아래 근거 섹션은 이 항목을 기준으로 작성했습니다.

| 순위 | 예측 질환 | 예측 점수 | 근거 수준 |
|------|----------|----------|----------|
| 1 | CMM7 | 0.9937 | L5 |
| 2 | 소아 연수막 흑색종 | 0.9930 | L5 |
| 3 | 상피양 세포 포도막 흑색종 | 0.9923 | L5 |
| 4 | 외음부 흑색종 | 0.9919 | L5 |
| 5 | 흑색종 | 0.9903 | L4 |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Carfilzomib 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “카르필조밉은 테트라펩티드 에폭시케톤 프로테아좀 억제제로, 26S 프로테아좀 내의 단백질 분해 핵심 입자인 20S 프로테아좀의 N-말단 트레오닌 함유 활성 부위에 비가역적으로 결합한다. 카르필조밉은 시험관 내에서 고형 종양 세포 및 혈액 종양 세포에 대해 항증식 활성 및 세포자멸사 촉진 활성을 나타냈다.” 영어 원문: "Carfilzomib is a tetrapeptide epoxyketone proteasome inhibitor that irreversibly binds to the N-terminal threonine-containing active sites of the 20S proteasome, the proteolytic core particle within the 26S proteasome. Carfilzomib had antiproliferative and proapoptotic activities in vitro in solid and hematologic tumor cells." ([DailyMed: Kyprolis (carfilzomib) prescribing information, Onyx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ea66eb30-e665-4693-99a1-a9d3b4bbe2d6), 버전 2025-06-18; 확인일 2026-11-19). 알려진 정보에 따르면 carfilzomib은 비가역적 프로테아좀 억제제로, 단백질 분해 경로를 차단해 종양세포에 단백질 독성 스트레스와 세포사멸(apoptosis)을 유도합니다. 이 기전이 흑색종에도 적용될 가능성이 이론적으로 제기됩니다.

전임상 연구(PMID 33671902)에서는 carfilzomib과 bortezomib 병용이 B16-F1 마우스 흑색종 세포에서 세포사멸을 증가시켰고, caspase 3, 8, 9, 12 활성화가 관찰되었습니다. 이는 흑색종의 프로테아좀 의존성을 시사하지만, 인간 흑색종 모델이나 임상 데이터는 없습니다.

세부 아형별로는 한계가 더 큽니다. 포도막 흑색종은 GNAQ/GNA11 변이가 주도하는 질환으로 피부 흑색종과 생물학적으로 달라 외삽이 정당화되지 않습니다. 소아 연수막 흑색종은 carfilzomib의 중추신경계 투과 데이터가 없고 소아 데이터도 없습니다. 외음부 흑색종은 점막 흑색종 특이 데이터가 없습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [33671902](https://pubmed.ncbi.nlm.nih.gov/33671902/) | 2021 | 시험관내 전임상 | Biology | Carfilzomib+bortezomib 병용이 B16-F1 흑색종 세포에서 caspase 활성화를 통한 세포사멸 증가 |
| [36134605](https://pubmed.ncbi.nlm.nih.gov/36134605/) | 2023 | In silico | J Biomol Struct Dyn | 여러 암종(흑색종 포함)의 키나아제 표적에 대한 분자 도킹 기반 약물 재창출 연구 |
| [31540997](https://pubmed.ncbi.nlm.nih.gov/31540997/) | 2019 | 전임상/기전 | Mol Cancer Res | ZFAND2A 유전자가 흑색종 세포 생존 조절에 관여 (cIAP2 E3 ligase 역할) |
| [27016342](https://pubmed.ncbi.nlm.nih.gov/27016342/) | 2016 | 전임상/기전 | Matrix Biol | Bortezomib·carfilzomib이 NF-κB 경로를 통해 heparanase 발현을 증가시켜 공격적 종양 표현형 유발 |

이 문헌들은 간접적이며 가설 생성 수준입니다. 특히 마지막 연구는 프로테아좀 억제제가 오히려 공격적 종양 표현형과 연관된 변화를 일으킬 수 있음을 시사하므로 해석에 주의가 필요합니다. 일부 항목은 제목과 초록 일부만으로 검토되었습니다.

<!-- review:begin kr-lt-20261225-carfilzomib-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Carfilzomib을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01818752](https://clinicaltrials.gov/study/NCT01818752) | Phase 3 Study of Carfilzomib, Melphalan, Prednisone vs Bortezomib, Melphalan, Prednisone in Newly Diagnosed Multiple Myeloma | Phase 3 | Completed | 955 | National Cancer Center · Seoul National University Bundang Hospital · Chonnam National University Hwasun Hospital 외 9곳 | 2013-07-08 – 2016-11-04 |
| [NCT01568866](https://clinicaltrials.gov/study/NCT01568866) | Phase 3 Study With Carfilzomib and Dexamethasone Versus Bortezomib and Dexamethasone for Relapsed Multiple Myeloma Patients | Phase 3 | Completed | 929 | Gachon University Gil Medical Center · Seoul National University Bundang Hospital · Pusan National University Hospital 외 6곳 | 2012-06-20 – 2018-02-05 |
| [NCT07222761](https://clinicaltrials.gov/study/NCT07222761) | A Study to Compare Linvoseltamab Monotherapy and Linvoseltamab + Carfilzomib Combination Therapy With Standard-of-Care Combination Regimens in Adult P… | Phase 3 | Recruiting | 915 | Chonnam National University Hwasun Hospital · Seoul National University Hospital · Severance Hospital; Division of Hematology 외 4곳 | 2026-01-02 – 2034-08-23 |
| [NCT05552976](https://clinicaltrials.gov/study/NCT05552976) | A Study to Evaluate Mezigdomide in Combination With Carfilzomib and Dexamethasone (MeziKD) Versus Carfilzomib and Dexamethasone (Kd) in Participants W… | Phase 3 | Active Not Recruiting | 606 | Local Institution - 0238 · Local Institution - 0239 · Local Institution - 0240 | 2023-01-10 – 2029-07-25 |
| [NCT06152575](https://clinicaltrials.gov/study/NCT06152575) | MagnetisMM-32: A Study to Learn About the Study Medicine Called Elranatamab in People With Multiple Myeloma (MM) That Has Come Back After Taking Other… | Phase 3 | Recruiting | 542 | Seoul National University Hospital · Severance Hospital, Yonsei University Health System · Samsung Medical Center | 2024-02-08 – 2027-12-30 |
| [NCT07391657](https://clinicaltrials.gov/study/NCT07391657) | A Study Comparing AZD0120, a Dual-targeted CAR-T Against B-cell Maturation Antigen (BCMA) and CD19, Versus Standard Regimens in Participants With Rela… | Phase 3 | Recruiting | 508 | Research Site | 2026-02-23 – 2030-07-29 |
| [NCT03158688](https://clinicaltrials.gov/study/NCT03158688) | Study of Carfilzomib, Daratumumab and Dexamethasone for Patients With Relapsed and/or Refractory Multiple Myeloma. | Phase 3 | Completed | 466 | National Cancer Center · Chonnam National University Hwasun Hospital · Seoul National University Hospital 외 4곳 | 2017-06-13 – 2022-04-15 |
| [NCT06615479](https://clinicaltrials.gov/study/NCT06615479) | A Study to Compare the Efficacy and Safety of BMS-986393 Versus Standard Regimens in Adult Participants With Relapsed or Refractory and Lenalidomide-e… | Phase 3 | Recruiting | 440 | Seoul National University Hospital · Asan Medical Center · Samsung Medical Center 외 1곳 | 2025-03-12 – 2032-06-22 |
| [NCT06158841](https://clinicaltrials.gov/study/NCT06158841) | Study Assessing Activity of Intravenous (IV) Etentamig Monotherapy Versus Standard Available Therapies in Adult Participants With Relapsed or Refracto… | Phase 3 | Active Not Recruiting | 421 | Seoul National University Hospital /ID# 245491 · Samsung Medical Center /ID# 245492 · The Catholic University of Korea, Seoul St. Marys Hospital /ID# 245493 외 2곳 | 2024-05-19 – 2027-12 |
| [NCT07555938](https://clinicaltrials.gov/study/NCT07555938) | Cevostamab in Combination With Pomalidomide and Dexamethasone Versus Standard of Care in Participants With Previously Treated Multiple Myeloma | Phase 3 | Recruiting | 380 | Chonnam National University Hwasun Hospital · Seoul National University Hospital · Severance Hospital, Yonsei University Health System 외 3곳 | 2026-06-23 – 2033-01-31 |
| [NCT01302392](https://clinicaltrials.gov/study/NCT01302392) | A Study of Carfilzomib vs Best Supportive Care in Subjects With Relapsed and Refractory Multiple Myeloma | Phase 3 | Completed | 315 | Incheon · Seoul | 2010-09 – 2015-09 |
| [NCT03275285](https://clinicaltrials.gov/study/NCT03275285) | Multinational Clinical Study Comparing Isatuximab, Carfilzomib And Dexamethasone To Carfilzomib And Dexamethasone In Relapse And/Or Refractory Multipl… | Phase 3 | Completed | 302 | Investigational Site Number : 4100006 · Investigational Site Number : 4100002 · Investigational Site Number : 4100001 외 2곳 | 2017-10-25 – 2025-01-03 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 21건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-carfilzomib-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201701541 | 키프롤리스주30밀리그램(카르필조밉) | 흰색 내지 미백색의 동결건조 가루 또는 덩어리가 무색투명한 유리바이알에… | 암젠코리아유한회사 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201701541/EE) | 유효 |
| 201701540 | 키프롤리스주60밀리그램(카르필조밉) | 흰색 내지 미백색의 동결건조 가루 또는 덩어리가 무색투명한 유리바이알에… | 암젠코리아유한회사 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201701540/EE) | 유효 |

<!-- licenses:end -->

두 제품 모두 암젠코리아유한회사 제조입니다(허가 건수와 상태는 빠른 개요와 위 표 참조).

<!-- review:begin kr-lic-20261124c-carfilzomib-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “두 제품 모두 암젠코리아유한회사 제조이며 단일제로 유효 상태입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-carfilzomib-1 -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 표적치료제 (프로테아좀 억제제) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 |

<!-- review:begin kr-lf-20261225-carfilzomib-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Carfilzomib의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M263140]카르필조밉 | 2 |
| 업체 | 암젠코리아유한회사 | 2 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-carfilzomib-1 -->

## 안전성 고려사항

허가증 기반 경고·금기 정보는 확보되지 않았습니다. 상세 내용은 허가사항을 참조하세요.

- **약물 상호작용**: 총 100건이 조회되었으며, 아래는 그중 일부(20건 표시)입니다.
  - **Major(주요)**: Oxandrolone, Oxymetholone, Stanozolol, Deferiprone, Samarium (153Sm) lexidronam, 재조합 인간 항혈우병인자, Aminocaproic acid, 인간 폰빌레브란트 인자, Avatrombopag, 인간 C1-esterase 억제제, 재조합 인간 응고인자 VIIa, 인간 응고인자 X, Conestat alfa
  - **Moderate(중등도)**: Metronidazole, Naltrexone, Rosuvastatin, Simvastatin, Tinidazole, Palifermin, Strontium chloride Sr-89

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 높지만 임상시험이 없고 문헌도 마우스 세포주 중심의 전임상·in silico 수준(최고 L4)입니다. 상위 예측 질환 대부분은 근거가 전혀 없으며(L5), 예측 질환명 CMM7은 모호합니다. 또한 허가 적응증과 안전성 정보가 확보되지 않아 안전성 선별 단계로 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 허가사항 PDF 확보 및 분석 (적응증, 경고, 금기)
- DrugBank 등에서 상세 작용 기전(MOA) 데이터 보완
- CMM7 질환 식별자의 정확한 정의 확인
- 인간 흑색종 세포주·모델에서의 프로테아좀 억제 효능 전임상 검증 (아형별 구분, 포도막·점막 흑색종 별도 평가)
- 기존 흑색종 표준치료(면역항암제 등)와 비교한 필요성 및 병용 가능성 검토
- 중추신경계 투과 여부 등 약동학 데이터 확인 (연수막 질환 고려 시)
- 주요 약물 상호작용 항목에 대한 임상적 의미 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Kyprolis (carfilzomib) prescribing information, Onyx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ea66eb30-e665-4693-99a1-a9d3b4bbe2d6) |
| 2026-11-24 | 단일·복합 표기: “두 제품 모두 암젠코리아유한회사 제조이며 단일제로 유효 상태입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

