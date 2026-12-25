---
layout: default
title: L-Glutamine
parent: 모델 예측만 (L5)
nav_order: 451
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-25
description: "L-Glutamine: 예측 신규 적응증 약물유발 골다공증 (drug-induced osteoporosis) — 1위… (근거 수준 L5). 기존 적응증: 소화불량, 식욕감퇴, 과식, 체함, 소화촉진, 소화불량으로 인한 위부팽만감"
monitor_inn: "L-Glutamine"
predicted_indications: ["drug-induced osteoporosis", "hemorrhagic disease of newborn", "dermatitis", "acrodermatitis chronica atrophicans", "neonatal dermatomyositis", "acne keloid", "severe nonproliferative diabetic retinopathy", "hydroa vacciniforme, familial", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease", "amyopathic dermatomyositis"]
---

# L-Glutamine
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

## L-Glutamine: 소화불량·식욕감퇴에서 약인성 골다공증으로
{: .text-alpha }

## 한 문장 요약

L-Glutamine은 한국에서 소화불량, 식욕감퇴, 과식, 체함, 소화불량으로 인한 위부팽만감 등에 사용되는 아미노산 성분으로, 국내 허가 품목은 다른 성분과의 복합제입니다.
TxGNN 모델은 **약물유발 골다공증(drug-induced osteoporosis)**을 최상위로 예측했지만 이를 뒷받침하는 임상시험이나 문헌은 없습니다. 반면 근거가 확인되는 후보는 3위 **피부염(dermatitis)**으로, **1건의 임상시험**(취소됨, 참여자 0명)과 **11편의 문헌**(대부분 전임상 또는 간접 근거)이 있습니다.

<!-- review:begin kr-lic-20261125-l-glutamine-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “L-Glutamine은 한국에서 소화불량, 식욕감퇴, 과식, 체함, 소화불량으로 인한 위부팽만감 등에 사용되는 아미노산 성분의 단일제입니다.” 식품의약품안전처 MFDS 품목허가 상세정보(ItemPermitDetail.xlsx, 2026-03)의 주성분명으로 허가 품목별 단일·복합 여부를 확인했습니다: 이 성분이 들어 있는 국내 허가 품목은 모두 다른 성분과의 복합제여서 「단일 성분 제제」라는 표기를 고쳤습니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125-l-glutamine-1 -->

> 이 보고서는 예측 순위 1위 질환에 대한 근거가 전혀 없으므로, 실제 근거가 있는 피부염을 중심으로 평가하되 상위 후보 현황도 함께 설명합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 소화불량, 식욕감퇴, 과식, 체함, 소화촉진, 소화불량으로 인한 위부팽만감 |
| 예측 신규 적응증 | 약물유발 골다공증 (drug-induced osteoporosis) — 1위, 근거 없음 / 피부염 (dermatitis) — 3위, 근거 있음 |
| TxGNN 예측 점수 | 약물유발 골다공증 0.9998 / 피부염 0.9985 |
| 근거 수준 | 약물유발 골다공증 L5 / 피부염 L3 (간접·전임상 위주) |
| 한국 시판 현황 | 시판 중 (유효 허가 7건 / 전체 7건) |
| 허가증 수 | 7건 (유효 7건) |
| 권장 결정 | 약물유발 골다공증: Hold / 피부염: 추가 연구 필요 (Research Question) |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 L-Glutamine 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “아미노산인 L-글루타민이 겸상적혈구병(SCD)을 치료하는 작용기전은 완전히 밝혀지지 않았다. 산화 스트레스 현상은 SCD의 병태생리에 관여한다. 겸상 적혈구(RBC)는 정상 RBC보다 산화 손상에 더 취약하며, 이는 SCD와 관련된 만성 용혈 및 혈관폐색 사건에 기여할 수 있다.” 영어 원문: "The mechanism of action of the amino acid L-glutamine in treating sickle cell disease (SCD) is not fully understood. Oxidative stress phenomena are involved in the pathophysiology of SCD. Sickle red blood cells (RBCs) are more susceptible to oxidative damage than normal RBCs, which may contribute to the chronic hemolysis and vaso-occlusive events associated with SCD." ([DailyMed: l-glutamine prescribing information, Camber Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4d99b233-992f-4adb-aaab-ef0021a3807f), 버전 2026-06-10; 확인일 2026-11-19). 알려진 정보에 따르면 L-Glutamine은 소화기 증상과 식욕감퇴 관련 적응증으로 허가된 아미노산 성분입니다(국내 허가 품목은 다른 성분과의 복합제).

<!-- review:begin kr-lic-20261125-l-glutamine-2 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “알려진 정보에 따르면 L-Glutamine은 소화기 증상과 식욕감퇴 관련 적응증으로 허가된 아미노산 단일제입니다.” 식품의약품안전처 MFDS 품목허가 상세정보(ItemPermitDetail.xlsx, 2026-03)의 주성분명으로 허가 품목별 단일·복합 여부를 확인했습니다: 이 성분이 들어 있는 국내 허가 품목은 모두 다른 성분과의 복합제여서 「단일 성분 제제」라는 표기를 고쳤습니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125-l-glutamine-2 -->

**1위 약물유발 골다공증**의 경우, 이 약과 뼈 대사를 연결할 기전이 확인되지 않았습니다. 0.9998이라는 높은 점수는 계산상의 예측일 뿐입니다.

**3위 피부염**의 경우 전임상 연구에서 기전 단서가 있습니다. 글루타민이 MAPK phosphatase-1(MKP-1)을 유도하여 p38 MAPK와 cPLA2를 비활성화함으로써 항염증 작용을 나타내고, 접촉피부염 동물 모델에서 염증과 가려움을 억제했습니다. 또한 GRK2 유도를 통해 가려움을 줄이는 기전이 보고되었습니다. 다만 이는 동물 및 세포 수준의 결과이며, 소화기 적응증과의 직접적 연관성은 확인되지 않았습니다.

## 임상시험 근거

(피부염 기준)

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT04019769](https://clinicaltrials.gov/study/NCT04019769) | Early Phase 1 | 취소됨 (Withdrawn) | 0 | 아토피피부염 등 면역 조절 이상 환자에서 글루타민 보충제의 안전성·효과 평가 계획. 참여자가 없어 데이터 없음 |

약물유발 골다공증을 포함한 다른 예측 질환에 대해서는 현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

(피부염 기준, 직접 관련성이 높은 순)

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [28588793](https://pubmed.ncbi.nlm.nih.gov/28588793/) | 2017 | RCT (간접) | Mol Clin Oncol | 두경부암 환자 50명 대상, 경구 글루타민의 방사선/항암화학요법 유발 점막염 및 피부염 관리 평가 |
| [30587616](https://pubmed.ncbi.nlm.nih.gov/30587616/) | 2019 | 임상 (복합 보충제, 간접) | In Vivo | HMB/아르기닌/글루타민 복합 보충제의 소라페닙 관련 수족피부반응 예방 평가 |
| [24394143](https://pubmed.ncbi.nlm.nih.gov/24394143/) | 2013 | 임상 (복합 보충제, 간접) | Gan To Kagaku Ryoho | HMB/글루타민/아르기닌 함유 제품의 카페시타빈 유발 수족증후군 회복 효과 평가 |
| [32699632](https://pubmed.ncbi.nlm.nih.gov/32699632/) | 2020 | 임상 (엘리멘탈 식이, 간접) | Mol Clin Oncol | 글루타민 풍부 엘리멘탈 식이가 항암화학요법 유발 피부염과 상처 부위에 미치는 영향 |
| [22727501](https://pubmed.ncbi.nlm.nih.gov/22727501/) | 2012 | 전임상 (동물) | J Dermatol Sci | 글루타민이 DNFB 유발 알레르기성 접촉피부염과 가려움을 억제 |
| [23076500](https://pubmed.ncbi.nlm.nih.gov/23076500/) | 2013 | 전임상 (동물) | J Invest Dermatol | 글루타민이 MKP-1 유도를 통해 p38 MAPK를 비활성화하여 접촉피부염 억제 |
| [29530536](https://pubmed.ncbi.nlm.nih.gov/29530536/) | 2018 | 전임상 (기전) | J Invest Dermatol | 글루타민이 ERK 의존적으로 GRK2를 빠르게 유도하여 가려움 감소 |
| [28955885](https://pubmed.ncbi.nlm.nih.gov/28955885/) | 2016 | 전임상 (기전) | Biochem Biophys Rep | 글루타민이 Ca2+→ERK 경로를 통해 MKP-1 유도를 상향 조절 |
| [17984413](https://pubmed.ncbi.nlm.nih.gov/17984413/) | 2007 | 임상 (간접) | Arch Pediatr Adolesc Med | 초저체중 출생아의 글루타민 강화 경장영양이 첫 1년 알레르기·감염 질환 발생에 미치는 영향 |

이 외에 육계 사료 연구(PMID 25143595)와 눈물 아미노산 분석(PMID 21310375)은 피부염과 관련성이 없어 제외했습니다.

<!-- review:begin kr-lt-20261225-l-glutamine-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 L-Glutamine을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT03341169](https://clinicaltrials.gov/study/NCT03341169) | Impact of Perioperative Treatment With Intravenous Glutamine on Myocardial Protection in Cardiac Surgery Patients With Aortic Stenosis | N/A | Unknown | 108 | Department of Anesthesiology and Pain Medicine, Yonsei University College of Medicine | 2018-03-20 – 2019-09-28 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-l-glutamine-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202401743 | 글루타에스정 | 연두색의 장방형 필름코팅정제 | (주)대웅제약 | — | 유효 |
| 201605441 | 메모큐액 | 흰색의 액제용 분말이 든 반투명한 상부 플라스틱 용기와 분홍색의 투명한… | 고려제약(주) | — | 유효 |

위 표는 허가 7건 중 2건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-l-glutamine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. L-Glutamine의 자료에는 허가 7건이 있고, 그중 7건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M202240]L-글루타민\|[M095125]수용성아줄렌 | 2 |
| 주성분 (MFDS 원문) | [M261920]디아스타제·프로테아제100\|[M202240]L-글루타민\|[M284755]비스무트차탄산염\|[M270842]시메티콘파우더\|[M040262]산화마그네슘 | 1 |
| 주성분 (MFDS 원문) | [M202240]L-글루타민\|[M096429]시아노코발라민\|[M103034]DL-포스포세린 | 1 |
| 주성분 (MFDS 원문) | [M218567]L-메티오닌\|[M202240]L-글루타민\|[M222998]L-리신염산염\|[M209360]L-발린\|[M222530]L-이소류신\|[M100992]코바마미드\|[M222531]L-류신\|[M103060]L-트레오닌\|[M204442]L-페닐알라닌 | 1 |
| 주성분 (MFDS 원문) | [M202240]L-글루타민\|[M099285]폴리네이트칼슘\|[M213606]L -포스포트레오닌\|[M213600]L-포스포세린\|[M100992]코바마미드\|[M223095]L-아르기닌염산염 | 1 |
| 주성분 (MFDS 원문) | [M040064]니코틴산아미드\|[M202240]L-글루타민\|[M103078]L-아스파라긴산\|[M212208]L-염산오르니친\|[M084469]데속시콜린산\|[M051783]푸마르산철\|[M040046]아미노초산\|[M051344]주석산수소콜린\|[M070019]건조간장가루\|[M212207]L-염산시스테인\|[M240076]판토텐산칼슘\|[M214295]L-메치오닌\|[M096429]시아노코발라민\|[M083062]간장농축엑스\|[M241582]초산토코페롤\|[M088252]아스코르빈산\|[M040488]이노시톨\|[M071150]질산치아민\|[M040133]리보플라빈\|[M086923]치옥트산\|[M103077]L-아르기닌\|[M089480]레시친\|[M240075]염산피리독신\|[M082926]글루타치온(환원형) | 1 |
| 업체 | 고려제약(주) | 3 |
| 업체 | (주)동구바이오제약 | 3 |
| 업체 | (주)대웅제약 | 1 |
| 제형 구성 | 복합제 | 7 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 7건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-l-glutamine-1 -->

## 안전성 고려사항

- **약물 상호작용**: 조회된 상호작용 기록이 없습니다.
- 경구 글루타민의 안전성은 일반적으로 잘 확립되어 있는 것으로 평가됩니다.

그 외 경고 및 금기 사항은 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold (약물유발 골다공증 및 대부분의 예측 질환) / Research Question (피부염)**

**사유:**
- 상위 10개 예측 중 9개는 임상시험과 문헌이 전혀 없는 모델 예측(L5)이며, 특히 1위 약물유발 골다공증은 뒷받침하는 기전이 확인되지 않았습니다.
- 피부염은 전임상 기전 근거와 간접적인 임상 근거가 있으나(L3), 피부염을 직접 대상으로 완료된 시험이 없습니다. 유일한 관련 시험(NCT04019769)도 취소되었습니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기) 확보 및 분석
- 상세한 작용 기전(MOA) 데이터 확보
- 피부염에 대한 소규모 탐색적 임상시험 설계 (접촉피부염 또는 항암치료 관련 피부 반응 등)
- 경구 투여 시 피부 조직 도달 및 투여 경로 적합성 검토
- 기전 연구와 별도로, 간접 임상 근거(복합 보충제 연구)에서 글루타민 단독 효과를 분리해 검증

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: l-glutamine prescribing information, Camber Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4d99b233-992f-4adb-aaab-ef0021a3807f) |
| 2026-11-25 | 단일·복합 표기: “L-Glutamine은 한국에서 소화불량, 식욕감퇴, 과식, 체함, 소화…” → 허가 품목의 주성분명 기준으로 복합제임을 명시 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-25 | 단일·복합 표기: “알려진 정보에 따르면 L-Glutamine은 소화기 증상과 식욕감퇴 관련…” → 허가 품목의 주성분명 기준으로 복합제임을 명시 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 7건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

