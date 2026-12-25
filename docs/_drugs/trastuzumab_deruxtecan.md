---
layout: default
title: Trastuzumab Deruxtecan
parent: 모델 예측만 (L5)
nav_order: 755
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Trastuzumab Deruxtecan: 예측 신규 적응증 약물 유발 골다공증 (drug-induced osteoporosis) (근거 수준 L5). 기존 적응증: 1. 절제 불가능한 또는 전이성 유방암 1) 절제 불가능한 또는 전이성 HER2 양성(IHC3+ 또는…"
monitor_inn: "TRASTUZUMAB DERUXTECAN"
predicted_indications: ["drug-induced osteoporosis"]
---

# Trastuzumab Deruxtecan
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

## Trastuzumab Deruxtecan: HER2 양성 종양에서 약물 유발 골다공증으로
{: .text-alpha }

## 한 문장 요약

Trastuzumab deruxtecan은 HER2를 표적으로 하는 항체-약물 접합체(ADC)로, 한국 허가 자료의 제품명은 엔허투주입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). TxGNN 모델은 **약물 유발 골다공증(drug-induced osteoporosis)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다. 모델 예측만 존재하는 단계입니다.

<!-- review:begin kr-lic-20261201s-trastuzumab_deruxtecan-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Trastuzumab deruxtecan은 HER2를 표적으로 하는 항체-약물 접합체(ADC)로, 한국에서 엔허투주라는 제품명으로 시판되고 있습니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-trastuzumab_deruxtecan-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 절제 불가능한 또는 전이성 유방암 1) 절제 불가능한 또는 전이성 HER2 양성(IHC3+ 또는 ISH+) 유방암 환자에서의 1차 치료로서 퍼투주맙과 의 병용요법 2) 이전에 한 가지 이상의 항 HER2 기반의 요법을 투여 받은 절제 불가능한 또는 전이성 HER2 양성(IHC3+… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202203608/EE)) |
| 예측 신규 적응증 | 약물 유발 골다공증 (drug-induced osteoporosis) |
| TxGNN 예측 점수 | 0.9931 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Trastuzumab Deruxtecan 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “Fam-트라스투주맙 데룩스테칸-nxki는 HER2를 표적으로 하는 항체-약물 접합체이다. 항체는 인간화 항-HER2 IgG1이다. 저분자 물질인 DXd는 절단 가능한 링커에 의해 항체에 부착된 토포이소머라제 I 억제제이다.” 영어 원문: "Fam-trastuzumab deruxtecan-nxki is a HER2-directed antibody-drug conjugate. The antibody is a humanized anti-HER2 IgG1. The small molecule, DXd, is a topoisomerase I inhibitor attached to the antibody by a cleavable linker." ([DailyMed: Enhertu (fam-trastuzumab deruxtecan-nxki) prescribing information, Daiichi Sankyo Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7e67e73e-ddf4-4e4d-8b50-09d7514910b6), 버전 2026-05-15; 확인일 2026-11-19). 일반적으로 알려진 바에 따르면, trastuzumab deruxtecan은 HER2 표적 항체에 topoisomerase I 억제 payload(deruxtecan, exatecan 유도체)를 결합한 ADC입니다. 다만 이는 제공된 자료가 아닌 일반 지식에 근거한 설명입니다.

HER2 표적화 또는 topoisomerase I 억제가 약물 유발 골다공증의 예방·치료와 연결되는 생물학적 경로는 확인되지 않습니다. 기존 적응증(종양)과 신규 적응증(골대사 질환) 사이에도 기전상 뚜렷한 연관성을 제시하기 어렵습니다. 오히려 세포독성 payload는 골 회전율에 부정적 영향을 줄 가능성이 있어, 근거 없이 치료 역할을 기대하기는 어렵습니다. TxGNN 점수(0.9931)는 TxGNN 모델(딥러닝)이 산출한 값으로, 모델이 관련 질환 사이에서 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아니며 어떤 시험이나 문헌으로도 뒷받침되지 않습니다.

<!-- review:begin kr-lt-20261225-trastuzumab_deruxtecan-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Trastuzumab Deruxtecan을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT04784715](https://clinicaltrials.gov/study/NCT04784715) | Trastuzumab Deruxtecan (T-DXd) With or Without Pertuzumab Versus Taxane, Trastuzumab and Pertuzumab in HER2-positive Metastatic Breast Cancer (DESTINY… | Phase 3 | Active Not Recruiting | 1157 | Research Site | 2021-04-26 – 2029-12-31 |
| [NCT07060807](https://clinicaltrials.gov/study/NCT07060807) | A Clinical Study of Patritumab Deruxtecan to Treat Breast Cancer (MK-1022-016) | Phase 3 | Recruiting | 1000 | Seoul National University Bundang Hospital ( Site 2703) · Gangnam Severance Hospital, Yonsei University Health System ( Site 2701) · Samsung Medical Center ( Site 2704) 외 3곳 | 2025-07-21 – 2033-07-14 |
| [NCT05113251](https://clinicaltrials.gov/study/NCT05113251) | Trastuzumab Deruxtecan (T-DXd) Alone or in Sequence With THP, Versus Standard Treatment (ddAC-THP), in HER2-positive Early Breast Cancer | Phase 3 | Active Not Recruiting | 927 | Research Site | 2021-10-25 – 2027-04-30 |
| [NCT04494425](https://clinicaltrials.gov/study/NCT04494425) | Study of Trastuzumab Deruxtecan (T-DXd) vs Investigator's Choice Chemotherapy in HER2-low, Hormone Receptor Positive, Metastatic Breast Cancer | Phase 3 | Active Not Recruiting | 866 | Research Site | 2020-07-24 – 2026-06-19 |
| [NCT06764875](https://clinicaltrials.gov/study/NCT06764875) | A Phase Ⅲ Study of Rilvegostomig in Combination With Fluoropyrimidine and Trastuzumab Deruxtecan as the First-line Treatment for HER2-positive Gastric… | Phase 3 | Recruiting | 840 | Research Site | 2025-03-01 – 2030-12-09 |
| [NCT06731478](https://clinicaltrials.gov/study/NCT06731478) | Study of TDXd, Chemotherapy, Pembrolizumab, and Trastuzumab in First-Line Metastatic HER2-Positive Gastric or Gastroesophageal Junction Cancer | Phase 3 | Recruiting | 726 | Chungbuk National University Hospital · Kyungpook National University Chilgok Hospital · National Cancer Center 외 11곳 | 2025-02-27 – 2030-02-01 |
| [NCT07022483](https://clinicaltrials.gov/study/NCT07022483) | A Study of Trastuzumab Deruxtecan Versus Standard of Care Chemotherapy for HER2-Expressing (IHC 3+/2+) Endometrial Cancer in Adjuvant Setting | Phase 3 | Recruiting | 710 | Keimyung University Dongsan Hospital · National Cancer Center · Korea University Anam Hospital 외 5곳 | 2025-09-30 – 2032-03-23 |
| [NCT06899126](https://clinicaltrials.gov/study/NCT06899126) | Study of Trastuzumab Deruxtecan, Pembrolizumab, and Platinum-based Chemotherapy in First-line HER2 Overexpressing Non-small Cell Lung Cancer | Phase 3 | Recruiting | 686 | Chungbuk National University Hospital · National Cancer Center · Gyeongsang National University Hospital 외 6곳 | 2025-10-24 – 2032-11-24 |
| [NCT06467357](https://clinicaltrials.gov/study/NCT06467357) | Phase 3 Study of T-DXd and Rilvegostomig Versus SoC in Advanced HER2-expressing Biliary Tract Cancer | Phase 3 | Recruiting | 620 | Research Site | 2024-08-12 – 2029-05-16 |
| [NCT03523585](https://clinicaltrials.gov/study/NCT03523585) | DS-8201a in Pre-treated HER2 Breast Cancer That Cannot be Surgically Removed or Has Spread [DESTINY-Breast02] | Phase 3 | Completed | 608 | Inha University Hospital · Seoul National University Bundang Hospital · The Catholic University of Korea, St. Vincent's Hospital 외 10곳 | 2018-08-01 – 2025-12-23 |
| [NCT06989112](https://clinicaltrials.gov/study/NCT06989112) | DESTINY-Endometrial01: A Phase III Study of Trastuzumab Deruxtecan Plus Rilvegostomig or Pembrolizumab as First-Line Treatment of HER2-Expressing (IHC… | Phase 3 | Recruiting | 600 | Research Site | 2025-03-27 – 2031-02-19 |
| [NCT06819007](https://clinicaltrials.gov/study/NCT06819007) | Study of Trastuzumab Deruxtecan With Bevacizumab Versus Bevacizumab Monotherapy for First-line Maintenance in HER2-Expressing Ovarian Cancer (DESTINY-… | Phase 3 | Recruiting | 582 | Keimyung University Dongsan Hospital · National Cancer Center · CHA Bundang Medical Center, CHA University 외 7곳 | 2025-03-19 – 2032-01-31 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 35건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-trastuzumab_deruxtecan-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202203608 | 엔허투주100mg(트라스투주맙데룩스테칸) | 흰색 내지 미황색의 동결 건조물이 황색의 투명한 유리 바이알에 충전된 주… | 한국다이이찌산쿄(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202203608/EE) | 유효 |

<!-- licenses:end -->

제조사는 한국다이이찌산쿄(주)입니다.

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 항체-약물 접합체 (topoisomerase I 억제 payload 포함) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

<!-- review:begin kr-lf-20261225-trastuzumab_deruxtecan-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Trastuzumab Deruxtecan의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M283075]트라스투주맙데룩스테칸 | 1 |
| 업체 | 한국다이이찌산쿄(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-trastuzumab_deruxtecan-1 -->

## 안전성 고려사항

허가사항의 경고·금기 정보는 확보되지 않았습니다. 상세 안전성 정보는 허가사항을 참조하세요.

**약물 상호작용**: 총 42건이 확인되었으며, 그중 주요 항목은 다음과 같습니다.

- **Major**: Deferiprone, Samarium (153Sm) lexidronam, Adalimumab, Baricitinib, Certolizumab pegol, Cladribine, Leflunomide, Natalizumab
- **Moderate**: Palifermin, Strontium chloride Sr-89, Roflumilast, Chloramphenicol, Alefacept, Alemtuzumab, Anakinra, Azathioprine, Canakinumab, Dimethyl fumarate, Niraparib

면역억제제 및 골수억제 가능 약물과의 병용이 다수 포함되어 있습니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
임상시험과 문헌 근거가 전혀 없고 모델 예측(L5)만 존재합니다. 기전상 연결고리도 확인되지 않으며, 세포독성 payload가 오히려 골 건강에 불리할 수 있습니다.

**진행하려면 필요한 것:**
- 허가 문서에서 기존 적응증, 경고, 금기 정보 확보 (MFDS 허가사항 PDF 파싱)
- 상세 작용 기전(MOA) 데이터 확보 (DrugBank 조회)
- HER2 또는 topoisomerase I 억제와 골대사 사이의 기전적 연결 가능성에 대한 전임상 근거
- 약물 유발 골다공증 관련 임상시험 또는 문헌 근거 탐색
- 투여 경로 호환성 및 기존 약물과의 유사성 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Enhertu (fam-trastuzumab deruxtecan-nxki) prescribing information, Daiichi Sankyo Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7e67e73e-ddf4-4e4d-8b50-09d7514910b6) |
| 2026-12-01 | „엔허투주로 시판“ → 허가 자료의 제품명 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

