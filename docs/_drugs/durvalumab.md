---
layout: default
title: Durvalumab
parent: 모델 예측만 (L5)
nav_order: 295
evidence_level: L5
indication_count: 6
monitor_inn: "Durvalumab"
predicted_indications: ["uterine ligament adenocarcinoma", "endocervical carcinoma", "adenoid cystic carcinoma of the cervix uteri", "uterine ligament serous adenocarcinoma", "signet ring cell variant cervical mucinous adenocarcinoma", "intestinal variant cervical mucinous adenocarcinoma"]
last_modified_at: 2026-11-24
description: "Durvalumab: 예측 신규 적응증 자궁인대 선암종 (근거 수준 L5). 기존 적응증: 비소세포폐암 - 알려진 EGFR 변이 또는 ALK 전위가 없는 절제가능한(종양이 4 cm 이상 및/또는…"
---

# Durvalumab
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **6** 건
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

## Durvalumab: 한국 허가 적응증(본문 미확인)에서 자궁인대 선암종으로
{: .text-alpha }

## 한 문장 요약

Durvalumab(DB11714)의 한국 허가 자료상 제품은 임핀지주라는 단일 성분 주사제입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). 다만 이번에 정리한 데이터에는 허가 적응증 본문이 없고 허가 문서 링크만 있어, 기존 적응증은 확인하지 못했습니다.
TxGNN 모델은 **자궁인대 선암종(uterine ligament adenocarcinoma)**에 효과가 있을 수 있다고 예측합니다. 그러나 이 질환을 직접 다룬 **임상시험은 0건, 문헌도 0편**이어서 모델 예측만 있는 상태입니다.

<!-- review:begin kr-lic-20261201s-durvalumab-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Durvalumab(DB11714)은 한국에서 임핀지주라는 단일 성분 주사제로 허가되어 있습니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-durvalumab-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 비소세포폐암 - 알려진 EGFR 변이 또는 ALK 전위가 없는 절제가능한(종양이 4 cm 이상 및/또는 림프절 양성) 비소세포폐 암 성인 환자의 치료로서 수술전 보조요법으로 백금 기반 화학요법과의 병용 요법 및 연이어 수술 후 이 약 의 단독 요법 - 백금 기반 동시적… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201804918/EE)) |
| 예측 신규 적응증 | 자궁인대 선암종 |
| TxGNN 예측 점수 | 0.9992 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Durvalumab 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “예정세포사 리간드-1(PD-L1)의 발현은 염증 신호(예: IFN-gamma)에 의해 유도될 수 있으며, 종양 미세환경에서 종양 세포와 종양 관련 면역 세포 모두에 발현될 수 있다. PD-L1은 PD-1 및 CD80(B7.1)과의 상호작용을 통해 T세포 기능과 활성화를 차단한다. […] 더발루맙은 PD-L1에 결합하여 PD-L1과 PD-1 및 CD80(B7.1)의 상호작용을 차단하는 인간 면역글로불린 G1 카파(IgG1κ) 단클론항체이다.” 영어 원문: "Expression of programmed cell death ligand-1 (PD-L1) can be induced by inflammatory signals (e.g., IFN-gamma) and can be expressed on both tumor cells and tumor-associated immune cells in the tumor microenvironment. PD-L1 blocks T-cell function and activation through interaction with PD-1 and CD80 (B7.1). […] Durvalumab is a human immunoglobulin G1 kappa (IgG1κ) monoclonal antibody that binds to PD-L1 and blocks the interaction of PD-L1 with PD-1 and CD80 (B7.1)." ([DailyMed: Imfinzi (durvalumab) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8baba4ea-2855-42fa-9bd9-5a7548d4cec3), 버전 2026-08-31; 확인일 2026-11-19). 이번 데이터에서 확인되는 것은 durvalumab이 PD-L1을 표적으로 하는 항체 의약품이라는 점뿐입니다. 한국 허가 적응증 본문도 확인되지 않아, 기존 적응증과 신규 적응증의 연관성은 근거를 들어 설명할 수 없습니다.

가능한 추정은 부인과 선암에서 PD-L1 차단이 도움이 될 수 있다는 정도입니다. 하지만 자궁인대 선암종이라는 드문 부위에 대해서는 이를 뒷받침하는 데이터가 없습니다. 이 예측의 점수는 TxGNN 모델(딥러닝)에서 나온 것이며, 모델이 관련 질환 사이에서 학습한 유사성을 반영할 수 있으나 생물학적 근거는 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-durvalumab-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Durvalumab을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT04078152](https://clinicaltrials.gov/study/NCT04078152) | Durvalumab Long-Term Safety and Efficacy Study | Phase 4 | Completed | 163 | Research Site | 2019-09-05 – 2024-10-31 |
| [NCT06112379](https://clinicaltrials.gov/study/NCT06112379) | A Phase III Randomised Study to Evaluate Dato-DXd and Durvalumab for Neoadjuvant/Adjuvant Treatment of Triple-Negative or Hormone Receptor-low/HER2-ne… | Phase 3 | Active Not Recruiting | 1902 | Research Site | 2023-11-14 – 2032-09-23 |
| [NCT03737643](https://clinicaltrials.gov/study/NCT03737643) | Durvalumab Treatment in Combination With Chemotherapy and Bevacizumab, Followed by Maintenance Durvalumab, Bevacizumab and Olaparib Treatment in Advan… | Phase 3 | Active Not Recruiting | 1407 | Research Site | 2019-01-04 – 2026-12-23 |
| [NCT05687266](https://clinicaltrials.gov/study/NCT05687266) | Phase III, Open-label, First-line Study of Dato-DXd in Combination With Durvalumab and Carboplatin for Advanced NSCLC Without Actionable Genomic Alter… | Phase 3 | Active Not Recruiting | 1350 | Research Site | 2022-12-29 – 2027-11-01 |
| [NCT03298451](https://clinicaltrials.gov/study/NCT03298451) | Study of Durvalumab and Tremelimumab as First-line Treatment in Patients With Advanced Hepatocellular Carcinoma | Phase 3 | Active Not Recruiting | 1324 | Research Site | 2017-10-11 – 2027-12-31 |
| [NCT03682068](https://clinicaltrials.gov/study/NCT03682068) | Study of Durvalumab Given With Chemotherapy, Durvalumab in Combination With Tremelimumab Given With Chemotherapy, or Chemotherapy in Patients With Unr… | Phase 3 | Active Not Recruiting | 1246 | Research Site | 2018-09-27 – 2027-06-01 |
| [NCT03164616](https://clinicaltrials.gov/study/NCT03164616) | Study of Durvalumab + Tremelimumab With Chemotherapy or Durvalumab With Chemotherapy or Chemotherapy Alone for Patients With Lung Cancer (POSEIDON). | Phase 3 | Active Not Recruiting | 1186 | Research Site | 2017-06-01 – 2027-11-15 |
| [NCT05629585](https://clinicaltrials.gov/study/NCT05629585) | A Study of Dato-DXd With or Without Durvalumab Versus Investigator's Choice of Therapy in Patients With Stage I-III Triple-negative Breast Cancer With… | Phase 3 | Active Not Recruiting | 1174 | Research Site | 2022-11-28 – 2030-02-28 |
| [NCT02516241](https://clinicaltrials.gov/study/NCT02516241) | Study of MEDI4736 (Durvalumab) With or Without Tremelimumab Versus Standard of Care Chemotherapy in Urothelial Cancer | Phase 3 | Active Not Recruiting | 1126 | Research Site | 2015-11-02 – 2026-12-31 |
| [NCT02453282](https://clinicaltrials.gov/study/NCT02453282) | Phase III Open Label First Line Therapy Study of MEDI 4736 (Durvalumab) With or Without Tremelimumab Versus SOC in Non Small-Cell Lung Cancer (NSCLC) | Phase 3 | Active Not Recruiting | 1118 | Research Site | 2015-07-21 – 2026-12-31 |
| [NCT07221253](https://clinicaltrials.gov/study/NCT07221253) | A Study of Rilvegostomig or Durvalumab Plus Chemotherapy for First-Line Treatment of Biliary Tract Cancer (ARTEMIDE-Biliary02) | Phase 3 | Recruiting | 1100 | Research Site | 2025-12-04 – 2029-07-31 |
| [NCT03732677](https://clinicaltrials.gov/study/NCT03732677) | Durvalumab+ Gemcitabine/Cisplatin (Neoadjuvant Treatment) and Durvalumab (Adjuvant Treatment) in Patients With MIBC | Phase 3 | Active Not Recruiting | 1063 | Research Site | 2018-11-16 – 2027-11-08 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 130건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-durvalumab-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201804918 | 임핀지주(더발루맙) | 투명하거나 유백광이 있는, 무색 내지 미황색의 액체가 무색 투명한 바이알… | 한국아스트라제네카(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201804918/EE) | 유효 |

<!-- licenses:end -->

- 제조사는 한국아스트라제네카(주)이며 단일 성분 제품입니다. 허가 상태는 빠른 개요와 위 표에 있습니다.

<!-- review:begin kr-lic-20261201s-durvalumab-2 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “허가 상태는 유효(valid)입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-durvalumab-2 -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 면역치료 (항 PD-L1 항체). 기존 세포독성 화학요법제가 아님 |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 |

<!-- review:begin kr-lf-20261225-durvalumab-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Durvalumab의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M268607]더발루맙 | 1 |
| 업체 | 한국아스트라제네카(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-durvalumab-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 81건이 조회되었습니다(DDInter 기준). 주요 항목은 다음과 같습니다.
  - **Major**: Adalimumab
  - **Moderate**: 코르티코스테로이드 계열(hydrocortisone, prednisone, prednisolone, methylprednisolone, dexamethasone, betamethasone, budesonide, triamcinolone, deflazacort), roflumilast, alefacept, alemtuzumab, anakinra, 파상풍 톡소이드 백신, 탄저 백신
  - **Minor**: 아연 제제(acetate, gluconate, sulfate, chloride)
- 코르티코스테로이드와 면역억제제의 병용은 면역치료의 작용과 충돌할 수 있으므로 병용 시 주의가 필요합니다. 이는 일반적인 약리 원칙에 따른 해석이며, 이번 데이터에 근거 설명이 있는 것은 아닙니다.
- 경고와 금기 정보는 이번 데이터에 포함되지 않았습니다. 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
자궁인대 선암종에 대해서는 임상시험과 문헌이 모두 없어 TxGNN 예측만 있는 L5 단계입니다. 허가 적응증 본문과 작용 기전, 허가사항의 경고·금기 정보도 확인되지 않아 안전성 검토 단계로 넘어갈 수 없습니다.

참고로 같은 약물의 다른 예측 질환인 자궁경부 선암(endocervical carcinoma)에는 완료된 Phase 1 시험(NCT03452332, 20명, 방사선 병용) 1건이 있습니다. 이 시험은 대상 집단이 자궁경부 단독인지 혼합 종양인지 확인되지 않고 효능 근거도 아니어서, 이번 예측을 지지하는 근거로는 쓸 수 없습니다.

**진행하려면 필요한 것:**
- 한국 허가증 문서(MFDS)에서 적응증 본문과 경고·금기 정보 확보
- 작용 기전(MOA) 데이터 확보 (DrugBank 등)
- 자궁인대 선암종을 직접 다룬 임상시험 또는 문헌 탐색. 없다면 증례나 전임상 수준의 근거부터 확인
- 부인과 선암 전반에서 PD-L1 차단이 타당한지 검토. 이 질환이 매우 드문 만큼 자궁경부 선암 등 인접 질환의 근거를 우선 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Imfinzi (durvalumab) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8baba4ea-2855-42fa-9bd9-5a7548d4cec3) |
| 2026-12-01 | „허가되어 있음“ → 허가 자료상 제품 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | „허가 상태는 유효“ → 빠른 개요와 표 안내 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

