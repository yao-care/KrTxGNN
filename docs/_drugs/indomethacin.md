---
layout: default
title: Indomethacin
parent: 모델 예측만 (L5)
nav_order: 421
evidence_level: L5
indication_count: 10
monitor_inn: "indomethacin"
predicted_indications: ["brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "acromesomelic dysplasia, Hunter-Thompson type", "WHIM syndrome", "brachyolmia-amelogenesis imperfecta syndrome", "brachyolmia", "myosclerosis", "juvenile idiopathic arthritis", "rheumatoid factor-positive polyarticular juvenile idiopathic arthritis", "rheumatoid nodulosis"]
last_modified_at: 2026-11-24
description: "Indomethacin: 예측 신규 적응증 브라키닥틸리-합지증 증후군 (brachydactyly-syndactyly syndrome) (근거 수준 L5). 기존 적응증: 이 약은 퇴행성 관절염(골관절염), 어깨관절주위염, 건(힘줄)•건초염(힘줄윤활막염), 건주위염…"
---

# Indomethacin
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

## Indomethacin: 비선택적 COX 억제 소염진통제 → 브라키닥틸리-합지증 증후군 (brachydactyly-syndactyly syndrome)
{: .text-alpha }

## 한 문장 요약

Indomethacin은 비선택적 COX 억제 기전의 소염진통제로, 한국에서 외용제와 캡슐 등으로 허가되어 사용되고 있습니다.
TxGNN 모델은 **브라키닥틸리-합지증 증후군(brachydactyly-syndactyly syndrome)**에 효과가 있을 수 있다고 예측하지만, 이 질환에 대한 **임상시험은 0건**, **문헌도 0편**입니다. 따라서 근거는 모델 예측뿐입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 이 약은 퇴행성 관절염(골관절염), 어깨관절주위염, 건(힘줄)•건초염(힘줄윤활막염), 건주위염, 상완골(위팔뼈)상과염 (테니스엘보우 등), 근육통, 외상(상처)후의 종창(부기)•동통(통증)의 진통•소염(항염)에 사용합니다.; [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201104878/EE); 이 약은 퇴행성관절염(골관절염), 어깨관절주위염, 건ㆍ건초염, 건주위염, 상완골상과염(테니스 엘보우 등), 근육통, 외상후의 종창ㆍ동통의 진통ㆍ소염에 사용합니다.; 이 약은 퇴행성관절염(골관절염), 어깨관 |
| 예측 신규 적응증 | 브라키닥틸리-합지증 증후군 (brachydactyly-syndactyly syndrome) |
| TxGNN 예측 점수 | 0.9997 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 9건 / 전체 10건) |
| 허가증 수 | 10건 (유효 9건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Indomethacin 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “인도메타신은 진통, 항염 및 해열 작용을 갖는다. INDOCIN의 작용기전은 다른 NSAID와 마찬가지로 완전히 밝혀지지 않았으나, 사이클로옥시게나제(COX-1 및 COX-2) 억제가 관여한다.” 영어 원문: "Indomethacin has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of INDOCIN, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)." ([DailyMed: Indocin (indomethacin) prescribing information, Zyla Life Sciences US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=73878376-1d24-423b-9f37-3666e83c95da), 버전 2024-12-16; 확인일 2026-11-19). 알려진 정보에 따르면 indomethacin은 COX를 억제해 프로스타글란딘 매개 염증과 통증을 줄이는 NSAID 계열 약물입니다.

반면 브라키닥틸리-합지증 증후군은 손가락·발가락의 구조적 기형을 보이는 희귀 발달성 골격 질환으로, 유전적·구조적 병리가 원인입니다. COX 억제에 의한 소염 작용이 이 병리와 관련된다는 근거는 제공된 데이터에 없습니다.

0.9997이라는 높은 예측 점수는 계산 모델의 결과일 뿐이며, 기전상의 타당성이나 임상적 효과를 보증하지 않습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-indomethacin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Indomethacin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00549549](https://clinicaltrials.gov/study/NCT00549549) | Celebrex In Acute Gouty Arthritis Study | Phase 3 | Completed | 402 | Pfizer Investigational Site | 2008-02 – 2009-12 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-indomethacin-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200401424 | 인타신첩부제(인도메타신) | 이 약은 미황색(연노랑)의 점착성 물질을 살색 린트포에 도포하고(바르고)… | 신신제약(주) | — | 유효 |
| 198601419 | 바이겔크림(인도메타신) | 백색 ~ 연한 황색의 크림제 | 초당약품공업(주) | — | 유효 |
| 200511327 | 단아팬에프카타플라스마(인도메타신) | 흰색의 부직포에 연한 노란색의 연고체를 도포하고 박리지를 부착한 카타플라… | (주)오현파마코푸레이션 | — | 유효 |
| 200905610 | 캐네펜카타플라스마 | 이 약은 미황색(연노랑) 내지 연한황갈색의 점착성 고체를 부직포상에 도포… | 신신제약(주) | — | 유효 |
| 200404238 | 메타플러스첩부제(인도메타신) | 담황색의 점착성 물질을 린트포에 도포하고 박리지를 덮은 첩부제 | 대화제약(주) | — | 유효 |

위 표는 허가 10건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-indomethacin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Indomethacin의 자료에는 허가 10건이 있고, 그중 9건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040508]인도메타신 | 7 |
| 주성분 (MFDS 원문) | [M230875]l-멘톨\|[M223240]토코페롤아세테이트\|[M040508]인도메타신 | 1 |
| 주성분 (MFDS 원문) | [M223240]토코페롤아세테이트\|[M256450]고추 80 % 에탄올 연조엑스\|[M040508]인도메타신 | 1 |
| 업체 | 신신제약(주) | 2 |
| 업체 | (주)한국피엠지제약 | 1 |
| 업체 | 초당약품공업(주) | 1 |
| 업체 | (주)오현파마코푸레이션 | 1 |
| 업체 | 한국코와(주) | 1 |
| 업체 | 그 밖에 3종 | 3 |
| 제형 구성 | 단일제 | 7 |
| 제형 구성 | 복합제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 9건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-indomethacin-1 -->

## 안전성 고려사항

- **약물 상호작용**: 조회된 상호작용은 총 252건입니다. 주요 항목은 다음과 같습니다.
  - 중등도: 아세틸살리실산(aspirin), 메트포르민, 글리메피리드, 클로르프로파미드, 메살라진, 발살라지드, 아프레피탄트, 구연산칼륨, 중탄산칼륨, 피코설페이트, 폴리에틸렌글리콜(전해질 포함) 및 코르티코스테로이드(하이드로코르티손, 덱사메타손, 베타메타손, 트리암시놀론, 부데소나이드)
  - 경미: 파모티딘, 라니티딘, 시메티딘, 리나클로타이드

그 밖의 경고 및 금기는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 이 예측 질환에 대한 임상시험과 문헌이 없고 근거 수준이 L5이며, 기전상의 연결 고리도 확인되지 않습니다.
- 높은 점수는 모델 예측일 뿐이므로 현 단계에서 개발을 진행할 근거가 부족합니다.

**진행하려면 필요한 것:**
- 질환의 병태생리와 COX 억제의 연관성을 설명하는 기전 연구 또는 전임상 데이터
- 상세한 약물 작용 기전(MOA) 데이터 보완
- 허가사항의 경고 및 금기 정보 확보와 안전성 검토
- 이 질환을 직접 다룬 임상 또는 문헌 근거

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Indocin (indomethacin) prescribing information, Zyla Life Sciences US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=73878376-1d24-423b-9f37-3666e83c95da) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 9건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

