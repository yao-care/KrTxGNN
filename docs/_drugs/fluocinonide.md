---
layout: default
title: Fluocinonide
parent: 모델 예측만 (L5)
nav_order: 356
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Fluocinonide: 예측 신규 적응증 알로페시아 뮤시노사 (Alopecia Mucinosa) (근거 수준 L5). 기존 적응증: 1. 알레르기피부염, 접촉피부염, 만성단순태선(신경피부염), 아토피피부염, 원판상홍반성루푸스…"
monitor_inn: "FLUOCINONIDE"
predicted_indications: ["alopecia mucinosa", "telogen effluvium", "alopecia areata", "Quinquaud's folliculitis decalvans", "hereditary hypotrichosis with recurrent skin vesicles", "alopecia antibody deficiency", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome"]
---

# Fluocinonide
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **7** 건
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

## Fluocinonide: 국소 코르티코스테로이드 피부 질환에서 알로페시아 뮤시노사로
{: .text-alpha }

## 한 문장 요약

Fluocinonide는 고효능 국소 코르티코스테로이드로, 한국에서 피부 질환 치료에 사용되는 약물입니다.
TxGNN 모델은 **알로페시아 뮤시노사(Alopecia Mucinosa)**에 효과가 있을 수 있다고 예측하지만, 현재 이 예측을 직접 지지하는 **임상시험과 문헌은 없습니다**(근거 수준 L5, 모델 예측만 존재).
참고로 3순위 예측인 원형탈모증(Alopecia Areata)은 관련 임상시험 1건과 문헌 1건이 확인되었으나, 모두 간접 근거에 그칩니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 알레르기피부염, 접촉피부염, 만성단순태선(신경피부염), 아토피피부염, 원판상홍반성루푸스, 지루피부염,건선, 벌레물린데, 방사선피부염, 양진 2. 원형탈모증의 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199800865/EE)) |
| 예측 신규 적응증 | 알로페시아 뮤시노사 (Alopecia Mucinosa) |
| TxGNN 예측 점수 | 0.9961 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 3건 / 전체 5건) |
| 허가증 수 | 5건 (유효 3건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Fluocinonide 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “코르티코스테로이드는 세포 신호전달, 면역 기능, 염증 및 단백질 조절에 관여하나, 코르티코스테로이드 반응성 피부질환에서 Fluocinonide Cream USP, 0.1%의 정확한 작용기전은 알려져 있지 않다.” 영어 원문: "Corticosteroids play a role in cellular signaling, immune function, inflammation, and protein regulation; however, the precise mechanism of action of Fluocinonide Cream USP, 0.1% in corticosteroid responsive dermatoses is unknown." ([DailyMed: Fluocinol Pak (fluocinonide) prescribing information, PureTek Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a9c88a41-3ff8-78f7-e053-2995a90adb8f), 버전 2023-01-11; 확인일 2026-11-19). 알려진 정보에 따르면, Fluocinonide는 고효능 국소 코르티코스테로이드로 항염증 및 면역억제 효과를 가집니다. 이 효과가 알로페시아 뮤시노사의 모낭 주위 염증성 침윤을 줄일 가능성은 있으나, TxGNN 점수에만 근거한 추정입니다.

참고로 같은 모델이 예측한 다른 탈모 질환 중 원형탈모증은 모낭에 대한 자가면역 공격이 특징이며, 국소 코르티코스테로이드는 이 질환에서 확립된 치료 계열이므로 기전상 타당성이 상대적으로 높습니다. 다만 이는 약물 계열 수준의 간접 근거이며, Fluocinonide 자체를 검증한 자료는 아닙니다.

반면 휴지기 탈모(telogen effluvium)는 대개 비염증성이어서 기전적 근거가 약하고, 유전성 희귀 질환이나 면역결핍 연관 질환은 코르티코스테로이드가 근본 원인을 다루지 못합니다. 이들 예측의 높은 점수는 TxGNN 모델(딥러닝)에서 나온 것으로, 모델이 관련 질환 사이에서 학습한 유사성을 반영했을 수 있으며 생물학적 근거는 아닙니다.

## 임상시험 근거

1순위 예측(알로페시아 뮤시노사)에 대해서는 현재 관련 임상시험 등록이 없습니다.

참고로 3순위 예측인 원형탈모증 항목에서 확인된 시험은 다음과 같습니다.

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT04207931](https://clinicaltrials.gov/study/NCT04207931) | Phase 4 | 모집 중 | 250 | 중심원심성 흉터성 탈모(CCCA) 환자의 치료 전후 사진을 비교해 치료군 간 결과를 평가. 원형탈모증과는 다른 질환이며 Fluocinonide 투여군 여부는 확인이 필요함 |

## 문헌 근거

1순위 예측에 대해서는 현재 관련 문헌이 없습니다.

참고로 3순위 예측인 원형탈모증 항목의 문헌은 다음과 같습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [15692503](https://pubmed.ncbi.nlm.nih.gov/15692503/) | 2005 | Case report | J Am Acad Dermatol | 선천성 원형탈모증 4례의 3~5년 추적 보고. 치료 효과를 평가한 연구가 아님 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199800865 | 스테파론액(플루오시노니드) | 약간의 점성이 있는 무색 투명한 액제 | 동화약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199800865/EE) | 유효 |
| 197800542 | 엑스엘-완겔(플루오시노니드) | 무색 투명한 겔제이다. | 현대약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197800542/EE) | 유효기간만료 |
| 197400031 | 라이덱스크림(플루오시노니드) | 백색크림제 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197400031/EE) | 유효 |
| 200300810 | 태극야디타스크림(수출용) | 특이한 냄새를 가진 백색 크림제 | 태극제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200300810/EE) | 유효 |

위 표는 허가 5건 중 4건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-fluocinonide-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Fluocinonide의 자료에는 허가 5건이 있고, 그중 3건이 유효하며 2건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M071592]플루오시노니드 | 2 |
| 주성분 (MFDS 원문) | [M020001]황산겐타마이신\|[M071592]플루오시노니드 | 1 |
| 업체 | 동화약품(주) | 1 |
| 업체 | (주)종근당 | 1 |
| 업체 | 태극제약(주) | 1 |
| 제형 구성 | 단일제 | 2 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 3건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-fluocinonide-1 -->

## 안전성 고려사항

- **금기(지식 그래프 기반, 허가사항 문구 아님)**: 고혈당, 당뇨병, 당뇨병성 케톤산증, 쿠싱 증후군, 부신 기능 항진, 뇌하수체 기능저하증 및 관련 성장호르몬 결핍·성선기능저하증 질환군, 흉선 질환 등이 연결되어 있습니다. 전신 흡수 시 코르티코스테로이드 효과와 관련될 수 있으므로 해석에 주의가 필요합니다.
- **약물 상호작용**: 총 64건이 조회되었으며, 주요 항목은 Clotrimazole, Famotidine, Acetylsalicylic acid, Omeprazole, Lansoprazole, Triamcinolone, Prednisone, Budesonide, Dexamethasone, Fluticasone, Cyclosporine 등입니다. 위험 등급은 모두 미분류(Unknown)이며, 다른 코르티코스테로이드와의 병용 시 누적 효과에 유의해야 합니다.

허가사항의 경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
1순위 예측인 알로페시아 뮤시노사는 모델 점수만 있을 뿐 임상시험과 문헌이 전혀 없는 L5 단계입니다. 또한 한국 허가 적응증과 작용 기전 데이터가 확보되지 않아 안전성 검토 단계로 진행할 수 없습니다.

**진행하려면 필요한 것:**
- MFDS 허가사항(적응증, 경고, 금기)의 확보 및 분석
- 작용 기전(MOA) 데이터 보완
- 알로페시아 뮤시노사에서 Fluocinonide를 직접 평가한 임상·문헌 근거 탐색
- 별도의 연구 과제로 검토할 수 있는 원형탈모증(3순위, L4)에 대해 Fluocinonide 직접 투여 근거 확인
- 국소 제형의 모발 부위 적용 가능성(투여 경로 적합성) 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Fluocinol Pak (fluocinonide) prescribing information, PureTek Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a9c88a41-3ff8-78f7-e053-2995a90adb8f) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 3건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

