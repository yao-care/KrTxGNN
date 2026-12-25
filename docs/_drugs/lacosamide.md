---
layout: default
title: Lacosamide
parent: 모델 예측만 (L5)
nav_order: 452
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-25
description: "Lacosamide: 예측 신규 적응증 조증 양극성장애 (manic bipolar affective disorder) (근거 수준 L5). 기존 적응증: 16세 이상의 뇌전증 환자에서 2차성 전신발작을 동반하거나 동반하지 않는 부분발작 치료의 부가요법"
monitor_inn: "Lacosamide"
predicted_indications: ["manic bipolar affective disorder", "Tourette syndrome", "trichotillomania", "nephrogenic syndrome of inappropriate antidiuresis", "migraine disorder", "insomnia (disease)", "migraine with brainstem aura", "myofascial pain syndrome", "obsessive-compulsive disorder", "papillary conjunctivitis"]
---

# Lacosamide
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **10** 건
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

## Lacosamide: 간질(부분발작)에서 조증 양극성장애로
{: .text-alpha }

## 한 문장 요약

Lacosamide는 전압 의존성 나트륨 채널을 조절하는 항전간제로, 한국에서 허가되어 시판 중입니다(허가 건수와 상태는 빠른 개요 참조).
TxGNN 모델은 **조증 양극성장애(manic bipolar affective disorder)**에 효과가 있을 수 있다고 예측합니다.
다만 이를 직접 뒷받침하는 **임상시험은 0건**이고, 관련 **문헌 14편**도 대부분 소규모 후향 연구, 증례 보고, 리뷰입니다.

<!-- review:begin kr-lic-20261125b-lacosamide-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “Lacosamide는 전압 의존성 나트륨 채널을 조절하는 항전간제로, 한국에서 18건이 허가되어 시판 중입니다.” 식품의약품안전처 의약품안전나라(nedrug) 현행 허가 목록(2026-11-25 데이터) 기준으로 수정했습니다: 허가 건수가 자료와 맞지 않습니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125b-lacosamide-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 16세 이상의 뇌전증 환자에서 2차성 전신발작을 동반하거나 동반하지 않는 부분발작 치료의 부가요법 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201605711/EE)) |
| 예측 신규 적응증 | 조증 양극성장애 (manic bipolar affective disorder) |
| TxGNN 예측 점수 | 0.9996 (전체 순위 1,349위) |
| 근거 수준 | L5 (관찰 연구 수준) |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 18건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 데이터에는 상세한 작용 기전 항목이 비어 있습니다. 다만 수집된 문헌에 따르면 Lacosamide는 전압 의존성 나트륨 채널의 **느린 비활성화(slow inactivation)**를 선택적으로 강화해 세포막을 안정화합니다. 또한 CRMP2 단백질과 상호작용하는 것으로 알려져 있습니다.

항전간제는 1950년대부터 정신과에서 기분 안정제로 널리 쓰였습니다. Lamotrigine, carbamazepine 같은 나트륨 채널 작용 약물이 대표적입니다. 신경 과흥분을 낮추는 기전이 조증 증상 조절에도 관련될 수 있다는 것이 예측의 논리적 배경입니다.

그러나 이 연관성은 기전상의 추정일 뿐입니다. 조증 환자를 대상으로 한 임상시험은 없고, 직접 근거는 양극성장애 환자 대상 30일 후향 비교 연구와 양극성 우울증 12주 공개 라벨 파일럿 시험 정도입니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [30251375](https://pubmed.ncbi.nlm.nih.gov/30251375/) | 2018 | 후향 코호트 | Psychiatry Clin Neurosci | 간질이 없는 양극성장애 환자에서 Lacosamide를 30일간 사용하고, 다른 항전간제를 쓴 후향 대조군과 비교 |
| [33666402](https://pubmed.ncbi.nlm.nih.gov/33666402/) | 2021 | 공개 라벨 파일럿 시험 | J Clin Psychopharmacol | 양극성 우울증에서 Lacosamide의 효능과 안전성을 12주간 평가 (조증이 아닌 우울 삽화 대상) |
| [29253680](https://pubmed.ncbi.nlm.nih.gov/29253680/) | 2018 | 전향 다기관 관찰 연구 | Epilepsy Behav | 난치성 국소 간질 환자에서 Lacosamide가 우울·불안 증상에 미치는 영향 평가 |
| [28845834](https://pubmed.ncbi.nlm.nih.gov/28845834/) | 2017 | 증례 보고 | Acta Biomed | PTSD 및 전두-측두엽 간질을 동반한 기분장애 환자에서 Lacosamide로 임상적 안정화 |
| [30275630](https://pubmed.ncbi.nlm.nih.gov/30275630/) | 2018 | 증례 보고 | Indian J Psychol Med | 양극성장애와 간질을 가진 환자에서 Lacosamide로 호중구감소증이 유발된 **안전성 신호** |
| [29957667](https://pubmed.ncbi.nlm.nih.gov/29957667/) | 2018 | 리뷰 | Ther Drug Monit | 항전간제 약물농도 모니터링 업데이트. 일부 항전간제가 양극성장애에도 사용됨을 언급 |
| [32693579](https://pubmed.ncbi.nlm.nih.gov/32693579/) | 2020 | 리뷰 | ACS Chem Neurosci | 신경퇴행성 질환에서 CRMP2의 약물 표적 가능성 (기전 배경) |
| [26220372](https://pubmed.ncbi.nlm.nih.gov/26220372/) | 2015 | 전임상(동물) | Epilepsy Res | 내측 측두엽 간질 모델에서 Lacosamide가 발작간 극파와 고주파 진동을 조절 (조증과 직접 관련 없음) |

<!-- review:begin kr-lt-20261225-lacosamide-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Lacosamide을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT03607851](https://clinicaltrials.gov/study/NCT03607851) | Efficacy and Safety of Rapid Titration Protocols of Lacosamide | Phase 4 | Completed | 75 | Seoul National University Hospital | 2018-08-03 – 2019-06-07 |
| [NCT01243177](https://clinicaltrials.gov/study/NCT01243177) | Trial Comparing the Efficacy and Safety of Lacosamide (LCM) to Carbamazepine Controlled-Release (CBZ-CR); Initial Monotherapy in Epilepsy; Subjects Ag… | Phase 3 | Completed | 888 | 525 · 521 · 518 외 6곳 | 2011-04 – 2015-08 |
| [NCT01465997](https://clinicaltrials.gov/study/NCT01465997) | Evaluating Long Term Safety of Lacosamide (LCM) to Carbamazepine Controlled-release (CBZ-CR); Initial Monotherapy in Epilepsy Subjects 16 Years and Ol… | Phase 3 | Completed | 551 | 525 · 521 · 518 외 5곳 | 2012-05 – 2017-01 |
| [NCT01964560](https://clinicaltrials.gov/study/NCT01964560) | A Clinical Study to Investigate the Efficacy and Safety of Lacosamide as an Add on Therapy in Children With Epilepsy With Partial-onset Seizures | Phase 3 | Completed | 540 | Ep0034 211 · Ep0034 210 · Ep0034 212 외 2곳 | 2014-08-13 – 2022-04-13 |
| [NCT01921205](https://clinicaltrials.gov/study/NCT01921205) | Study to Investigate Lacosamide as Add-on Therapy in Subjects ≥4 Years to <17 Years of Age With Partial Onset Seizures | Phase 3 | Completed | 404 | 211 · 210 · 212 외 2곳 | 2013-08-29 – 2017-01-24 |
| [NCT02477839](https://clinicaltrials.gov/study/NCT02477839) | Efficacy and Safety of Lacosamide as Adjunctive Therapy in Subjects ≥1 Month to <4 Years With Partial-onset Seizures | Phase 3 | Completed | 255 | Sp0967 212 · Sp0967 215 | 2015-06-05 – 2020-05-28 |
| [NCT02408523](https://clinicaltrials.gov/study/NCT02408523) | A Study to Assess the Safety and Efficacy of Lacosamide Versus Placebo (a Pill Without Active Medication) in Patients With Idiopathic Generalised Epil… | Phase 3 | Completed | 242 | Sp0982 940 · Sp0982 941 · Sp0982 944 | 2015-04 – 2019-06 |
| [NCT02408549](https://clinicaltrials.gov/study/NCT02408549) | Safety and Efficacy of Lacosamide as Additional Therapy in Patients Suffering From Epileptic Tonic-Clonic Seizures | Phase 3 | Completed | 239 | Ep0012 940 · Ep0012 941 · Ep0012 944 | 2015-08-03 – 2023-03-30 |
| [NCT02582866](https://clinicaltrials.gov/study/NCT02582866) | A Clinical Study to Investigate the Long-term Use of Lacosamide as Monotherapy in Subjects Who Completed Study SP0994 | Phase 3 | Completed | 106 | Sp1042 521 · Sp1042 518 · Sp1042 517 외 1곳 | 2016-01 – 2020-01 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 9건이 확인되었고 그중 9건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-lacosamide-1 -->

## 한국 시판 정보

허가 적응증 본문은 허가사항 링크로만 제공되어 요약하지 못했습니다. 아래 표의 링크에서 확인할 수 있습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201605711 | 라코정50밀리그램(라코사미드) | 분홍색의 타원형 필름코팅정 | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201605711/EE) | 유효 |
| 201700399 | 라코팻정50밀리그램(라코사미드) | 보라색의 타원형 필름코팅정 | 현대약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201700399/EE) | 유효 |
| 201605342 | 빔스크정200밀리그램(라코사미드) | 파란색의 타원형 필름코팅정제 | 에스케이케미칼(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201605342/EE) | 유효 |
| 201901941 | 빔스크주(라코사미드) | 무색투명한 액이 무색투명한 유리 바이알에 든 주사제 | 에스케이케미칼(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201901941/EE) | 유효 |
| 202000376 | 라코팻시럽(라코사미드) | 갈색병에 든 딸기향이 첨가된 무색 또는 연한 갈색의 시럽제 | 현대약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202000376/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

이 밖에 네오팻정(환인제약), 라사로틴정(고려제약) 등도 허가되어 있습니다. 제형은 정제, 주사제, 시럽제입니다.

<!-- review:begin kr-lic-20261125b-lacosamide-2 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “이 밖에 네오팻정(환인제약), 라사로틴정(고려제약) 등 총 18건이 허가되어 있습니다.” 식품의약품안전처 의약품안전나라(nedrug) 현행 허가 목록(2026-11-25 데이터) 기준으로 수정했습니다: 허가 건수가 자료와 맞지 않습니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125b-lacosamide-2 -->

<!-- review:begin kr-lf-20261225-lacosamide-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Lacosamide의 자료에는 허가 20건이 있고, 그중 18건이 유효하며 2건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M250562]라코사미드 | 18 |
| 업체 | 에스케이케미칼(주) | 5 |
| 업체 | 명인제약(주) | 4 |
| 업체 | 환인제약(주) | 4 |
| 업체 | 현대약품(주) | 3 |
| 업체 | 고려제약(주) | 2 |
| 제형 구성 | 단일제 | 18 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 18건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-lacosamide-1 -->

## 안전성 고려사항

허가사항의 경고·금기 본문은 이번 데이터에서 확보하지 못했으므로 허가사항을 직접 확인해야 합니다.

- **지식그래프 기반 금기 연관 질환**(허가 문구가 아니라 TxGNN 지식그래프의 약물-질환 금기 연결 정보입니다):
  - 심장 전도 및 부정맥 관련: 방실차단, 병적 동결절 증후군, 가족성 병적 동결절 증후군, 심방세동, 심방조동
  - 심혈관·자율신경 관련: 관상동맥질환, 심근허혈, 기립저혈압, 체위성 기립빈맥 증후군, 다계통 위축증
  - 장기 질환: 간 질환, 담낭 질환
- **문헌상 안전성 신호**: 양극성장애 환자에서 Lacosamide로 호중구감소증이 유발된 증례 보고가 있습니다(PMID 30275630).
- **약물 상호작용**: 조회된 상호작용은 총 25건이며, 아래는 그중 데이터에 표시된 20건입니다.
  - 주요(Major): Dolasetron, Ceritinib, Siponimod
  - 중등도(Moderate): Clarithromycin, Ethanol, Cobicistat, Chloroquine, Hydroxychloroquine, Mefloquine, Lidocaine, Ketoconazole, Pasireotide, Alectinib, Brigatinib, Crizotinib, Fingolimod, Idelalisib, Imatinib, Ozanimod, Sunitinib

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 점수는 매우 높지만 조증에 대한 임상시험이 없고, 직접 근거는 소규모 후향 연구와 증례 수준(L3)에 그칩니다. 호중구감소증 증례 같은 안전성 신호와 심장 전도 관련 금기 연결도 있어, 현 단계에서 진행을 권하기는 어렵습니다.

**진행하려면 필요한 것:**
- 조증 또는 양극성장애 환자를 대상으로 한 전향적 대조 임상시험 (현재 등록된 시험 없음)
- 허가사항(MFDS)의 경고·금기 본문 확보 (현재 차단 수준의 데이터 공백)
- 작용 기전 데이터 보강 및 기분 안정제(lamotrigine, carbamazepine 등)와의 비교 근거
- 심장 전도, 혈액학적 이상(호중구감소증) 모니터링 계획

**참고:** 같은 평가에서 **편두통(migraine disorder)**은 근거가 더 강합니다. 완료된 Phase 2 위약 대조 시험(NCT00440518, 218명), 완료된 Phase 3 시험(NCT05851781, propranolol 대비, 600명)과 이에 대응하는 RCT 논문(PMID 41863672)이 있습니다. 이 적응증은 별도 보고서로 우선 검토할 가치가 있습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-25 | 허가 정보: “Lacosamide는 전압 의존성 나트륨 채널을 조절하는 항전간제로, 한…” → 자료 기준으로 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-25 | 허가 정보: “이 밖에 네오팻정(환인제약), 라사로틴정(고려제약) 등 총 18건이 허가…” → 자료 기준으로 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 18건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 9건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

