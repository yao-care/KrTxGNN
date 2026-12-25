---
layout: default
title: Posaconazole
parent: 모델 예측만 (L5)
nav_order: 615
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Posaconazole: 예측 신규 적응증 폐포자충증 (Pneumocystosis) (근거 수준 L5). 기존 적응증: 1. 다음 진균 감염증의 치료 1) 암포테리신B 또는 이트라코나졸에 불응성이거나 이들 치료제에 불내성인…"
monitor_inn: "posaconazole"
predicted_indications: ["pneumocystosis"]
---

# Posaconazole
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

## Posaconazole: 침습성 진균 감염에서 폐포자충증(Pneumocystosis)으로
{: .text-alpha }

## 한 문장 요약

Posaconazole은 트리아졸계 항진균제로, 한국에서 현탁액과 장용정으로 허가되어 시판 중입니다.
TxGNN 모델은 **폐포자충증(Pneumocystosis)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 검증한 임상시험은 없고 **관련 임상시험 1건**(간접적)과 **문헌 5편**(대부분 가이드라인·리뷰)만 있어 근거는 약합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 다음 진균 감염증의 치료 1) 암포테리신B 또는 이트라코나졸에 불응성이거나 이들 치료제에 불내성인 침습성 아스페르길루스증 환자 의 치료 2) 구강인두칸디다증: 질환이 중증이거나 면역기능이 저하된, 국소요법의 효과가 적을 것으로 예측되는 환자 의 치료 * 불응성은 해당 항진균제를… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200711475/EE)) |
| 예측 신규 적응증 | 폐포자충증 (Pneumocystosis) |
| TxGNN 예측 점수 | 0.9977 |
| 근거 수준 | L5 (전임상·기전 수준의 간접 근거만 있음. 모델 예측 외 직접 연구는 없음) |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Posaconazole 처방 정보(Prescribing Information)의 “Mechanism of Action” 및 “Microbiology” 항목에 따르면(비공식 번역): “포사코나졸은 아졸계 항진균제이다. […] 포사코나졸은 진균 세포막에서 라노스테롤을 에르고스테롤로 전환시키는 시토크롬 P-450 의존성 효소인 라노스테롤 14α-탈메틸효소를 억제함으로써 진균 세포막의 핵심 구성성분인 에르고스테롤의 합성을 차단한다. 그 결과 세포막 내에 메틸화된 스테롤 전구체가 축적되고 에르고스테롤이 고갈되어 진균 세포막의 구조와 기능이 약화된다.” 영어 원문: "Posaconazole is an azole antifungal agent. […] Posaconazole blocks the synthesis of ergosterol, a key component of the fungal cell membrane, through the inhibition of cytochrome P-450 dependent enzyme lanosterol 14α-demethylase responsible for the conversion of lanosterol to ergosterol in the fungal cell membrane. This results in an accumulation of methylated sterol precursors and a depletion of ergosterol within the cell membrane thus weakening the structure and function of the fungal cell membrane." ([DailyMed: Noxafil (posaconazole) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b073b082-7b57-4423-8c06-4fd4263d6f84), 버전 2026-02-13; 확인일 2026-11-19). 일반적으로 posaconazole은 진균의 lanosterol 14-alpha-demethylase(CYP51)를 억제하여 ergosterol 합성을 차단하는 트리아졸계 항진균제입니다. 혈액암 환자 등 고위험군에서 곰팡이에 활성이 있는 예방 요법으로 사용되어 침습성 칸디다증과 아스페르길루스증을 크게 줄인 것으로 보고되어 있습니다.

그러나 이 기전은 폐포자충증에는 잘 맞지 않습니다. *Pneumocystis jirovecii*는 세포막에 ergosterol이 거의 없고 cholesterol 등 다른 스테롤을 사용하기 때문에, 기존 아졸계의 작용 방식으로는 효과를 기대하기 어렵습니다. TxGNN의 높은 점수는 다른 항진균제 및 진균성 폐 감염과의 네트워크 근접성을 반영한 것일 가능성이 크며, 실제 기전적 적합성을 의미한다고 보기 어렵습니다.

Posaconazole은 폐 상피 내벽액(ELF)으로 이행되는 것으로 보고되어 폐 조직에 노출될 수는 있습니다. 하지만 이는 일반적인 폐 노출을 뒷받침할 뿐, *Pneumocystis*에 대한 활성을 입증하지는 않습니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT04368559](https://clinicaltrials.gov/study/NCT04368559) | Phase 3 | 완료 | 602 | 동종 조혈모세포이식 성인에서 rezafungin과 표준 항균 요법의 침습성 진균 질환 예방 효과 비교 (ReSPECT 연구) |

이 시험은 rezafungin을 평가한 것으로 posaconazole 자체의 폐포자충증 효능 자료는 얻을 수 없습니다. 관련성은 낮음(C등급)으로 평가되며, 이 적응증의 근거 수준을 높이는 데 사용할 수 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [26901377](https://pubmed.ncbi.nlm.nih.gov/26901377/) | 2016 | Review | Swiss Med Wkly | 칸디다증, 아스페르길루스증, 크립토코쿠스증, 폐포자충 폐렴 개관. 곰팡이 활성이 있는 posaconazole 예방이 고위험 혈액종양 환자의 침습성 진균 감염을 줄임 |
| [41232547](https://pubmed.ncbi.nlm.nih.gov/41232547/) | 2026 | Guideline | Lancet Infect Dis | 영국 의료진균학회의 중증 진균 질환 진단 모범 권고 2025 개정판 |
| [41362140](https://pubmed.ncbi.nlm.nih.gov/41362140/) | 2025 | Guideline | Zhonghua Jie He He Hu Xi Za Zhi | 중국흉부학회의 침습성 폐 진균 질환 진단·치료 지침 2025년판 |
| [21973267](https://pubmed.ncbi.nlm.nih.gov/21973267/) | 2011 | Review | Clin Pharmacokinet | 항진균제 등의 폐 상피 내벽액 침투 평가 |
| [35596686](https://pubmed.ncbi.nlm.nih.gov/35596686/) | 2022 | Cohort | Transpl Infect Dis | 간이식 후 급성 GVHD 환자의 감염 합병증 후향 분석 |

이 문헌들은 진균 감염 전반 또는 약동학을 다루며, posaconazole의 폐포자충증 치료 효능을 직접 입증한 연구는 없습니다.

<!-- review:begin kr-lt-20261225-posaconazole-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Posaconazole을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT04771130](https://clinicaltrials.gov/study/NCT04771130) | A Study of BGB-11417 in Participants With Myeloid Malignancies | Phase 1/2 | Recruiting | 260 | Samsung Medical Center · Severance Hospital Yonsei University Health System | 2021-05-24 – 2028-08-31 |
| [NCT07155226](https://clinicaltrials.gov/study/NCT07155226) | Study of AZD3632 Monotherapy or in Combination With Anticancer Agents in Participants With Advanced Haematologic Malignancies With KMT2Ar, NPM1m, or O… | Phase 1/2 | Recruiting | 85 | Research Site | 2026-01-09 – 2029-02-15 |
| [NCT04665037](https://clinicaltrials.gov/study/NCT04665037) | Posaconazole (MK-5592) Intravenous and Oral in Children (<2 Years) With Invasive Fungal Infection (MK-5592-127) | Phase 2 | Recruiting | 40 | Seoul National University Hospital-Pediatrics ( Site 2600) | 2022-02-22 – 2027-04-15 |
| [NCT04218851](https://clinicaltrials.gov/study/NCT04218851) | Posaconazole (MK-5592) Intravenous and Oral in Children With Invasive Aspergillosis (IA) (MK-5592-104) | Phase 2 | Completed | 31 | Seoul National University Hospital ( Site 1326) · The Catholic University of Korea. Seoul St. Mary s Hospital ( Site 1325) | 2020-07-02 – 2023-12-18 |
| [NCT03318159](https://clinicaltrials.gov/study/NCT03318159) | Posaconazole Prophylaxis During ATG Treatment for hMDS/AA Patients | Phase 2 | Completed | 20 | Seoul National University Hospital | 2018-04-20 – 2023-07-15 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 5건이 확인되었고 그중 5건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-posaconazole-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200711475 | 녹사필현탁액(포사코나졸(미분화)) | 갈색 유리병에 든 흰색의 현탁액 | 한국엠에스디(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200711475/EE) | 유효 |
| 201502727 | 녹사필장용정100밀리그램(포사코나졸(미분화)) | 한 면에 ‘100’이 새겨진 노랑색으로 코팅된 캡슐모양의 장용성 필름코팅… | 한국엠에스디(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201502727/EE) | 유효 |

<!-- licenses:end -->

위 표의 제품은 모두 한국엠에스디(주)가 허가를 보유하고 있습니다(허가 건수와 상태는 빠른 개요와 위 표 참조).

<!-- review:begin kr-lic-20261201s-posaconazole-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “두 제품 모두 한국엠에스디(주)가 허가를 보유하고 있으며 유효 상태입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-posaconazole-1 -->

<!-- review:begin kr-lf-20261225-posaconazole-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Posaconazole의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M256381]포사코나졸(미분화) | 2 |
| 업체 | 한국엠에스디(주) | 2 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-posaconazole-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 269건이 보고되었습니다. 이 중 주요(Major) 상호작용은 다음과 같습니다.
  - Loperamide
  - Triamcinolone
  - Budesonide
- 중등도(Moderate) 상호작용에는 다음이 포함됩니다.
  - 위산억제제: famotidine, ranitidine, cimetidine, omeprazole, rabeprazole
  - 스테로이드: hydrocortisone, dexamethasone, betamethasone
  - 기타: aprepitant, clarithromycin, saxagliptin, bisacodyl

경고 및 금기 등 그 외 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
폐포자충증에 대한 직접적인 임상시험이나 문헌 근거가 없고, *Pneumocystis*에 ergosterol이 거의 없어 azole계 기전이 적용되기 어렵습니다. 높은 TxGNN 점수는 모델 예측일 뿐이므로 현재로서는 진행을 보류하는 것이 타당합니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기, 적응증)의 확보 및 분석: 현재 안전성 선별을 진행할 수 없는 상태
- posaconazole의 상세 작용 기전 데이터 확인(DrugBank 등)
- *Pneumocystis*에 대한 전임상(in vitro·동물) 활성 자료 확보
- posaconazole을 직접 평가한 폐포자충증 임상시험 또는 증례 연구 탐색
- 기존 표준 치료(예: TMP-SMX)와 비교했을 때 posaconazole을 사용할 임상적 타당성 검토
- 다수의 주요 약물 상호작용을 고려한 병용약 관리 계획 수립

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Noxafil (posaconazole) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b073b082-7b57-4423-8c06-4fd4263d6f84) |
| 2026-12-01 | „두 제품 모두 유효 상태“ → 업체만, 표 안내 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 5건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

