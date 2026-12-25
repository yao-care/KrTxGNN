---
layout: default
title: Finasteride
parent: 모델 예측만 (L5)
nav_order: 349
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Finasteride: 예측 신규 적응증 Ambras형 전신 선천성 다모증 (Ambras type hypertrichosis universalis congenita) (근거 수준 L5). 기존 적응증: 성인남성(만 18 ∼ 41세)의 남성형 탈모증(안드로겐 탈모증)의 치료"
monitor_inn: "FINASTERIDE"
predicted_indications: ["Ambras type hypertrichosis universalis congenita", "hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "familial isolated trichomegaly"]
---

# Finasteride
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

## Finasteride: 안드로겐성 탈모에서 Ambras형 선천성 전신 다모증으로
{: .text-alpha }

## 한 문장 요약

Finasteride는 제2형 5-알파 환원효소를 억제하여 DHT(디하이드로테스토스테론)를 낮추는 약물로, 한국에서 허가를 받아 시판 중입니다(허가 건수와 상태는 빠른 개요 참조).
TxGNN 모델은 **Ambras형 전신 선천성 다모증(Ambras type hypertrichosis universalis congenita)**을 1순위로 예측했지만, 이를 뒷받침하는 임상시험과 문헌은 없습니다.
2순위인 **다모증(hypertrichosis)**에 대해서는 **간접적인 종설 문헌 4편**만 확인되었고, 직접적인 임상시험 근거는 **없습니다**.

<!-- review:begin kr-lic-20261124c-finasteride-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “Finasteride는 제2형 5-알파 환원효소를 억제하여 DHT(디하이드로테스토스테론)를 낮추는 약물로, 한국에서 20건의 단일제 허가를 받아 시판 중입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 이 자료에는 허가의 일부만 수록되어 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-finasteride-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 성인남성(만 18 ∼ 41세)의 남성형 탈모증(안드로겐 탈모증)의 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202001530/EE)) |
| 예측 신규 적응증 | Ambras형 전신 선천성 다모증 (Ambras type hypertrichosis universalis congenita) |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L5 (1순위 기준) / L4 (2순위 다모증 기준) |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Finasteride 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “전립선의 발달과 비대는 강력한 안드로겐인 5α-디히드로테스토스테론(DHT)에 의존한다. 제2형 5α-환원효소는 전립선, 간 및 피부에서 테스토스테론을 DHT로 대사한다. […] 피나스테리드는 제2형 5α-환원효소의 경쟁적이고 특이적인 억제제로서, 이 효소와 서서히 안정한 효소 복합체를 형성한다.” 영어 원문: "The development and enlargement of the prostate gland is dependent on the potent androgen, 5α-dihydrotestosterone (DHT). Type II 5α-reductase metabolizes testosterone to DHT in the prostate gland, liver and skin. […] Finasteride is a competitive and specific inhibitor of Type II 5α-reductase with which it slowly forms a stable enzyme complex." ([DailyMed: Proscar (finasteride) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6f988153-fc74-4ca4-b29a-111f750c4a4b), 버전 2026-03-18; 확인일 2026-11-19). 알려진 정보에 따르면 Finasteride는 제2형 5-알파 환원효소를 억제해 DHT를 낮추며, 안드로겐성 탈모 치료에 확립되어 있고 다모증(hirsutism)에는 오프라벨로 사용됩니다. 이 기전은 모낭에 작용하는 약물이라는 점에서 모발 관련 질환과 느슨하게 연결됩니다.

그러나 1순위인 Ambras 증후군은 TRPS1 조절에 영향을 주는 유전체 재배열과 관련된 선천성 질환으로, 안드로겐에 의해 유발되는 질환이 아닙니다. 따라서 기전상 근거가 약하며, 매우 높은 예측 점수는 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성을 반영했을 가능성이 있을 뿐, 생물학적 근거는 아닙니다.

2순위인 다모증(hypertrichosis)은 일반적으로 안드로겐 비의존적이어서 기전이 부분적으로만 들어맞습니다. 안드로겐 의존성인 hirsutism과 구분해서 해석해야 합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

다음 문헌은 2순위 예측인 다모증(hypertrichosis) 기준입니다. 1순위 질환에 대한 문헌은 없습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [12223963](https://pubmed.ncbi.nlm.nih.gov/12223963/) | 2002 | Review | Ann Dermatol Venereol | 성인의 다모증은 의인성, 대사성, 영양성, 종양随伴성 원인이 있으며, 안드로겐 비의존 부위에서 나타나 호르몬 검사가 불필요함 |
| [10330884](https://pubmed.ncbi.nlm.nih.gov/10330884/) | 1999 | Review | Ther Umsch | 안드로겐성 탈모, 다모증(hirsutism), 다모증(hypertrichosis)의 새로운 치료 옵션 개관 |
| [12942187](https://pubmed.ncbi.nlm.nih.gov/12942187/) | 2003 | Review | Hautarzt | 남성형 탈모에 finasteride, 다모증에 레이저 제모 등 모발 질환 치료법 정리 |
| [12444520](https://pubmed.ncbi.nlm.nih.gov/12444520/) | 2002 | 방법론/진단 도구 | Hautarzt | 모발 밀도, 굵기, 성장 속도를 분석하는 TrichoScan 소개 |

이 문헌들은 모두 독일어 서술형 종설 또는 기법 논문으로, finasteride가 다모증(hypertrichosis)을 치료한다는 직접적 근거는 제공하지 않습니다.

<!-- review:begin kr-lt-20261225-finasteride-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Finasteride을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01736033](https://clinicaltrials.gov/study/NCT01736033) | Advanced Benefits of Alpha-blocker Monotherapy on Lower Urinary Tracts Symptoms(LUTS) Patients | Phase 4 | Unknown | 545 | Soon Chun Hyang University Hospital Cheonan · Hallym University Sacred Heart Hospital · Bucheon St. Mary's Hospital 외 8곳 | 2012-02 – 2017-06 |
| [NCT04032067](https://clinicaltrials.gov/study/NCT04032067) | Evaluate the Efficacy and Safety of GV1001 in Patients With Benign Prostatic Hyperplasia (BPH) | Phase 3 | Completed | 423 | Hanyang University Guri Hospital · Seoul National University Bundang Hospital · Dongguk University Gyeongju Hospital 외 20곳 | 2019-10-30 – 2022-03-17 |
| [NCT07322991](https://clinicaltrials.gov/study/NCT07322991) | Study to Evaluate the Drug-drug Interaction Between IY001 and IY002 in Healthy Adult Male Subjects. | Phase 1 | Completed | 43 | H plus Yangji Hospital | 2025-10-14 – 2025-12-01 |
| [NCT01829893](https://clinicaltrials.gov/study/NCT01829893) | PK Comparison of GL2701 With Finasteride and Tamsulosin in Combination | Phase 1 | Completed | 26 | Clinical trial center of Anam Hospital | 2012-01 – 2012-02 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 4건이 확인되었고 그중 4건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-finasteride-1 -->

## 한국 시판 정보

허가증 건수와 상태는 빠른 개요와 아래 표에 있습니다. 이 중 주요 5건은 다음과 같습니다. 허가 적응증은 허가증에 원문 대신 링크만 수록되어 있어 요약할 수 없으므로 허가사항을 참조하세요.

<!-- review:begin kr-lic-20261124c-finasteride-2 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “허가증 20건 모두 유효하며 모두 단일제입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 이 자료에는 허가의 일부만 수록되어 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-finasteride-2 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202001530 | 피나스텐정1밀리그램(피나스테리드) | 황갈색의 양면이 볼록한 팔각형 모양의 필름코팅정 | 엔비케이제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202001530/EE) | 유효 |
| 200803186 | 유나시아정(피나스테리드) | 양면이 볼록한 팔각형 모양의 황갈색 필름코팅정제 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200803186/EE) | 유효 |
| 201603906 | 비보존피나스테리드정5밀리그램 | 청색의 원형 필름코팅정 | (주)비보존제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201603906/EE) | 유효 |
| 201402875 | 메리나정(피나스테리드) | 양면이 볼록한 팔각형 모양의 황갈색 필름코팅정제 | (주)휴온스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201402875/EE) | 유효 |
| 201907898 | 텔콘알에프피나스테리드정5밀리그램 | 청색의 사과모양 필름코팅정 | (주)텔콘알에프제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201907898/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-finasteride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Finasteride의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M089174]피나스테리드 | 20 |
| 업체 | 영일제약(주) | 2 |
| 업체 | 엔비케이제약(주) | 1 |
| 업체 | 한국유나이티드제약(주) | 1 |
| 업체 | (주)비보존제약 | 1 |
| 업체 | (주)휴온스 | 1 |
| 업체 | 그 밖에 14종 | 14 |
| 제형 구성 | 단일제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-finasteride-1 -->

## 안전성 고려사항

- **지식 그래프상 금기 질환**: 간 질환(liver disease), 담낭 질환(gallbladder disease). 허가 문서가 아닌 지식 그래프 정보이므로 허가사항과 대조가 필요합니다.
- **약물 상호작용**: 총 100건이 조회되었으며, 일부로 Calcitriol, Doxycycline, Clotrimazole, Dolasetron, Dicyclomine, Chlorhexidine, Famotidine, Acetylsalicylic acid, Amoxicillin, Bupropion 등이 있습니다. 위험 등급은 모두 "알 수 없음"으로 표기되어 임상적 중요도를 판단할 수 없습니다.

그 밖의 경고 및 금기는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 매우 높지만 1순위 Ambras형 다모증은 임상시험과 문헌이 없고 기전상 근거도 약합니다. 2순위 다모증(hypertrichosis)도 간접적인 종설 4편뿐이며 안드로겐 비의존성 질환이라 기전 적합성이 제한적입니다. 3~6순위 예측 역시 근거가 없어 현 단계에서 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- 허가 적응증과 경고·금기를 확인하기 위한 허가사항(첨부문서) 확보
- 상세 작용 기전(MOA) 데이터 보완
- 다모증(hypertrichosis)에서 finasteride의 효과를 직접 평가한 임상 또는 전임상 연구 탐색
- 안드로겐 의존성 다모증(hirsutism)과 안드로겐 비의존성 다모증(hypertrichosis)을 구분한 재평가
- 간 질환·담낭 질환 금기 및 상호작용 위험 등급에 대한 검증

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Proscar (finasteride) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6f988153-fc74-4ca4-b29a-111f750c4a4b) |
| 2026-11-24 | 단일·복합 표기: “Finasteride는 제2형 5-알파 환원효소를 억제하여 DHT(디하이…” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-24 | 단일·복합 표기: “허가증 20건 모두 유효하며 모두 단일제입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 4건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

