---
layout: default
title: Erythromycin
parent: 모델 예측만 (L5)
nav_order: 317
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Erythromycin: 예측 신규 적응증 점상 상피성 각결막염 (punctate epithelial keratoconjunctivitis) (근거 수준 L5). 기존 적응증: 확인 불가 (허가 적응증이 문서 링크로만 제공되어 구체적 내용을 확인할 수 없음)"
monitor_inn: "ERYTHROMYCIN"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "exposure keratitis", "lymphogranuloma venereum", "necrotizing ulcerative gingivitis"]
---

# Erythromycin
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **4** 건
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

## Erythromycin: 국소 제형 항생제에서 점상 상피성 각결막염으로
{: .text-alpha }

## 한 문장 요약

Erythromycin은 마크로라이드계 항생제로, 한국에서는 대화제약의 겔 제제(수출용)로 허가되어 있습니다.
TxGNN 모델은 **점상 상피성 각결막염(punctate epithelial keratoconjunctivitis)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 임상시험은 없고 간접적인 문헌이 **1편** 있을 뿐입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 확인 불가 (허가 적응증이 문서 링크로만 제공되어 구체적 내용을 확인할 수 없음) |
| 예측 신규 적응증 | 점상 상피성 각결막염 (punctate epithelial keratoconjunctivitis) |
| TxGNN 예측 점수 | 0.9989 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 허가되었으나 미시판 (수출용 허가만 유효: 5건 / 전체 5건) |
| 허가증 수 | 5건 (국내 0건 · 유효 0건 / 수출용 5건 · 유효 5건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Erythromycin 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “에리스로마이신은 감수성 미생물의 50S 리보솜 소단위에 결합하여 단백질 합성을 억제함으로써 작용한다. 핵산 합성에는 영향을 미치지 않는다.” 영어 원문: "Erythromycin acts by inhibition of protein synthesis by binding 50S ribosomal subunits of susceptible organisms. It does not affect nucleic acid synthesis." ([DailyMed: Ery-Tab (erythromycin) prescribing information, Arbor Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fda44eb6-7901-4b80-ba0b-216f6cacf3fd), 버전 2018-12-04; 확인일 2026-11-19). 알려진 정보에 따르면 erythromycin은 항균 및 항염 작용을 가진 마크로라이드계 항생제이며, 세균 50S 리보솜 소단위를 억제하는 것으로 알려져 있습니다. 안과에서는 국소 erythromycin이 안구 표면 감염과 안검염 관련 질환에 사용됩니다.

점상 상피성 각결막염은 안검염에 이차적으로 생기는 경우가 있어, 마크로라이드의 항균·항염 작용이 기전상 도움이 될 가능성이 있습니다. 다만 연결된 문헌은 소아 만성 안검각결막염의 진단과 치료를 다룬 리뷰 1편뿐이며, 이 질환 자체에 대한 직접적인 입증은 아닙니다. 매우 높은 TxGNN 점수는 어디까지나 모델 예측입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [11495307](https://pubmed.ncbi.nlm.nih.gov/11495307/) | 2001 | Review | Journal of Pediatric Ophthalmology and Strabismus | 소아 만성 안검각결막염의 병력, 증상, 임상 징후 및 치료를 설명 |

<!-- review:begin kr-lt-20261225-erythromycin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Erythromycin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01401179](https://clinicaltrials.gov/study/NCT01401179) | Antibiotics Study in Preterm Premature Rupture of the Membranes | Phase 3 | Completed | 101 | Samsung Medical center | 2005-04 – 2010-04 |
| [NCT05579366](https://clinicaltrials.gov/study/NCT05579366) | Rinatabart Sesutecan (Rina-S, PRO1184, GEN1184) for Advanced Solid Tumors (GCT1184-01/ PRO1184-001) | Phase 1/2 | Recruiting | 952 | Korea Institute of Radiological and Medical Sciences · Korea University Anam Hospital | 2022-12-07 – 2029-03 |
| [NCT01659619](https://clinicaltrials.gov/study/NCT01659619) | Effect of Erythromycin Before Endoscopy of Patients With Subtotal Gastrectomy (STG), High Risk of Gastric Stasis | Phase 2 | Completed | 114 | Seoul St. Mary hospital | 2012-04 – 2012-10 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 3건이 확인되었고 그중 3건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-erythromycin-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199901996 | 퓨어겔(수출용)(수출명:ERYTACNE) | 전질이 고른 흰색~연한노란색의 불투명한 겔 | 대화제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199901996/EE) | 유효 |

위 표는 허가 5건 중 1건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-erythromycin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Erythromycin의 자료에는 허가 5건이 있고, 그중 5건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M051617]트레티노인\|[M223129]에리트로마이신 | 3 |
| 주성분 (MFDS 원문) | [M223130]에리트로마이신스테아르산염 | 1 |
| 주성분 (MFDS 원문) | [M088250]이소트레티노인\|[M223129]에리트로마이신 | 1 |
| 업체 | 대화제약(주) | 1 |
| 업체 | 신풍제약(주) | 1 |
| 업체 | 아주약품(주) | 1 |
| 업체 | (주)에이프로젠바이오로직스 | 1 |
| 업체 | (주)제뉴파마 | 1 |
| 제형 구성 | 복합제 | 4 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 5건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-erythromycin-1 -->

## 안전성 고려사항

- **약물 상호작용**: 데이터 조회 결과 총 100건이 확인되었으며, 주요 항목은 다음과 같습니다.
  - **Major**: Loperamide, Clarithromycin
  - **Moderate**: Famotidine, Hydrocortisone, Pioglitazone, Alosetron, Aprepitant, Triamcinolone, Dexamethasone, Betamethasone, Budesonide, Cimetidine 등
  - **Minor**: Amoxicillin
- **지식 그래프 기반 금기 질환**(허가 문서가 아닌 TxGNN 지식 그래프의 약물-질환 금기 연결): QT 연장 증후군(가족성 포함), torsades de pointes, 포르피린증, 신장 질환, 간 질환, 담낭 질환, 혈액 질환, 박탈성 피부염, *Clostridium difficile* 대장염, 중증 근무력증, 청각 장애 등. 이는 허가사항의 공식 금기가 아니므로 참고용입니다.

허가사항의 경고 및 금기는 허가 문서에서 확인해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
점상 상피성 각결막염에 대한 직접적인 임상시험이나 문헌이 없고, 간접적인 리뷰 1편만 있어 근거 수준은 L4입니다. 또한 허가 적응증과 경고·금기 정보를 확인하지 못해 안전성 검토 단계로 넘어갈 수 없습니다.

**진행하려면 필요한 것:**
- MFDS 허가사항(적응증, 경고, 금기) 문서 확보 및 분석
- 작용 기전(MOA) 데이터 보완 (DrugBank 조회)
- 점상 상피성 각결막염 또는 안검염 관련 안구 질환에서 erythromycin 국소 제형을 평가한 임상 연구 탐색
- 현재 허가 제형(수출용 겔)과 안과용 제형 간의 투여 경로 적합성 검토

---

**참고: 다른 예측 적응증 (TxGNN 점수 순)**

| 순위 | 예측 적응증 | TxGNN 점수 | 근거 수준 | 비고 |
|-----|-----------|-----------|---------|------|
| 3 | 노출성 각막염 | 0.9950 | L5 | 연결된 문헌이 대부분 무관 (Hold) |
| 4 | 성병성 림프육아종 (LGV) | 0.9905 | L4 | 클라미디아 감염에 대한 마크로라이드의 활성과 역사적 사용을 다룬 리뷰 다수. 1차 치료는 doxycycline이며 erythromycin은 대체 요법 (추가 연구 과제) |
| 5 | 괴사성 궤양성 치은염 | 0.9900 | L5 | 1950~80년대 오래된 보고뿐 (Hold) |

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Ery-Tab (erythromycin) prescribing information, Arbor Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fda44eb6-7901-4b80-ba0b-216f6cacf3fd) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 5건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 3건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

