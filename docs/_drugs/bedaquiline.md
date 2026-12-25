---
layout: default
title: Bedaquiline
parent: 모델 예측만 (L5)
nav_order: 130
evidence_level: L5
indication_count: 4
monitor_inn: "Bedaquiline"
predicted_indications: ["vulvovaginal candidiasis", "fascioliasis", "urea cycle disorder", "esophageal candidiasis"]
last_modified_at: 2026-11-24
description: "Bedaquiline: 예측 신규 적응증 외음질 칸디다증 (vulvovaginal candidiasis) (근거 수준 L5). 기존 적응증: ○ 유효균종 결핵균 (Mycobacterium tuberculosis) ○ 적응증 성인(만 18세 이상)…"
---

# Bedaquiline
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **4** 건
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

## Bedaquiline: 항결핵제(ATP 합성효소 억제) → 외음질 칸디다증 (vulvovaginal candidiasis)
{: .text-alpha }

## 한 문장 요약

Bedaquiline의 한국 허가 자료상 제품은 단일 성분 제제입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). TxGNN 모델은 **외음질 칸디다증(vulvovaginal candidiasis)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 **임상시험은 0건**, **문헌도 0편**입니다.

<!-- review:begin kr-lic-20261201s-bedaquiline-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Bedaquiline은 한국에서 단일 성분 제제로 허가된 약물입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-bedaquiline-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | ○ 유효균종 결핵균 (Mycobacterium tuberculosis) ○ 적응증 성인(만 18세 이상) 및 청소년(만 12세 이상 18세 미만으로 체중 30kg 이상)의 다제내성 폐결핵에 대한 병용요법 다제내성 폐결핵이란 환자로부터 분리한 균주가 이소니아지드와 리팜피신에 대해 생체… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201401310/EE)) |
| 예측 신규 적응증 | 외음질 칸디다증 (vulvovaginal candidiasis) |
| TxGNN 예측 점수 | 0.9988 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Bedaquiline 처방 정보(Prescribing Information)의 “Mechanism of Action” 및 “Microbiology” 항목에 따르면(비공식 번역): “베다퀼린은 디아릴퀴놀린계 항마이코박테리아 약물이다. […] SIRTURO는 디아릴퀴놀린계 항마이코박테리아 약물로, M. tuberculosis의 에너지 생성에 필수적인 효소인 마이코박테리아 ATP(아데노신 5'-삼인산) 합성효소의 소단위 c에 결합하여 이 효소를 억제한다.” 영어 원문: "Bedaquiline is a diarylquinoline antimycobacterial drug. […] SIRTURO is a diarylquinoline antimycobacterial drug that inhibits mycobacterial ATP (adenosine 5'- triphosphate) synthase, by binding to subunit c of the enzyme that is essential for the generation of energy in M. tuberculosis." ([DailyMed: Sirturo (bedaquiline fumarate) prescribing information, Janssen Products, LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1534c9ae-4948-4cf4-9f66-222a99db6d0e), 버전 2025-10-17; 확인일 2026-11-19). 알려진 바에 따르면 bedaquiline의 표적은 마이코박테리아의 ATP 합성효소 소단위 c이며, 이는 검증된 항진균 표적이 아닙니다.

따라서 외음질 칸디다증에 적용할 수 있는 기전상 근거는 확립되어 있지 않습니다. 높은 예측 점수는 모델 내부의 연관 패턴에 따른 결과일 가능성이 크며, 임상적·문헌적 뒷받침은 없습니다.

<!-- review:begin kr-lt-20261225-bedaquiline-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Bedaquiline을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT07209761](https://clinicaltrials.gov/study/NCT07209761) | A Study of Quabodepistat-containing Regimens for the Treatment of Drug-resistant Pulmonary Tuberculosis | Phase 3 | Recruiting | 532 | The Catholic University of Korea, Incheon St. Mary's Hospital · Pusan National University Hospital · Asan Medical Center - Pulmonology | 2025-10-16 – 2028-09-29 |
| [NCT04630145](https://clinicaltrials.gov/study/NCT04630145) | A Study of Bedaquiline Administered as Part of a Treatment Regimen With Clarithromycin and Ethambutol in Adult Patients With Treatment-refractory Myco… | Phase 2/3 | Completed | 129 | Chonnam National University Hospital · The Catholic University of Korea, Incheon St. Mary's Hospital · Asan Medical Center 외 1곳 | 2021-01-08 – 2025-11-14 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-bedaquiline-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201401310 | 서튜러정100밀리그램(베다퀼린푸마르산염) | 흰색 내지 거의 흰색의 양면이 볼록한 원형 정제 | (주)한국얀센 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201401310/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-bedaquiline-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Bedaquiline의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M259110]베다퀼린푸마르산염 | 1 |
| 업체 | (주)한국얀센 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-bedaquiline-1 -->

## 안전성 고려사항

- **약물 상호작용**: 이번 보고서용으로 수집된 데이터에서 총 100건의 상호작용이 확인되었습니다. 주요(Major) 등급으로 표시된 약물은 다음과 같습니다.
  - Dexamethasone
  - Clarithromycin
  - Picosulfuric acid
  - Polyethylene glycol (3350 with electrolytes)
  - Dolasetron
  - Palonosetron
  - Sodium sulfate
- 중등도(Moderate) 상호작용으로는 Acarbose, Famotidine, Doxycycline, Pioglitazone, Loperamide, Bupropion, Minocycline, Tetracycline, Naltrexone 등이 있습니다.

경고·금기 등 그 외 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
외음질 칸디다증에 대한 임상시험과 문헌이 전혀 없고, 기전상 근거도 확립되어 있지 않습니다. 모델 점수만으로는 진행을 정당화하기 어렵습니다.

**진행하려면 필요한 것:**
- 항진균 활성에 대한 전임상(in vitro·in vivo) 근거
- 상세한 약물 작용 기전 데이터 (MOA)
- 허가사항의 경고·금기 정보 확보
- 주요 상호작용 약물에 대한 안전성 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Sirturo (bedaquiline fumarate) prescribing information, Janssen Products, LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1534c9ae-4948-4cf4-9f66-222a99db6d0e) |
| 2026-12-01 | „허가된 약물“ → 허가 자료상 제품 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

