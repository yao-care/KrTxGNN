---
layout: default
title: Salmeterol
parent: 모델 예측만 (L5)
nav_order: 683
evidence_level: L5
indication_count: 3
monitor_inn: "salmeterol"
predicted_indications: ["respiratory malformation", "Rienhoff syndrome", "atopic eczema"]
last_modified_at: 2026-11-25
description: "Salmeterol: 예측 신규 적응증 호흡기 기형 (respiratory malformation) (근거 수준 L5). 기존 적응증: 기관지 확장제와 흡입용 코르티코스테로이드의 병용투여가 적절하다고 판단된 천식의 치료"
---

# Salmeterol
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **3** 건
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

## Salmeterol: 장기지속형 β2 작용제 → 호흡기 기형 (respiratory malformation)
{: .text-alpha }

## 한 문장 요약

Salmeterol은 기관지 평활근의 β2 수용체를 활성화하는 장기지속형 β2 작용제입니다.
TxGNN 모델은 **호흡기 기형(respiratory malformation)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 연구한 임상시험이나 문헌은 확인되지 않았습니다.
관련 임상시험 2건은 낭성 섬유증과 임신 중 천식을 다룬 간접 근거일 뿐입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 기관지 확장제와 흡입용 코르티코스테로이드의 병용투여가 적절하다고 판단된 천식의 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201400305/EE)) |
| 예측 신규 적응증 | 호흡기 기형 (respiratory malformation) |
| TxGNN 예측 점수 | 0.9991 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 7건 / 전체 7건) |
| 허가증 수 | 7건 (유효 7건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Salmeterol 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “살메테롤은 선택적 LABA이다. 시험관 내 연구에서 살메테롤은 알부테롤보다 베타 2 -아드레날린 수용체에 대해 최소 50배 더 선택적인 것으로 나타났다. 베타 2 -아드레날린 수용체는 기관지 평활근의 주된 아드레날린 수용체이고 베타 1 -아드레날린 수용체는 심장의 주된 수용체이지만, 인간의 심장에도 베타 2 -아드레날린 수용체가 존재하며 이는 전체 베타-아드레날린 수용체의 10% ~ 50%를 차지한다.” 영어 원문: "Salmeterol is a selective LABA. In vitro studies show salmeterol to be at least 50 times more selective for beta 2 -adrenoceptors than albuterol. Although beta 2 -adrenoceptors are the predominant adrenergic receptors in bronchial smooth muscle and beta 1 -adrenoceptors are the predominant receptors in the heart, there are also beta 2 -adrenoceptors in the human heart comprising 10% to 50% of the total beta-adrenoceptors." ([DailyMed: Serevent Diskus (salmeterol xinafoate) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12d9728e-6b5c-4aee-bfb0-745e542ed2e4), 버전 2022-10-10; 확인일 2026-11-19). 일반적으로 salmeterol은 β2 수용체 활성화로 세포 내 cAMP를 높여 기관지 평활근을 이완시키고, 섬모 운동과 점액섬모 청소를 촉진할 가능성이 있습니다. 이 때문에 일부 기도 질환에서 기도 청소에 도움이 될 수 있다는 가설이 가능합니다.

다만 "호흡기 기형"은 매우 넓은 범주이며, 제시된 근거는 선천성 구조 이상을 다루지 않습니다. 매우 높은 예측 점수는 질환 특이적 근거보다 이 약의 일반적인 호흡기 약리를 반영했을 가능성이 큽니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT00005110](https://clinicaltrials.gov/study/NCT00005110) | 해당 없음 | 중단(보류) | 정보 없음 | 낭성 섬유증에서 salmeterol과 albuterol의 6개월 장기 효과를 비교하는 연구. 낭성 섬유증은 구조적 기형이 아니어서 간접 근거에 그침 |
| [NCT01681979](https://clinicaltrials.gov/study/NCT01681979) | 해당 없음 | 완료 | 1 | 임신 중 천식 치료와 불량한 임신 결과의 빈도를 본 안전성 연구. 호흡기 기형의 치료 연구가 아님 |

## 문헌 근거

이 질환을 직접 다룬 문헌은 없으며, 아래는 관련 호흡기 주제의 문헌입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [34902004](https://pubmed.ncbi.nlm.nih.gov/34902004/) | 2022 | RCT | JAMA Pediatrics | 조산아의 폐기능 저하에 대한 흡입 스테로이드 단독 또는 LABA 병용 평가 |
| [15293609](https://pubmed.ncbi.nlm.nih.gov/15293609/) | 2004 | RCT | Eur Respir J | COPD에서 salmeterol의 운동 중 환기 반응에 대한 효과 |
| [20528601](https://pubmed.ncbi.nlm.nih.gov/20528601/) | 2010 | Review | J Asthma | 지속성 천식에서 ICS/LABA 병용 흡입제 검토 |
| [26229457](https://pubmed.ncbi.nlm.nih.gov/26229457/) | 2015 | Review | Int J Chron Obstruct Pulmon Dis | COPD에서 이중 기관지 확장 요법의 역할 |
| [20703071](https://pubmed.ncbi.nlm.nih.gov/20703071/) | 2010 | Case report | Arerugi | 천식으로 치료받던 원발성 섬모 운동 이상증 1례 |
| [37327273](https://pubmed.ncbi.nlm.nih.gov/37327273/) | 2023 | Case report | Medicine | 오말리주맙으로 치료된 폐 아스페르길루스 감염 1례 |

<!-- review:begin kr-lt-20261225-salmeterol-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Salmeterol을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00864812](https://clinicaltrials.gov/study/NCT00864812) | Clinical Outcomes of Tiotropium Plus Fluticasone Propionate/Salmeterol Compared With Tiotropium for Chronic Obstructive Pulmonary Disease (COPD) in Ko… | Phase 4 | Completed | 509 | Soonchunhyang University Bucheon Hospital · Inje university Pusan Paik hospital · Chonbuk national university hospital 외 29곳 | 2009-03 – 2010-03 |
| [NCT00480649](https://clinicaltrials.gov/study/NCT00480649) | Successful Control and Clinical Effectiveness Of SERETIDE(Salmeterol/Fluticasone Propionate) Study In Asthma.(SUCCESS) | Phase 4 | Completed | 424 | GSK Investigational Site | 2004-01 – 2005-09 |
| [NCT00712335](https://clinicaltrials.gov/study/NCT00712335) | The Effects of Montelukast on Smokers With Asthma | Phase 4 | Completed | 105 | Asthma and Allergy Center, Inje University Sanggye Paik Hospital | 2007-02 – 2011-05 |
| [NCT02924688](https://clinicaltrials.gov/study/NCT02924688) | A Phase III Parallel Group Study, Comparing the Efficacy, Safety and Tolerability of the Fixed Dose Combination (FDC) of Fluticasone Furoate+Umeclidin… | Phase 3 | Completed | 2436 | GSK Investigational Site | 2016-10-13 – 2019-02-22 |
| [NCT02554786](https://clinicaltrials.gov/study/NCT02554786) | A Multicenter Randomized 52 Week Treatment Double-blind, Triple Dummy Parallel Group Study to Assess the Efficacy and Safety of QMF149 Compared to Mom… | Phase 3 | Completed | 2216 | Novartis Investigative Site | 2015-12-29 – 2019-06-28 |
| [NCT02301975](https://clinicaltrials.gov/study/NCT02301975) | An Efficacy and Safety Study of Fluticasone Furoate/Vilanterol 100/25 Microgram (mcg) Inhalation Powder, Fluticasone Propionate/Salmeterol 250/50 mcg… | Phase 3 | Completed | 1526 | GSK Investigational Site | 2015-03-01 – 2016-11-25 |
| [NCT01147848](https://clinicaltrials.gov/study/NCT01147848) | HZA113091 Efficacy and Safety of Fluticasone Furoate/Vilanterol (GW642444) in Adults and Adolescents | Phase 3 | Completed | 810 | GSK Investigational Site | 2010-06 – 2011-07 |
| [NCT01772134](https://clinicaltrials.gov/study/NCT01772134) | Efficacy and Safety of the Addition of Fluticanse Propionate/Salmeterol (250/50mcg) Twice-daily to 2 Doses of Umeclidinium Bromide (62.5 or 125mcg) On… | Phase 3 | Completed | 617 | GSK Investigational Site | 2013-01-01 – 2013-07-22 |
| [NCT01772147](https://clinicaltrials.gov/study/NCT01772147) | Efficacy and Safety of the Addition of Fluticasone Propionate/Salmeterol (250/50mcg) Twice-daily to 2 Doses of Umeclidinium Bromide Inhalation Powder… | Phase 3 | Completed | 608 | GSK Investigational Site | 2013-01 – 2013-08 |
| [NCT01315249](https://clinicaltrials.gov/study/NCT01315249) | QVA149 Versus Fluticasone/Salmeterol in Patients With Chronic Obstructive Pulmonary Disease (COPD) | Phase 3 | Completed | 523 | Novartis Investigative Site | 2011-03 – 2012-03 |
| [NCT00662740](https://clinicaltrials.gov/study/NCT00662740) | Tiotropium/Salmeterol Inhalation Powder (Spiriva Handihaler and Salmeterol Polyethylene (PE) Capsule) in Chronic Obstructive Pulmonary Disease (COPD) | Phase 3 | Terminated | 220 | 1184.14.82001 Boehringer Ingelheim Investigational Site · 1184.14.82002 Boehringer Ingelheim Investigational Site · 1184.14.82003 Boehringer Ingelheim Investigational Site | 2008-04-15 – 2008-11-21 |
| [NCT00668772](https://clinicaltrials.gov/study/NCT00668772) | Tiotropium/Salmeterol Inhalation Powder in COPD | Phase 3 | Terminated | 207 | 1184.15.82051 Boehringer Ingelheim Investigational Site · 1184.15.82052 Boehringer Ingelheim Investigational Site · 1184.15.82053 Boehringer Ingelheim Investigational Site | 2008-04-15 – 2008-11-21 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 12건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-salmeterol-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201400305 | 플루테롤흡입용캡슐500/50(플루티카손프로피오네이트,살메테롤) | 흰색 가루가 충전된 상,하부 무색투명한 흡입용 캡슐 (흡입용기인 한미핼러… | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201400305/EE) | 유효 |
| 201400307 | 플루테롤흡입용캡슐250/50(플루티카손프로피오네이트,살메테롤) | 흰색 가루가 충전된 상,하부 무색투명한 흡입용 캡슐 (흡입용기인 한미핼러… | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201400307/EE) | 유효 |
| 201400306 | 플루테롤흡입용캡슐100/50(플루티카손프로피오네이트,살메테롤) | 흰색 가루가 충전된 상,하부 무색투명한 흡입용 캡슐 (흡입용기인 한미핼러… | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201400306/EE) | 유효 |
| 201900814 | 콤포나콤팩트에어100/50 | 흰색가루가 충전된 포낭이 흰색 몸체와 연한 파란색의 마우스피스 커버로 구… | 대원제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201900814/EE) | 유효 |
| 201900815 | 콤포나콤팩트에어250/50 | 흰색가루가 충전된 포낭이 흰색 몸체와 파란색의 마우스피스 커버로 구성된… | 대원제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201900815/EE) | 유효 |

위 표는 허가 7건 중 5건입니다.

<!-- licenses:end -->

허가증은 총 7건이며, 위 표에는 5건만 나열했습니다.

<!-- review:begin kr-lf-20261225-salmeterol-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Salmeterol의 자료에는 허가 7건이 있고, 그중 7건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M241930]플루티카손프로피오네이트(미분화)\|[M258743]살메테롤지나포산염(미분화) | 3 |
| 주성분 (MFDS 원문) | [M245524]플루티카손프로피오네이드(미분화)\|[M258743]살메테롤지나포산염(미분화) | 3 |
| 주성분 (MFDS 원문) | 살메테롤지나포산염(미분화)/플루티카손프로피오네이트(미분화) | 1 |
| 업체 | 한미약품(주) | 3 |
| 업체 | 대원제약(주) | 3 |
| 업체 | 한국유나이티드제약(주) | 1 |
| 제형 구성 | 복합제 | 7 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 7건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-salmeterol-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 600건의 상호작용이 조회되었습니다. 주요 등급(Major)으로는 clarithromycin이 있습니다. 중등도(Moderate)로는 epinephrine, acarbose, famotidine, canagliflozin, dapagliflozin 등이 있고, 경미(Minor)로는 hydrocortisone, dexamethasone, budesonide 등 코르티코스테로이드가 있습니다.

그 외 경고와 금기 등 허가사항 기반 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
호흡기 기형을 직접 연구한 임상시험이나 문헌이 없어 근거 수준은 L5입니다. 높은 예측 점수는 모델 예측일 뿐이며, 제시된 시험은 낭성 섬유증과 임신 중 천식을 다룬 간접 근거에 그칩니다.

**진행하려면 필요한 것:**
- 구체적인 호흡기 기형 아형을 정의하고, 해당 질환을 직접 다룬 임상 또는 전임상 근거 확보
- 작용 기전(MOA) 데이터 보완
- 허가 적응증 텍스트와 경고·금기 등 허가사항 안전성 정보 확보
- 병용 약물(특히 강력한 CYP3A4 억제제)과 심혈관계 영향에 대한 안전성 모니터링 계획 수립

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Serevent Diskus (salmeterol xinafoate) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12d9728e-6b5c-4aee-bfb0-745e542ed2e4) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 7건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

