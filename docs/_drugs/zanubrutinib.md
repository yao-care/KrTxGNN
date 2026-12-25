---
layout: default
title: Zanubrutinib
parent: 모델 예측만 (L5)
nav_order: 790
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Zanubrutinib: 예측 신규 적응증 골수성 백혈병 (Myeloid leukemia) (근거 수준 L5). 기존 적응증: 외투세포 림프종(MCL) 이전에 한 가지 이상의 치료를 받은 적이 있는 외투세포 림프종(MCL) 성인…"
monitor_inn: "ZANUBRUTINIB"
predicted_indications: ["myeloid leukemia", "vertebral anomalies and variable endocrine and T-cell dysfunction", "ganglioneuroblastoma (disease)", "retroperitoneal neoplasm", "Ewing sarcoma", "neuroblastoma"]
---

# Zanubrutinib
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

## Zanubrutinib: B세포 악성 종양에서 골수성 백혈병으로
{: .text-alpha }

## 한 문장 요약

Zanubrutinib은 BTK(브루톤 티로신 키나제) 억제제로, B세포 악성 종양 치료제입니다(한국의 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조).
TxGNN 모델은 **골수성 백혈병(myeloid leukemia)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 뒷받침하는 임상시험은 없습니다. 관련 임상시험 1건은 병용 파트너로만 언급되며, 문헌 대부분은 림프구성 질환(CLL/SLL 등)에 관한 것입니다.

<!-- review:begin kr-lic-20261201s-zanubrutinib-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Zanubrutinib은 BTK(브루톤 티로신 키나제) 억제제로, 한국에서 B세포 악성 종양 치료제로 허가되어 시판 중입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-zanubrutinib-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 외투세포 림프종(MCL) 이전에 한 가지 이상의 치료를 받은 적이 있는 외투세포 림프종(MCL) 성인 환자에서의 단독요법 발덴스트롬 마크로글로불린혈증(WM) 이전에 한 가지 이상의 치료를 받은 적이 있거나, 또는 화학면역요법이 부적합한 이전에 치료 받은 적이 없는발덴스트롬… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202200854/EE)) |
| 예측 신규 적응증 | 골수성 백혈병 (Myeloid leukemia) |
| TxGNN 예측 점수 | 0.9965 |
| 근거 수준 | L5 (직접 근거가 부족하여 기전 수준의 간접 근거만 존재) |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Zanubrutinib 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “자누브루티닙은 브루톤 티로신 키나제(BTK)의 저분자 억제제이다. 자누브루티닙은 BTK 활성 부위의 시스테인 잔기와 공유 결합을 형성하여 BTK 활성을 억제한다. BTK는 B세포 항원 수용체(BCR) 및 사이토카인 수용체 경로의 신호전달 분자이다.” 영어 원문: "Zanubrutinib is a small-molecule inhibitor of Bruton's tyrosine kinase (BTK). Zanubrutinib forms a covalent bond with a cysteine residue in the BTK active site, leading to inhibition of BTK activity. BTK is a signaling molecule of the B-cell antigen receptor (BCR) and cytokine receptor pathways." ([DailyMed: Brukinsa (zanubrutinib) prescribing information, BeOne Medicines USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e08fe23-d70e-424c-bc51-1222e320f902), 버전 2026-09-04; 확인일 2026-11-19). 알려진 정보에 따르면 Zanubrutinib은 선택성이 높은 차세대 BTK 억제제이며, BTK 신호전달은 B세포 악성 종양(CLL/SLL, 발덴스트롬 마크로글로불린혈증 등)과 밀접하게 관련됩니다.

TxGNN 모델(딥러닝)의 높은 점수는 CLL 같은 림프구성 백혈병에서의 확립된 활성과 '백혈병'이라는 관련 질환 간에 모델이 학습한 유사성을 반영한 것일 수 있으며, 생물학적 근거는 아닙니다. BTK는 B세포 질환의 핵심 표적이지만 골수성 백혈병에서의 의존성은 확립되지 않았습니다. 일부 전임상 연구에서 AML 모세포에 BTK가 발현된다고 보고되었으나, 이번에 수집된 데이터로는 뒷받침되지 않습니다. 따라서 기전상 타당성은 제한적입니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT05665530](https://clinicaltrials.gov/study/NCT05665530) | Phase 1 | 완료 | 86 | 재발/불응성 혈액 악성 종양에서 CDK9 억제제 PRT2527 단독 또는 zanubrutinib·venetoclax 병용의 안전성·효능 평가. Zanubrutinib은 병용 파트너이며 골수성 백혈병에 대한 직접 근거는 아님 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [39647999](https://pubmed.ncbi.nlm.nih.gov/39647999/) | 2025 | RCT | J Clin Oncol | 미치료 CLL/SLL에서 zanubrutinib vs 벤다무스틴+리툭시맙 (SEQUOIA, 중앙 5년 추적) |
| [34959482](https://pubmed.ncbi.nlm.nih.gov/34959482/) | 2021 | Review | Pharmaceutics | 만성 백혈병(CML, CLL)에서의 TKI 치료 개관 |
| [36402930](https://pubmed.ncbi.nlm.nih.gov/36402930/) | 2023 | Review | Leukemia | 발덴스트롬 마크로글로불린혈증에서 BTK 억제제 활용 |
| [37150651](https://pubmed.ncbi.nlm.nih.gov/37150651/) | 2023 | Review | Clin Lymphoma Myeloma Leuk | BTK 억제제 투여 환자의 B형간염 재활성화 |
| [42192981](https://pubmed.ncbi.nlm.nih.gov/42192981/) | 2026 | Review | Cancers | CLL에서 BTK 억제제의 저감마글로불린혈증 및 감염 위험 |
| [36400069](https://pubmed.ncbi.nlm.nih.gov/36400069/) | 2023 | Cohort | Lancet Haematol | 이전 BTK 억제제 불내성 B세포 악성 종양에서 zanubrutinib의 2상 단일군 시험 |
| [40334067](https://pubmed.ncbi.nlm.nih.gov/40334067/) | 2025 | Cohort | Blood Adv | ibrutinib/acalabrutinib 불내성 CLL/SLL에서 zanubrutinib의 내약성과 효능 (업데이트) |
| [40829104](https://pubmed.ncbi.nlm.nih.gov/40829104/) | 2026 | Cohort | Blood Adv | del(17p)/TP53 변이 CLL/SLL에서 zanubrutinib의 효능과 안전성 |
| [36325357](https://pubmed.ncbi.nlm.nih.gov/36325357/) | 2022 | Case report | Front Immunol | 발덴스트롬 마크로글로불린혈증과 B-ALL이 공존한 희귀 증례 |

위 문헌은 대부분 CLL/SLL 등 림프구성 질환에 관한 것으로, 골수성 백혈병에 대한 직접적 근거는 확인되지 않았습니다.

<!-- review:begin kr-lt-20261225-zanubrutinib-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Zanubrutinib을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT04170283](https://clinicaltrials.gov/study/NCT04170283) | A Study to Evaluate Long-term Safety of Zanubrutinib Regimens in Participants With B-Cell Malignancies Who Participated in BeiGene Parent Studies of Z… | Phase 3 | Active Not Recruiting | 955 | Inje University Busan Paik Hospital · Dong A University Hospital · National Cancer Center 외 2곳 | 2020-01-16 – 2026-12-31 |
| [NCT05100862](https://clinicaltrials.gov/study/NCT05100862) | A Study of Zanubrutinib Plus Anti-CD20 Versus Lenalidomide Plus Rituximab in Participants With Relapsed/Refractory Follicular or Marginal Zone Lymphom… | Phase 3 | Active Not Recruiting | 799 | Inje University Busan Paik Hospital · Dong A University Hospital · Pusan National University Hospital 외 10곳 | 2022-03-10 – 2030-06 |
| [NCT06073821](https://clinicaltrials.gov/study/NCT06073821) | Study of Sonrotoclax (BGB-11417) Plus Zanubrutinib (BGB-3111) Compared With Venetoclax Plus Obinutuzumab in Participants With Chronic Lymphocytic Leuk… | Phase 3 | Active Not Recruiting | 652 | National Cancer Center (Korea) · Seoul National University Bundang Hospital · The Catholic University of Korea, Seoul St Marys Hospital 외 3곳 | 2023-11-11 – 2032-12 |
| [NCT04662255](https://clinicaltrials.gov/study/NCT04662255) | Study of BTK Inhibitor LOXO-305 Versus Approved BTK Inhibitor Drugs in Patients With Mantle Cell Lymphoma (MCL) | Phase 3 | Active Not Recruiting | 500 | Gachon University Gil Medical Center · Seoul National University Hospital · Kosin University Gospel Hospital 외 2곳 | 2021-04-08 – 2030-06 |
| [NCT07277231](https://clinicaltrials.gov/study/NCT07277231) | A Study to Investigate Sonrotoclax (BGB-11417) Plus Zanubrutinib (BGB-3111) Compared With Venetoclax Plus Acalabrutinib in Adults With Previously Untr… | Phase 3 | Recruiting | 500 | The Catholic University of Korea, Seoul St Marys Hospital · Seoul National University Hospital · Asan Medical Center | 2026-01-22 – 2031-11 |
| [NCT06742996](https://clinicaltrials.gov/study/NCT06742996) | A Study to Investigate the Efficacy and Safety of Sonrotoclax Plus Zanubrutinib Compared With Placebo Plus Zanubrutinib in Adults With Relapsed/Refrac… | Phase 3 | Recruiting | 300 | Pusan National University Hospital · Samsung Medical Center · The Catholic University of Korea, Seoul St Marys Hospital 외 3곳 | 2025-03-05 – 2032-03-30 |
| [NCT02343120](https://clinicaltrials.gov/study/NCT02343120) | Study of the Safety and Pharmacokinetics of BGB-3111 in Subjects With B-Cell Lymphoid Malignancies | Phase 1/2 | Completed | 385 | Dong-A University Medical Centre · Inje University Busan Paik Hospital · National Cancer Center 외 1곳 | 2014-09-04 – 2021-03-31 |
| [NCT03332017](https://clinicaltrials.gov/study/NCT03332017) | A Study Comparing Obinutuzumab and BGB-3111 Versus Obinutuzumab Alone in Treating R/R Follicular Lymphoma | Phase 2 | Completed | 217 | Kyungpook National University Hospital · Seoul National University Bundang Hospital · Samsung Medical Center 외 1곳 | 2017-11-14 – 2024-12-27 |
| [NCT03846427](https://clinicaltrials.gov/study/NCT03846427) | Study of Zanubrutinib (BGB-3111) in Participants With Marginal Zone Lymphoma | Phase 2 | Completed | 68 | Severance Hospital Yonsei University Health System | 2019-02-19 – 2022-05-04 |
| [NCT02569476](https://clinicaltrials.gov/study/NCT02569476) | BGB 3111 in Combination With Obinutuzumab in Participants With B-Cell Lymphoid Malignancies | Phase 1 | Completed | 119 | Asan Medical Center · Gangnam Severance Hospital, Yonsei University Health System · Samsung Medical Center | 2016-01-13 – 2020-09-02 |
| [NCT05665530](https://clinicaltrials.gov/study/NCT05665530) | A Study of PRT2527 as Monotherapy and in Combination With Zanubrutinib or Venetoclax in Participants With R/R Hematologic Malignancies | Phase 1 | Completed | 86 | lnje University Busan Paik Hospital · Keimyung_University Dongsan Hospital · Samsung Medical Center | 2023-09-12 – 2026-01-21 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 11건이 확인되었고 그중 11건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-zanubrutinib-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202200854 | 브루킨사캡슐80밀리그램(자누브루티닙) | 흰색 내지 미백색의 가루가 든 흰색 내지 미백색의 불투명한 경질캡슐 | 비원메디슨코리아(유) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202200854/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 표적치료제 (BTK 억제제) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요 (일반적으로 CBC 등 혈액학적 검사 고려) |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 |

<!-- review:begin kr-lf-20261225-zanubrutinib-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Zanubrutinib의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M281881]자누브루티닙 | 1 |
| 업체 | 비원메디슨코리아(유) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-zanubrutinib-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건의 상호작용이 확인되었으며, 그중 주요(Major) 등급 항목은 다음과 같습니다.
  - Aprepitant, 아세틸살리실산(아스피린), Dexamethasone, Clarithromycin, Cobicistat, Deferasirox, Deferiprone, Samarium (153Sm) lexidronam, Ibritumomab tiuxetan, Tositumomab (I-131)
  - 중등도(Moderate) 항목 예: Cimetidine, Miconazole, Clotrimazole, Fenfluramine, Sibutramine, Troglitazone 등
- **문헌상 안전성 시사점**: BTK 억제제 투여 시 B형간염 재활성화, 저감마글로불린혈증 및 감염 위험이 보고되어 있습니다.

허가사항상의 경고·금기 정보는 이번 데이터에 포함되지 않았으므로 허가사항을 직접 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
골수성 백혈병에 대한 직접적인 임상시험이나 문헌이 없고, TxGNN 모델(딥러닝)의 높은 점수(0.9965)는 림프구성 백혈병 등 관련 질환 간에 모델이 학습한 유사성을 반영한 것일 수 있으며, 생물학적 근거는 아닙니다. BTK 신호전달은 B세포 질환의 표적이므로 골수성 백혈병에 대한 기전적 근거도 불충분합니다.

**진행하려면 필요한 것:**
- 허가 적응증 및 경고·금기 등 허가사항 원문 확보 (MFDS 첨부문서 PDF 분석)
- 상세한 작용 기전(MOA) 데이터 확보
- AML 등 골수성 질환에서 BTK 의존성을 보여주는 전임상 근거 검토
- 골수성 백혈병 환자를 대상으로 한 임상시험 근거 탐색 (현재 관련 시험은 병용 파트너로 언급된 1상 시험 1건뿐)
- 주요 약물 상호작용(CYP3A 관련 약물 등)에 대한 안전성 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Brukinsa (zanubrutinib) prescribing information, BeOne Medicines USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e08fe23-d70e-424c-bc51-1222e320f902) |
| 2026-12-01 | „허가되어 시판 중“ → 표 안내 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 11건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

