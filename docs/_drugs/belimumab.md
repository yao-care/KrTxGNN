---
layout: default
title: Belimumab
parent: 모델 예측만 (L5)
nav_order: 132
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Belimumab: 예측 신규 적응증 원발성 혈소판 방출장애 (primary release disorder of platelets) (근거 수준 L5). 기존 적응증: 1. 표준요법으로 치료 중인 자가 항체 양성인 활동성 전신홍반루푸스 성인 및 소아(만 5세 이상) 환자의…"
monitor_inn: "BELIMUMAB"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "fetal and neonatal alloimmune thrombocytopenia", "severe nonproliferative diabetic retinopathy", "autosomal dominant macrothrombocytopenia"]
---

# Belimumab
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

## Belimumab: 허가 적응증에서 원발성 혈소판 방출장애로
{: .text-alpha }

## 한 문장 요약

Belimumab은 BLyS(BAFF)를 억제하는 단클론항체로, 한국에서 2건의 허가를 받아 시판되고 있습니다. 다만 허가 적응증 문구는 확인 가능한 형태로 제공되지 않았습니다.
TxGNN 모델은 **원발성 혈소판 방출장애(primary release disorder of platelets)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 **임상시험은 0건**, **문헌도 0편**입니다. 현재는 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 표준요법으로 치료 중인 자가 항체 양성인 활동성 전신홍반루푸스 성인 및 소아(만 5세 이상) 환자의 치료 2. 표준요법으로 치료 중인 활동성 루푸스 신장염 성인 환자의 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201307773/EE)) |
| 예측 신규 적응증 | 원발성 혈소판 방출장애 (primary release disorder of platelets) |
| TxGNN 예측 점수 | 0.9996 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Belimumab 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “BENLYSTA는 BLyS 특이적 억제제로, B세포 생존 인자인 가용성 BLyS가 B세포 상의 수용체에 결합하는 것을 차단한다. BENLYSTA는 B세포에 직접 결합하지 않지만, BLyS에 결합함으로써 자가반응성 B세포를 포함한 B세포의 생존을 억제하고, B세포가 면역글로불린을 생성하는 형질세포로 분화하는 것을 감소시킨다.” 영어 원문: "BENLYSTA is a BLyS-specific inhibitor that blocks the binding of soluble BLyS, a B-cell survival factor, to its receptors on B cells. BENLYSTA does not bind B cells directly, but by binding BLyS, BENLYSTA inhibits the survival of B cells, including autoreactive B cells, and reduces the differentiation of B cells into immunoglobulin-producing plasma cells." ([DailyMed: Benlysta (belimumab) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2fa3c528-1777-4628-8a55-a69dae2381a3), 버전 2026-10-30; 확인일 2026-11-19). 일반적으로 알려진 바에 따르면 Belimumab은 BLyS(BAFF)를 억제해 B세포 생존과 자가항체 생성을 줄이는 약물입니다.

원발성 혈소판 방출장애는 B세포가 주도하는 자가면역 질환이 아니라 유전적인 혈소판 기능 결함입니다. 따라서 BLyS 억제와의 기전상 연관성은 뚜렷하지 않습니다. 0.9996라는 높은 점수는 모델 예측일 뿐이며, 이를 뒷받침하는 시험이나 문헌은 없습니다.

### 참고: 그 외 예측 적응증

| 순위 | 예측 질환 | TxGNN 점수 | 기전상 평가 |
|-----|---------|-----------|-----------|
| 2 | 가성 폰빌레브란트병 | 0.9996 | 혈소판 GPIbα 기능획득 변이가 원인으로, BLyS 억제와 연관성이 불분명함 |
| 3 | 글란즈만 혈소판무력증 | 0.9988 | 인테그린 αIIbβ3 결핍이 원인임. 수혈 후 항체가 생기는 환자에서만 이론적 연관 가능성이 있으며 추측 수준임 |
| 4 | 태아·신생아 동종면역 혈소판감소증 | 0.9959 | 모체 동종항체가 매개하므로 B세포·항체 표적 치료와 가장 개연성이 높음. 그러나 임신 중 사용이 확립되어 있지 않고 IgG 태반 통과 및 태아 안전성이 큰 우려임 |
| 5 | 중증 비증식성 당뇨망막병증 | 0.9905 | 고혈당, VEGF, 염증이 주된 기전이며 BAFF/B세포 역할은 확립되지 않음 |
| 6 | 상염색체 우성 거대혈소판감소증 | 0.9904 | MYH9, TUBB1 등 유전 변이에 의한 생성 장애로, 면역 매개가 아님 |

모든 예측 적응증에서 임상시험과 문헌 근거가 없습니다.

<!-- review:begin kr-lt-20261225-belimumab-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Belimumab을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01705977](https://clinicaltrials.gov/study/NCT01705977) | Belimumab Assessment of Safety in SLE | Phase 4 | Completed | 4019 | GSK Investigational Site | 2012-11-27 – 2022-08-10 |
| [NCT00424476](https://clinicaltrials.gov/study/NCT00424476) | A Study of Belimumab in Subjects With Systemic Lupus Erythematosus (SLE) | Phase 3 | Completed | 865 | Kyungpook National Univesity Hospital · Eulji University Hospital · Inha University Hospital 외 7곳 | 2007-05 – 2010-03 |
| [NCT00712933](https://clinicaltrials.gov/study/NCT00712933) | A Continuation Trial for Subjects With Lupus That Completed Protocol HGS1006-C1056 or HGS1006-C1057 | Phase 3 | Completed | 738 | GSK Investigational Site | 2008-05-30 – 2016-12-09 |
| [NCT01345253](https://clinicaltrials.gov/study/NCT01345253) | GSK1550188 A 52 Week Study of Belimumab Versus Placebo in the Treatment of Subjects With Systemic Lupus Erythematosus (SLE) Located in Northeast Asia | Phase 3 | Completed | 709 | GSK Investigational Site | 2011-05-23 – 2018-09-21 |
| [NCT06716606](https://clinicaltrials.gov/study/NCT06716606) | A Study to Investigate the Long-term Safety and Efficacy of Belimumab in Adults With Interstitial Lung Disease (ILD) Associated With Systemic Sclerosi… | Phase 3 | Recruiting | 514 | GSK Investigational Site | 2024-12-12 – 2030-10-23 |
| [NCT01639339](https://clinicaltrials.gov/study/NCT01639339) | Efficacy and Safety of Belimumab in Patients With Active Lupus Nephritis | Phase 3 | Completed | 448 | GSK Investigational Site | 2012-07-12 – 2020-03-12 |
| [NCT06572384](https://clinicaltrials.gov/study/NCT06572384) | A Study of the Efficacy and Safety of Belimumab in Adults With Interstitial Lung Disease Associated With Connective Tissue Disease | Phase 3 | Recruiting | 440 | GSK Investigational Site | 2024-09-11 – 2029-10-25 |
| [NCT05878717](https://clinicaltrials.gov/study/NCT05878717) | A Study of the Efficacy and Safety of Belimumab in Adults With Systemic Sclerosis Associated Interstitial Lung Disease | Phase 2/3 | Recruiting | 300 | GSK Investigational Site | 2023-09-13 – 2029-10-25 |
| [NCT03312907](https://clinicaltrials.gov/study/NCT03312907) | A Study to Evaluate the Efficacy and Safety of Belimumab Administered in Combination With Rituximab to Adult Subjects With Systemic Lupus Erythematosu… | Phase 3 | Completed | 292 | GSK Investigational Site | 2018-03-01 – 2021-07-07 |
| [NCT01597622](https://clinicaltrials.gov/study/NCT01597622) | BEL114333, a Continuation Study of BEL113750 in Subjects With Systemic Lupus Erythematosus (SLE) in Northeast Asia, and in Japan Subjects Completing t… | Phase 3 | Completed | 142 | GSK Investigational Site | 2012-06-11 – 2018-09-13 |
| [NCT02119156](https://clinicaltrials.gov/study/NCT02119156) | Belimumab Treatment Holiday and Treatment Re-start Study in Lupus Patients | Phase 3 | Completed | 80 | GSK Investigational Site | 2014-05-13 – 2018-12-14 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 11건이 확인되었고 그중 11건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-belimumab-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201307773 | 벤리스타주400밀리그램(벨리무맙)(단클론항체, 유전자재조합) | 흰색 내지 흰색에 가까운 동결건조 덩어리가 무색 투명한 유리바이알에 든… | (주)글락소스미스클라인 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201307773/EE) | 유효 |
| 201307774 | 벤리스타주120밀리그램(벨리무맙)(단클론항체, 유전자재조합) | 흰색 내지 흰색에 가까운 동결건조 덩어리가 무색 투명한 유리바이알에 든… | (주)글락소스미스클라인 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201307774/EE) | 유효 |

<!-- licenses:end -->

두 제품 모두 (주)글락소스미스클라인이 허가받았습니다(허가 건수와 상태는 빠른 개요와 위 표 참조).

<!-- review:begin kr-lic-20261124c-belimumab-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “두 제품 모두 (주)글락소스미스클라인이 허가받은 단일제이며 현재 유효합니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-belimumab-1 -->

<!-- review:begin kr-lf-20261225-belimumab-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Belimumab의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M257212]벨리무맙 | 2 |
| 업체 | (주)글락소스미스클라인 | 2 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-belimumab-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 69건이 확인되었으며, 아래는 일부입니다.
  - **Major**: adalimumab, baricitinib, certolizumab pegol, BCG 생백신(Tice 균주)
  - **Moderate**: roflumilast, alefacept, alemtuzumab, anakinra, azathioprine, canakinumab, 파상풍 톡소이드 등 일부 백신
  - **Minor**: 아연 제제(아세트산, 글루콘산, 황산, 염화 아연)
  - 면역억제제·생백신과의 병용 시 감염 위험 등에 주의가 필요합니다.

그 외 경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 매우 높지만 임상시험과 문헌 근거가 전혀 없고(L5), 혈소판 기능 장애는 BLyS 억제와 기전상 연관성이 뚜렷하지 않습니다. 가장 개연성이 있는 태아·신생아 동종면역 혈소판감소증도 임신 중 안전성 문제로 가설 수준입니다.

**진행하려면 필요한 것:**
- 허가 적응증 원문 확인 (허가 문서 내려받아 분석)
- 허가사항의 경고 및 금기 정보 확보 (안전성 선별 진행의 전제 조건)
- 상세한 작용 기전(MOA) 데이터 확보
- 항체 매개 질환(예: 태아·신생아 동종면역 혈소판감소증)에 대한 전임상 연구와 태반 통과 및 태아 안전성 평가
- 관련 임상시험 및 문헌 재검색

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Benlysta (belimumab) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2fa3c528-1777-4628-8a55-a69dae2381a3) |
| 2026-11-24 | 단일·복합 표기: “두 제품 모두 (주)글락소스미스클라인이 허가받은 단일제이며 현재 유효합니…” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 11건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

