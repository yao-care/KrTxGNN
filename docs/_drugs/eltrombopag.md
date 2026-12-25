---
layout: default
title: Eltrombopag
parent: 모델 예측만 (L5)
nav_order: 303
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-25
description: "Eltrombopag: 예측 신규 적응증 HIV 감염 질환 (HIV infectious disease) (근거 수준 L5). 기존 적응증: 1. 코르티코스테로이드 또는 면역글로불린 또는 비장절제술에 충분한 반응을 보이지 않은 만성 면역성(특발성)…"
monitor_inn: "eltrombopag"
predicted_indications: ["HIV infectious disease"]
---

# Eltrombopag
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

## Eltrombopag: 혈소판감소증 치료제에서 HIV 감염 질환으로
{: .text-alpha }

## 한 문장 요약

Eltrombopag은 트롬보포이에틴 수용체(TPO-R) 작용제로, 한국에서 엘팍정·레볼레이드정 등으로 시판되고 있습니다. TxGNN 모델은 **HIV 감염 질환(HIV infectious disease)**에 효과가 있을 수 있다고 예측했으나, 이는 항바이러스 효과가 아니라 HIV 관련 혈소판감소증 등 지지요법 측면의 연관성으로 보입니다. 현재 **1건의 임상시험**(조기 종료)과 **8편의 문헌**이 있으며, 대부분 증례 보고와 리뷰입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 코르티코스테로이드 또는 면역글로불린 또는 비장절제술에 충분한 반응을 보이지 않은 만성 면역성(특발성) 혈소판 감소증 환자에서의 저혈소판증 치료. 이 약은 출혈의 위험이 증가하는 임상적 상태의 저혈소판증을 갖는 환자에서만 사용한다. 혈소판 수를 정상화시키기 위한 목적으로 사용하지… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202300820/EE)) |
| 예측 신규 적응증 | HIV 감염 질환 (HIV infectious disease) |
| TxGNN 예측 점수 | 0.9926 |
| 근거 수준 | L5 (모델 예측 중심. 아래 설명 참조) |
| 한국 시판 현황 | 시판 중 (유효 허가 7건 / 전체 7건) |
| 허가증 수 | 7건 (유효 7건) |
| 권장 결정 | Hold |

> **근거 수준 판정 참고:** 유일한 Phase 3 시험(NCT00678587)은 조기 종료되었고, 만성 간질환 환자의 혈소판감소증을 대상으로 한 것이어서 HIV와의 직접 연관성이 확인되지 않습니다. 따라서 L1 조건(완료된 Phase 3 RCT 2건 이상)을 충족하지 않습니다. 실제 근거는 증례 보고와 소규모 증례 시리즈 수준이며, 보수적으로 L5(모델 예측 중심)로 판정했습니다.

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 확보되지 않았습니다. 알려진 약리학에 따르면 eltrombopag은 TPO 수용체를 자극하여 거핵구 분화와 혈소판 생성을 촉진합니다. 항바이러스 작용이 아니라 혈소판 감소를 교정하는 방식입니다.

HIV와의 연관성은 주로 HIV 관련 면역성 혈소판감소증(ITP 유사)과 HIV 관련 재생불량빈혈에서 나타납니다. TxGNN 모델(딥러닝)의 점수(0.9926)는 HIV 자체에 대한 직접 효과보다는 혈소판감소증/ITP 등 관련 질환 사이에서 모델이 학습한 유사성을 반영했을 가능성이 높으며, 생물학적 근거는 아닙니다.

추가로 eltrombopag은 철 킬레이트 작용이 있으며, 2020년 한 스크리닝 연구에서 HIV-1 프로바이러스 전사 조절 가능성이 보고되었습니다. 다만 이는 전임상 단계로 가설 수립 수준입니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT00678587](https://clinicaltrials.gov/study/NCT00678587) | Phase 3 | 조기 종료 | 292 | 만성 간질환 환자의 혈소판감소증에서 침습적 시술 전후 혈소판 수혈 필요성 감소 평가 (무작위, 이중맹검, 위약대조). HIV와의 직접 연관성은 확인되지 않음 (관련성 등급 B) |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [25504472](https://pubmed.ncbi.nlm.nih.gov/25504472/) | 2015 | 증례 시리즈 | J Int Assoc Provid AIDS Care | 난치성 HIV 관련 ITP에서 TPO 수용체 작용제 사용 초기 경험 |
| [22992580](https://pubmed.ncbi.nlm.nih.gov/22992580/) | 2012 | 증례 보고 | AIDS | 난치성 HIV 관련 면역재구성 혈소판감소증에서 비장절제 없이 eltrombopag 성공적 사용 |
| [25333665](https://pubmed.ncbi.nlm.nih.gov/25333665/) | 2014 | 증례 보고 | AIDS | HIV 관련 재생불량빈혈에서 3계열 혈액학적 반응, 면역조절 역할 시사 |
| [19932434](https://pubmed.ncbi.nlm.nih.gov/19932434/) | 2009 | 리뷰 | Hematol Oncol Clin North Am | HCV, HIV, H. pylori 등 감염에 의한 만성 면역성 혈소판감소증 |
| [19245929](https://pubmed.ncbi.nlm.nih.gov/19245929/) | 2009 | 리뷰 | Semin Hematol | 간염 및 기타 감염 관련 면역성 혈소판감소증의 치료 전략 |
| [32977702](https://pubmed.ncbi.nlm.nih.gov/32977702/) | 2020 | 시험관 내 스크리닝 (전임상) | Viruses | FDA 승인 약물 라이브러리에서 HIV-1 프로바이러스 전사 조절 물질 탐색 |
| [24128106](https://pubmed.ncbi.nlm.nih.gov/24128106/) | 2013 | 증례 보고 | Farm Hosp | 만성 C형 간염 환자의 혈소판감소증에 eltrombopag 사용 (2례) |
| [28043314](https://pubmed.ncbi.nlm.nih.gov/28043314/) | 2016 | 증례 보고 | J Coll Physicians Surg Pak | B형 간염에 의한 거대적혈모구성 빈혈 및 중증 혈소판감소증 |

<!-- review:begin kr-lt-20261225-eltrombopag-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Eltrombopag을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01098487](https://clinicaltrials.gov/study/NCT01098487) | A Longitudinal 2-year Bone Marrow Study of Eltrombopag in Previously Treated Adults, With Chronic Immune (Idiopathic) Thrombocytopenic Purpura (ITP) | Phase 4 | Completed | 167 | GSK Investigational Site | 2010-05 – 2014-05 |
| [NCT01957176](https://clinicaltrials.gov/study/NCT01957176) | A Rollover Study to Provide Continued Treatment With Eltrombopag | Phase 4 | Completed | 22 | Novartis Investigative Site | 2013-10-15 – 2022-02-23 |
| [NCT00529568](https://clinicaltrials.gov/study/NCT00529568) | Eltrombopag To Initiate And Maintain Interferon Antiviral Treatment To Benefit Subjects With Hepatitis C Liver Disease | Phase 3 | Completed | 759 | GSK Investigational Site | 2007-10 – 2011-08 |
| [NCT00516321](https://clinicaltrials.gov/study/NCT00516321) | Eltrombopag To Initiate And Maintain Interferon Antiviral Treatment To Subjects With Hepatitis C Related Liver Disease | Phase 3 | Completed | 687 | GSK Investigational Site | 2007-10 – 2011-05 |
| [NCT02158936](https://clinicaltrials.gov/study/NCT02158936) | A Study of Eltrombopag or Placebo in Combination With Azacitidine in Subjects With International Prognostic Scoring System (IPSS) Intermediate-1, Inte… | Phase 3 | Terminated | 356 | Novartis Investigative Site | 2014-06-10 – 2016-04-30 |
| [NCT00351468](https://clinicaltrials.gov/study/NCT00351468) | EXTEND (Eltrombopag Extended Dosing Study) | Phase 3 | Completed | 302 | Novartis Investigative Site | 2006-06 – 2015-07 |
| [NCT00678587](https://clinicaltrials.gov/study/NCT00678587) | Eltrombopag To Reduce The Need For Platelet Transfusion In Subjects With Chronic Liver Disease And Thrombocytopenia Undergoing Elective Invasive Proce… | Phase 3 | Terminated | 292 | GSK Investigational Site | 2008-06 – 2009-10 |
| [NCT05653219](https://clinicaltrials.gov/study/NCT05653219) | A Study of Efficacy and Safety of Ianalumab Versus Placebo in Addition to Eltrombopag in Primary Immune Thrombocytopenia Patients Who Failed Steroids | Phase 3 | Active Not Recruiting | 152 | Novartis Investigative Site | 2023-02-02 – 2028-04-08 |
| [NCT01440374](https://clinicaltrials.gov/study/NCT01440374) | A Three-part Study of Eltrombopag in Thrombocytopenic Subjects With Myelodysplastic Syndromes or Acute Myeloid Leukemia | Phase 2 | Completed | 162 | Novartis Investigative Site | 2011-09 – 2015-12 |
| [NCT01890746](https://clinicaltrials.gov/study/NCT01890746) | A Safety and Efficacy Study of Eltrombopag in Subjects With AML | Phase 2 | Completed | 148 | Novartis Investigative Site | 2013-09-05 – 2017-01-25 |
| [NCT02998645](https://clinicaltrials.gov/study/NCT02998645) | Eltrombopag Combined With Cyclosporine as First Line Therapy in Patients With Severe Acquired Aplastic Anemia | Phase 2 | Completed | 54 | Novartis Investigative Site | 2017-05-11 – 2022-05-30 |
| [NCT04328727](https://clinicaltrials.gov/study/NCT04328727) | Combination of Eltrombopag With Immunosuppressive Therapy in East-Asian Patients With Severe Aplastic Anemia | Phase 2 | Completed | 36 | Novartis Investigative Site | 2020-11-04 – 2024-12-06 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 13건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-eltrombopag-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202300820 | 엘팍정25밀리그램(엘트롬보팍올라민) | 흰색의 양면이 볼록한 원형 필름 코팅 정제 | (주)한국팜비오 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202300820/EE) | 유효 |
| 202300821 | 엘팍정50밀리그램(엘트롬보팍올라민) | 갈색의 양면이 볼록한 원형 필름 코팅 정제 | (주)한국팜비오 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202300821/EE) | 유효 |
| 201002060 | 레볼레이드정25밀리그램(엘트롬보팍올라민) | 흰색의 양면이 볼록한 원형 필름 코팅 정제 | 한국노바티스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201002060/EE) | 유효 |
| 201002061 | 레볼레이드정50밀리그램(엘트롬보팍올라민) | 갈색의 양면이 볼록한 원형 필름 코팅 정제 | 한국노바티스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201002061/EE) | 유효 |

위 표는 허가 7건 중 4건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-eltrombopag-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Eltrombopag의 자료에는 허가 7건이 있고, 그중 7건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M249549]엘트롬보팍올라민 | 4 |
| 주성분 (MFDS 원문) | 엘트롬보팍올라민 | 3 |
| 업체 | 에스케이플라즈마(주) | 3 |
| 업체 | (주)한국팜비오 | 2 |
| 업체 | 한국노바티스(주) | 2 |
| 제형 구성 | 단일제 | 7 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 7건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-eltrombopag-1 -->

## 안전성 고려사항

허가사항의 경고 및 금기 정보는 이번 데이터에 포함되어 있지 않으므로, 안전성 정보는 허가사항을 참조하세요.

- **지식그래프 기반 금기 관련 질환 (허가 문서 기준 아님):** 신장 질환, 간 질환(급성 간부전, 간염 포함), 담낭 질환, 빈혈, 고빌리루빈혈증(길버트 증후군 포함), 백혈구감소증, 골수이형성증후군, 혈소판증가증, 간정맥 혈전증(버드-키아리 증후군). 실제 허가사항과 대조 확인이 필요합니다.
- **약물 상호작용:** 총 135건이 조회되었습니다. 이 중 주요 항목은 다음과 같습니다.
  - **Major:** Eluxadoline
  - **Moderate:** 칼슘·마그네슘·알루미늄 함유 제산제 및 보충제(탄산칼슘, 수산화마그네슘, 수산화알루미늄 등), 철분, 카올린, Attapulgite, Glyburide. 다가 양이온 제제와의 상호작용은 흡수 저하 가능성과 관련될 수 있으므로 복용 간격 확인이 필요합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 점수는 높지만, HIV에 대한 직접 근거는 소수의 증례 보고와 증례 시리즈에 한정됩니다. 유일한 Phase 3 시험은 조기 종료되었고 HIV 대상이 아닙니다. 또한 효과는 항바이러스가 아닌 혈소판감소증 교정이라는 지지요법적 성격이어서, "HIV 감염 질환" 치료로 보기 어렵습니다.

**진행하려면 필요한 것:**
- 적응증을 "HIV 관련 혈소판감소증/ITP"로 구체화하여 재정의
- NCT00678587의 대상 집단, 종료 사유, 결과 공개 여부 확인
- HIV 관련 혈소판감소증 대상 전향적 임상시험 또는 체계적 문헌고찰 확보
- 허가사항(경고, 금기)을 확보하여 안전성 검토 수행 (특히 간 기능 이상 관련 위험)
- 작용 기전(MOA) 데이터 보완 (DrugBank 조회)
- 항레트로바이러스제와의 약물 상호작용 평가
- HIV-1 프로바이러스 전사 조절 가능성에 대한 전임상 재현 연구

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 7건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

