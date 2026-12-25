---
layout: default
title: Trabectedin
parent: 모델 예측만 (L5)
nav_order: 749
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Trabectedin: 예측 신규 적응증 여성 유방암 (Female Breast Carcinoma) (근거 수준 L5). 기존 적응증: 안트라사이클린 및 이포스파마이드 치료요법에 실패했거나, 이들 약제 투여가 부적합한, 진행된 연조직 육종"
monitor_inn: "TRABECTEDIN"
predicted_indications: ["female breast carcinoma"]
---

# Trabectedin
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

## Trabectedin: 기존 적응증 정보 부재에서 여성 유방암으로
{: .text-alpha }

## 한 문장 요약

Trabectedin은 항종양 약물로, 한국 허가 자료의 제품은 단일제 주사제(욘델리스주)입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). 다만 이번 보고서에 사용된 허가 적응증 정보는 문서 링크로만 확인되어 구체적인 기존 적응증을 명시할 수 없습니다.
TxGNN 모델은 **여성 유방암(female breast carcinoma)**에 효과가 있을 수 있다고 예측하며, 현재 **1건의 임상시험**(약력학/QT 평가 성격, 간접 근거)과 **20편의 문헌**이 이 방향과 관련됩니다.

<!-- review:begin kr-lic-20261201s-trabectedin-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Trabectedin은 한국에서 단일제 주사제(욘델리스주)로 허가·시판 중인 항종양 약물입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-trabectedin-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 안트라사이클린 및 이포스파마이드 치료요법에 실패했거나, 이들 약제 투여가 부적합한, 진행된 연조직 육종 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200804451/EE)) |
| 예측 신규 적응증 | 여성 유방암 (Female Breast Carcinoma) |
| TxGNN 예측 점수 | 0.9973 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Trabectedin 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “Trabectedin은 DNA 부홈(minor groove)의 구아닌 잔기에 결합하여 부가물을 형성하고 DNA 나선을 주홈(major groove) 쪽으로 구부러지게 하는 알킬화 약물이다. 부가물 형성은 일련의 연쇄적 사건을 촉발하여 일부 전사인자를 포함한 DNA 결합 단백질 및 DNA 복구 경로의 후속 활성에 영향을 미칠 수 있으며, 그 결과 세포 주기의 교란과 궁극적인 세포 사멸을 초래한다.” 영어 원문: "Trabectedin is an alkylating drug that binds guanine residues in the minor groove of DNA, forming adducts and resulting in a bending of the DNA helix towards the major groove. Adduct formation triggers a cascade of events that can affect the subsequent activity of DNA binding proteins, including some transcription factors, and DNA repair pathways, resulting in perturbation of the cell cycle and eventual cell death." ([DailyMed: Evdi (trabectedin) prescribing information, Apotex Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c1d50f5c-4202-27f3-4798-a9708114ddea), 버전 2026-06-29; 확인일 2026-11-19). 다만 문헌에 알려진 약리 정보에 따르면, trabectedin은 DNA minor groove에 결합해 DNA 부가체를 형성하고 전사 연계 뉴클레오티드 절제 복구(TC-NER)를 방해하는 해양 유래 세포독성 약물입니다. 또한 종양 관련 대식세포(TAM)를 줄여 종양 미세환경을 조절합니다. 이 내용은 제공된 허가 자료가 아니라 약물의 일반적 약리 지식에 근거합니다.

이런 기전은 유방암, 특히 BRCA1/2 결핍이나 상동재조합 결함이 있는 종양에서 민감도가 높을 수 있다는 점과 연결됩니다. 전임상 연구(PMID 39777457)에서는 삼중음성 유방암(TNBC)에서 IL-12와 병용 시 항종양 효과가 강화될 수 있음이 시사되었습니다.

유럽 등에서는 연조직 육종과 난소암(리포솜 독소루비신 병용)에 사용되는 약물로 문헌에 소개되어 있어, 고형암 전반에서의 활성이 유방암 예측의 배경이 됩니다. 다만 한국 허가 적응증은 확인하지 못했으므로 기존 적응증과의 직접 비교는 제한적입니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT00786838](https://clinicaltrials.gov/study/NCT00786838) | Phase 2 | 완료 | 76 | 진행성 고형암 환자에서 단회 투여 시 QT/QTc 간격에 미치는 영향을 평가한 시험. 유방암 효능 근거라기보다 약리·안전성 시험으로 보이며 간접적 지지에 그침 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [25239225](https://pubmed.ncbi.nlm.nih.gov/25239225/) | 2014 | 무작위 Phase 2 | Clin Breast Cancer | 안트라사이클린·탁산 치료 후 진행성 유방암에서 두 가지 투여 요법의 효능과 안전성 비교 |
| [24692579](https://pubmed.ncbi.nlm.nih.gov/24692579/) | 2014 | Phase 2 | Ann Oncol | 전이성 유방암 중 BRCA1/2 생식세포 변이 보유 환자에서의 활성과 안전성 평가 |
| [27266804](https://pubmed.ncbi.nlm.nih.gov/27266804/) | 2016 | Phase 2 | Clin Breast Cancer | HR 양성/HER2 음성 진행성 유방암에서 XPG 유전자 발현에 따른 효능 평가 |
| [26592307](https://pubmed.ncbi.nlm.nih.gov/26592307/) | 2016 | Review | Expert Opin Investig Drugs | 유방암에서의 trabectedin 치료 가능성 개관, 전사 조절 및 TAM 감소 기전 |
| [27710871](https://pubmed.ncbi.nlm.nih.gov/27710871/) | 2016 | Review | Cancer Treat Rev | BRCA 결핍 환자에서 trabectedin을 화학요법 선택지로 검토 |
| [18410797](https://pubmed.ncbi.nlm.nih.gov/18410797/) | 2008 | Review | Semin Oncol | 안트라사이클린·탁산 불응성 전이성 유방암의 신규 치료제 검토 |
| [19114300](https://pubmed.ncbi.nlm.nih.gov/19114300/) | 2009 | Phase 1 | Eur J Cancer | 진행성 연조직 육종 및 유방암에서 trabectedin과 독소루비신 병용의 실현 가능성 및 약동학 (환자 대부분 육종) |
| [39777457](https://pubmed.ncbi.nlm.nih.gov/39777457/) | 2025 | 전임상 | Cancer Immunol Res | TNBC에서 trabectedin이 IL-12의 항종양 효과를 강화 |
| [24941346](https://pubmed.ncbi.nlm.nih.gov/24941346/) | 2014 | 전임상 | Eur Cytokine Netw | 유방암 세포주에서 항혈관신생 효과 |
| [23792433](https://pubmed.ncbi.nlm.nih.gov/23792433/) | 2013 | 전임상 | Toxicol Lett | MCF-7 및 MDA-MB-453 유방암 세포에서 유전형에 따라 다른 세포자멸 유도 |

<!-- review:begin kr-lt-20261225-trabectedin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Trabectedin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00113607](https://clinicaltrials.gov/study/NCT00113607) | An Efficacy and Safety Study for Yondelis (Trabectedin) in Patients With Advanced Relapsed Ovarian Cancer | Phase 3 | Completed | 672 | Seoul | 2005-04 – 2010-11 |
| [NCT04979442](https://clinicaltrials.gov/study/NCT04979442) | Treatment of Milademetan Versus Trabectedin in Patient With Dedifferentiated Liposarcoma | Phase 3 | Terminated | 175 | Severance Hospital, Yonsei University Health System Seoul · Asan Medical Center, Department of Oncology · Samsung Medical Center | 2021-07-14 – 2023-10-01 |
| [NCT00786838](https://clinicaltrials.gov/study/NCT00786838) | A Study to Assess the Potential Effects of a Single-Dose Administration of Trabectedin on the QT Intervals of the Electrocardiogram | Phase 2 | Completed | 76 | Seoul | 2008-10 – 2009-12 |
| [NCT08001149](https://clinicaltrials.gov/study/NCT08001149) | Doxorubicin and Trabectedin With or Without Low-Dose Radiotherapy in Advanced Leiomyosarcoma (START-1) | Phase 2 | Recruiting | 66 | Korea University Ansan Hospital · Inje University Busan Paik Hospital · Inje University Haeundae Paik Hospital 외 15곳 | 2025-10-29 – 2027-12-31 |
| [NCT08001266](https://clinicaltrials.gov/study/NCT08001266) | Trabectedin With or Without Low-Dose Radiotherapy in Recurrent Soft Tissue Sarcoma (START-2) | Phase 2 | Recruiting | 56 | Korea University Ansan Hospital · Inje University Busan Paik Hospital · Inje University Haeundae Paik Hospital 외 15곳 | 2025-07-21 – 2027-12-31 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 5건이 확인되었고 그중 5건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-trabectedin-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200804451 | 욘델리스주사1.0밀리그램(트라벡테딘) | 흰색 가루가 무색투명한 바이알에 든 쓸 때 녹여쓰는 주사제 | 베르토코리아유한책임회사 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200804451/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 약물 (DNA minor groove 결합제, 해양 유래 알칼로이드) |
| 골수억제 위험 | 고 (문헌상 3-4등급 호중구감소증 약 50%, 혈소판감소증 약 20%) |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | CBC(분류 포함), 간기능(문헌상 혈액학적·간 독성이 주된 독성), QT 간격 |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

<!-- review:begin kr-lf-20261225-trabectedin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Trabectedin의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M230801]트라벡테딘 | 1 |
| 업체 | 베르토코리아유한책임회사 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-trabectedin-1 -->

## 안전성 고려사항

- **약물 상호작용**: 이번 보고서용 자료에서 총 100건의 상호작용이 확인되었으며, 그중 일부를 아래에 정리합니다.
  - **주의 필요(Major)**: Clarithromycin
  - **중등도(Moderate)**: Dexamethasone, Aprepitant, Cimetidine, Metronidazole, Levofloxacin, Miconazole, Simvastatin, Rosuvastatin, Pioglitazone, Rosiglitazone 등

허가사항의 경고 및 금기 정보는 이번 자료에 없으므로 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
유방암에 대한 Phase 2 연구와 전임상 근거가 있으나, 확인된 임상시험은 효능 시험이 아닌 QT 평가 시험이며 근거 수준은 L3에 머뭅니다. 또한 한국 허가 적응증과 허가사항상 경고·금기를 확인하지 못해 안전성 선별을 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 식약처(MFDS) 허가사항 문서를 내려받아 기존 적응증, 경고, 금기 정보 확보
- DrugBank 등에서 작용 기전(MOA) 데이터 보완
- 유방암 Phase 2 연구(PMID 25239225, 24692579, 27266804)의 결과 상세 검토 및 BRCA 변이·HR 결핍 환자군 등 반응 예측 집단 정의
- 유방암 대상 효능 임상시험(특히 Phase 3 RCT) 존재 여부 추가 확인
- 고위험 약물 상호작용(clarithromycin 등)과 골수억제·간독성에 대한 모니터링 계획 수립

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Evdi (trabectedin) prescribing information, Apotex Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c1d50f5c-4202-27f3-4798-a9708114ddea) |
| 2026-12-01 | „허가·시판 중“ → 허가 자료의 제품 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 5건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

