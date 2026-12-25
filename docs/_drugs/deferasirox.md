---
layout: default
title: Deferasirox
parent: 중등도 근거 (L3-L4)
nav_order: 256
evidence_level: L4
indication_count: 5
last_modified_at: 2026-11-24
description: "Deferasirox: 예측 신규 적응증 HIV 감염증 (HIV infectious disease) (근거 수준 L4). 기존 적응증: 수혈의존성 헤모시데린침착증의 치료"
monitor_inn: "DEFERASIROX"
predicted_indications: ["HIV infectious disease", "chronic hepatitis C virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia", "dermatofibrosarcoma protuberans"]
---

# Deferasirox
{: .fs-9 }

근거 수준: **L4** | 예측 적응증: **5** 건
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

## Deferasirox: 철 과다증에서 HIV 감염증으로
{: .text-alpha }

## 한 문장 요약

Deferasirox는 철 킬레이트제로, 한국에서 만성 철 과다 상태 치료제로 시판되고 있습니다. TxGNN 모델은 **HIV 감염증(HIV infectious disease)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 **임상시험은 0건**이며 **문헌 2편**(리뷰 1편, 전임상 1편)만 있어 연구 가설 수준의 근거입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 수혈의존성 헤모시데린침착증의 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201607130/EE)) |
| 예측 신규 적응증 | HIV 감염증 (HIV infectious disease) |
| TxGNN 예측 점수 | 0.9940 |
| 근거 수준 | L4 |
| 한국 시판 현황 | 시판 중 (유효 허가 15건 / 전체 18건) |
| 허가증 수 | 18건 (유효 15건) |
| 권장 결정 | Hold (연구 과제로 분류) |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Deferasirox 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “Exjade(데페라시록스)는 철(Fe 3+ 형태)에 선택적인 경구 활성 킬레이트제이다. 이는 철과 2:1 비율로 높은 친화성으로 결합하는 세자리 리간드이다. 데페라시록스는 아연 및 구리에 대한 친화성이 매우 낮지만, 데페라시록스 투여 후 이들 미량 금속의 혈청 농도가 다양한 정도로 감소한다.” 영어 원문: "Exjade (deferasirox) is an orally active chelator that is selective for iron (as Fe 3+ ). It is a tridentate ligand that binds iron with high affinity in a 2:1 ratio. Although deferasirox has very low affinity for zinc and copper there are variable decreases in the serum concentration of these trace metals after the administration of deferasirox." ([DailyMed: Exjade (deferasirox) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3495a70c-870c-4968-940e-8baea152cf85), 버전 2026-01-28; 확인일 2026-11-19). 알려진 정보에 따르면 deferasirox는 철 킬레이트제로, 체내 과잉 철을 결합해 배출시키는 약물입니다.

HIV-1 복제는 세포 내 철 상태의 영향을 받는 것으로 알려져 있습니다. 2021년 전임상 연구(PMID 34550543)에 따르면 엔도리소좀 내 철은 HIV-1 Tat 단백질의 올리고머화와 β-catenin 발현에 영향을 주어 HIV-1 LTR 전사 활성화를 억제합니다. 철 가용성을 조절하는 약물이 HIV 병태에 관여할 가능성은 있으나, 간접적인 기전적 추정에 불과합니다.

HIV 환자를 대상으로 한 임상 자료는 없습니다. 0.994라는 높은 점수는 계산 모델의 예측일 뿐 임상 근거를 대체하지 못합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [34550543](https://pubmed.ncbi.nlm.nih.gov/34550543/) | 2021 | 전임상/in vitro | Journal of Neurovirology | 엔도리소좀 철이 Tat 올리고머화와 β-catenin 발현을 높여 HIV-1 LTR 전사 활성화를 억제함 |
| [16529348](https://pubmed.ncbi.nlm.nih.gov/16529348/) | 2006 | Review | J Am Pharm Assoc | 신약(ramelteon, tipranavir, nepafenac, deferasirox) 소개. 초록 없음, HIV에 대한 deferasirox 효능 근거는 아님 |

<!-- review:begin kr-lt-20261225-deferasirox-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Deferasirox을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00171821](https://clinicaltrials.gov/study/NCT00171821) | A Study Assessing the Efficacy and Safety of Deferasirox in Patients With Transfusion-dependent Iron Overload | Phase 3 | Completed | 1784 | Novartis Investigative Site | 2005-04 – 2010-07 |
| [NCT01868477](https://clinicaltrials.gov/study/NCT01868477) | Combination Study of Deferasirox and Erythropoietin in Patients With Low- and Int-1-risk Myelodysplastic Syndrome. | Phase 2 | Completed | 28 | Novartis Investigative Site | 2014-01-28 – 2017-04-05 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-deferasirox-1 -->

## 한국 시판 정보

허가 적응증 원문은 링크 형태로만 제공되어 요약하지 않았습니다. 주요 허가 5건은 다음과 같습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201607130 | 엑스자이드필름코팅정90밀리그램(데페라시록스) | 밝은 파랑색의 모서리가 있는 양면이 볼록한 타원형의 필름코팅정 | 한국노바티스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201607130/EE) | 유효 |
| 201607128 | 엑스자이드필름코팅정180밀리그램(데페라시록스) | 파랑색의 모서리가 있는 양면이 볼록한 타원형의 필름코팅정 | 한국노바티스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201607128/EE) | 유효 |
| 201607129 | 엑스자이드필름코팅정360밀리그램(데페라시록스) | 진한 파랑색의 모서리가 있는 양면이 볼록한 타원형의 필름코팅정 | 한국노바티스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201607129/EE) | 유효 |
| 201701836 | 엑스페리드산500밀리그램(데페라시록스) | 흰색 또는 미황색의 산제 | 건일제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201701836/EE) | 유효 |
| 201604618 | 페듀로우현탁액(데페라시록스) | 백색 또는 미황색의 메론향과 바나나향이 나는 액이 불투명한 백색의 플라스… | 대원제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201604618/EE) | 유효 |

위 표는 허가 18건 중 5건입니다.

<!-- licenses:end -->

이 외에도 확산정(헤모시록스), 산제(헤모자이드, 엑스페리드) 등의 허가가 있습니다(허가 건수와 상태는 빠른 개요와 위 표 참조).

<!-- review:begin kr-lic-20261201s-deferasirox-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “이 외에도 확산정(헤모시록스), 산제(헤모자이드, 엑스페리드) 등 총 15건이 유효 상태입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-deferasirox-1 -->

<!-- review:begin kr-lf-20261225-deferasirox-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Deferasirox의 자료에는 허가 18건이 있고, 그중 15건이 유효하며 3건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M102737]데페라시록스 | 15 |
| 업체 | 건일제약(주) | 4 |
| 업체 | 신풍제약(주) | 4 |
| 업체 | 한국노바티스(주) | 3 |
| 업체 | (주)한국팜비오 | 3 |
| 업체 | 대원제약(주) | 1 |
| 제형 구성 | 단일제 | 15 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 15건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-deferasirox-1 -->

## 안전성 고려사항

- **약물 상호작용**: 조회된 상호작용은 총 100건이며, 그중 주요(Major) 등급은 다음과 같습니다.
  - 코르티코스테로이드: hydrocortisone, dexamethasone, betamethasone, triamcinolone
  - amphotericin B 제제 (일반, lipid complex, cholesteryl sulfate, liposomal)
  - 아세틸살리실산(aspirin)
  - 5-ASA 계열: mesalazine, balsalazide
- **중등도(Moderate) 상호작용**: rabeprazole, pioglitazone, alosetron, aprepitant, clarithromycin, saxagliptin, 수산화알루미늄, cisapride, dexfenfluramine 등
- **지식그래프 기반 금기 관련 질환** (허가 문구가 아닌 TxGNN 지식그래프 정보): 간부전, 신장 질환, 간경변, 혈소판감소증, 호중구감소증, 무과립구증, 빈혈, 고빌리루빈혈증, 길버트 증후군, 신기능 장애, 활동성 소화성 궤양, 다발성 장기 부전 증후군, 암 등

허가사항의 경고 및 금기 문구는 이번 자료에 포함되지 않았으므로 허가사항을 직접 확인해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
HIV에 대한 임상시험이 없고, 지지 근거는 간접적인 전임상 연구 1편뿐입니다. 높은 TxGNN 점수만으로는 진행 근거가 되지 않으므로 연구 가설 단계로 유지합니다.

**진행하려면 필요한 것:**
- HIV 모델에서 deferasirox의 항바이러스 효과를 검증하는 추가 전임상 연구
- 상세한 약물 작용 기전(MOA) 데이터 확보
- 한국 허가사항(경고·금기·적응증) 원문 확인 및 안전성 검토
- HIV 환자에서 간·신장 독성과 혈구감소 위험을 평가할 안전성 계획

**참고: 다른 예측 적응증**
- 만성 C형 간염: 근거 수준 L4, 간접 근거뿐이며 Hold
- 보행 실조·언어 상실을 동반한 신경발달장애, 이전 분류 체계의 가족성 복합 고지혈증, 융기성 피부섬유육종: 모두 L5(모델 예측만 존재), Hold

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Exjade (deferasirox) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3495a70c-870c-4968-940e-8baea152cf85) |
| 2026-12-01 | „총 15건이 유효“ → 다른 허가가 있음 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 15건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

