---
layout: default
title: Desogestrel
parent: 모델 예측만 (L5)
nav_order: 263
evidence_level: L5
indication_count: 10
monitor_inn: "Desogestrel"
predicted_indications: ["amenorrhea (disease)", "apocrine adenosis of breast", "blunt duct adenosis of breast", "acne (disease)", "breast abscess", "fat necrosis of breast", "lactation disease", "breast adenosis", "primary ovarian failure", "symptomatic form of fragile X syndrome in female carrier"]
last_modified_at: 2026-12-08
description: "Desogestrel: 예측 신규 적응증 무월경 (Amenorrhea) (근거 수준 L5). 기존 적응증: 피임"
---

# Desogestrel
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

## Desogestrel: 피임에서 무월경 (Amenorrhea)으로
{: .text-alpha }

## 한 문장 요약

Desogestrel은 프로제스틴 계열 호르몬제로, 한국에서 피임 목적으로 허가되어 사용되고 있습니다.
TxGNN 모델은 **무월경(amenorrhea)**에 효과가 있을 수 있다고 예측하지만, 현재 확인된 근거는 **1건의 임상시험**(desogestrel 직접 검증 아님)과 **간접 문헌**에 그치며, 이 질환을 직접 다룬 연구는 확인되지 않았습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 피임 |
| 예측 신규 적응증 | 무월경 |
| TxGNN 예측 점수 | 0.9996 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 7건 / 전체 12건) |
| 허가증 수 | 12건 (유효 7건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Desogestrel의 작용 기전(비공식 번역): “프로게스테론 수용체 작용제”. 영어 원문: "Progesterone receptor agonist" ([ChEMBL CHEMBL1533 (desogestrel): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1533), CC BY-SA 3.0; 확인일 2026-11-19). 알려진 정보에 따르면 desogestrel은 성선자극호르몬 분비를 억제하고 주기 조절 작용을 하는 프로제스틴입니다. 시상하부성 소발현·무월경에서는 외인성 성호르몬을 보충하고 골밀도를 보호하는 목적으로 에티닐에스트라디올과의 복합제가 사용되므로, 생물학적으로는 그럴듯한 연결이 있습니다.

다만 이 연결은 desogestrel 단독이 아니라 복합 경구피임제에 대한 근거에 기반합니다. 피임과 무월경 치료는 모두 호르몬 주기 조절이라는 공통 축이 있으나, desogestrel 단독 요법이 무월경에 효과적이라는 직접적 증거는 이번 자료에 없습니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT00946192](https://clinicaltrials.gov/study/NCT00946192) | Phase 3 | 완료 | 121 | 젊은 운동선수의 생식·내분비 기능 연구. 경피/경구 에스트로겐의 골밀도 개선 효과를 평가하며, desogestrel이 연구 약물인지는 확인되지 않음 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [11725730](https://pubmed.ncbi.nlm.nih.gov/11725730/) | 2001 | 코호트/임상연구 | J Reprod Med | 시상하부성 희발월경 젊은 여성에서 경구피임제 투여 시 골밀도 평가 |
| [35261299](https://pubmed.ncbi.nlm.nih.gov/35261299/) | 2022 | 코호트 | Gynecol Endocrinol | 드로스피레논 단독제와 desogestrel 0.075 mg의 출혈 양상 비교 (무월경 포함) |
| [3161265](https://pubmed.ncbi.nlm.nih.gov/3161265/) | 1985 | 약력학 연구 | Acta Obstet Gynecol Scand Suppl | desogestrel 단독 및 에티닐에스트라디올 병용 시 안드로겐성 평가 |
| [8447356](https://pubmed.ncbi.nlm.nih.gov/8447356/) | 1993 | 임상연구 | Am J Obstet Gynecol | desogestrel/에티닐에스트라디올 복합 경구피임제의 내약성 |
| [8324604](https://pubmed.ncbi.nlm.nih.gov/8324604/) | 1993 | Review | Br Med Bull | 복합 경구피임제의 수용성과 효과적 사용 |
| [1436906](https://pubmed.ncbi.nlm.nih.gov/1436906/) | 1992 | Review | Obstet Gynecol Surv | gestodene, norgestimate, desogestrel 신규 프로제스틴 개관 |

<!-- review:begin kr-lt-20261225-desogestrel-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Desogestrel을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01076582](https://clinicaltrials.gov/study/NCT01076582) | Comparative Trial in Hormone Withdrawal Associated Symptoms | Phase 3 | Completed | 592 | Seoul | 2010-04 – 2011-10 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-desogestrel-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201901551 | 릴리애정 | 흰색의 양면이 볼록한 원형 정제 | (주)한국파비스제약 | — | 유효 |
| 200009522 | 머시론정 | 흰색의 원형정제 | 알보젠코리아(주) | — | 유효 |
| 201803160 | 쎄스콘미니정 | 흰색의 원형 필름코팅정 | 지엘파마(주) | — | 유효 |
| 202107800 | 순하나정(데소게스트렐) | 흰색 또는 미백색의 원형 필름코팅 정제 | 광동제약(주) | — | 유효기간만료 |
| 201706350 | 센스데이정 | 각인이 있는 흰색의 원형 정제 | (주)유한양행 | — | 유효 |

위 표는 허가 12건 중 5건입니다.

<!-- licenses:end -->

위에는 주요 허가 일부만 나열했습니다(허가 건수와 상태는 빠른 개요 참조).

<!-- review:begin kr-lic-20261124b-desogestrel-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “허가증은 총 8건이며, 위에는 주요 5건만 나열했습니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 허가 건수가 자료와 맞지 않아, 건수를 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124b-desogestrel-1 -->

<!-- review:begin kr-lf-20261225-desogestrel-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Desogestrel의 자료에는 허가 12건이 있고, 그중 7건이 유효하며 5건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M083365]데소게스트렐\|[M223147]에티닐에스트라디올 | 5 |
| 주성분 (MFDS 원문) | [M083365]데소게스트렐 | 2 |
| 업체 | 알보젠코리아(주) | 2 |
| 업체 | (주)한국파비스제약 | 1 |
| 업체 | 지엘파마(주) | 1 |
| 업체 | (주)유한양행 | 1 |
| 업체 | 현대약품(주) | 1 |
| 업체 | 그 밖에 1종 | 1 |
| 제형 구성 | 복합제 | 5 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 7건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-desogestrel-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 43건이 조회되었으며, 확인된 항목은 모두 중등도(Moderate)입니다. 주요 항목은 다음과 같습니다.
  - 혈당강하제: 메트포르민, 로지글리타존, 나테글리니드, 알로글립틴, 리나글립틴, 다파글리플로진, 에르투글리플로진
  - GLP-1 계열: 리라글루티드, 릭시세나티드, 알비글루티드
  - 인슐린 제제: 인슐린 아스파트, 데글루덱, 데터미르, 글룰리신 등
  - 기타: 아프레피탄트, 글리세롤 페닐부티레이트, 메트렐렙틴

기타 경고 및 금기는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
무월경을 직접 다룬 연구 중 desogestrel 자체를 평가한 것은 확인되지 않았고, 관련 근거는 복합 경구피임제나 다른 목적의 연구에 한정됩니다. 따라서 근거 수준은 L5이며, 현 단계에서는 예측 가설로만 볼 수 있습니다.

**진행하려면 필요한 것:**
- NCT00946192의 중재군 확인 (desogestrel 포함 여부)
- desogestrel 단독 요법의 무월경 치료 효과를 직접 평가한 연구
- 작용 기전 데이터 확보
- 허가사항(경고·금기) 확인 및 시판 현황(취소 여부) 확인
- 다른 상위 예측 질환(여드름 등)과의 우선순위 비교 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL1533 (desogestrel): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1533) |
| 2026-11-24 | 허가 건수: “허가증은 총 8건이며, 위에는 주요 5건만 나열했습니다.” → 자료 기준으로 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 7건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

