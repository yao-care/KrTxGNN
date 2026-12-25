---
layout: default
title: Perphenazine
parent: 모델 예측만 (L5)
nav_order: 594
drugbank_id: DB00850
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Perphenazine: 예측 신규 적응증 망막 이영양증 (retinal dystrophy with or without extraocular anomalies) (근거 수준 L5). 기존 적응증: 정신분열병, 수술전·후의 구토, 메니에르증후군에 의한 어지러움, 이명"
monitor_inn: "PERPHENAZINE"
predicted_indications: ["retinal dystrophy with or without extraocular anomalies", "syndromic myopia", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "hydranencephaly (disease)", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "myopia 26, X-linked, female-limited", "congenital disorder of glycosylation with defective fucosylation", "myopia X-linked", "atypical glycine encephalopathy"]
---

# Perphenazine
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **9** 건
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

## Perphenazine: 페노티아진계 항정신병약에서 망막 이영양증 예측으로
{: .text-alpha }

## 한 문장 요약

Perphenazine은 페노티아진계 항정신병약으로, 한국에서 주사제와 정제 형태로 허가되어 시판 중입니다.
TxGNN 모델은 **망막 이영양증(retinal dystrophy with or without extraocular anomalies)**에 효과가 있을 수 있다고 예측하지만, 현재 **임상시험은 0건**입니다. 문헌 1편은 같은 계열 약물(thioridazine)의 **망막 독성** 사례 보고라서 치료 효과를 지지하지 않습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 정신분열병, 수술전·후의 구토, 메니에르증후군에 의한 어지러움, 이명 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199600631/EE)) |
| 예측 신규 적응증 | 망막 이영양증 (retinal dystrophy with or without extraocular anomalies) |
| TxGNN 예측 점수 | 0.9996 |
| 근거 수준 | L5 (모델 예측만 있고 치료 효과를 지지하는 연구 없음) |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Perphenazine 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “퍼페나진은 중추신경계의 모든 수준, 특히 시상하부에 작용한다. 그러나 치료 효과의 작용 부위 및 기전은 알려져 있지 않다.” 영어 원문: "Perphenazine has actions at all levels of the central nervous system, particularly the hypothalamus. However, the site and mechanism of action of therapeutic effect are not known." ([DailyMed: perphenazine prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e87e78e-d39c-44fc-95a0-70cdb2a91941), 버전 2026-11-11; 확인일 2026-11-19). 알려진 정보에 따르면 perphenazine은 도파민 D2 수용체를 차단하는 페노티아진계 항정신병약입니다. 그러나 이 기전과 유전성 망막 이영양증을 연결할 수 있는 근거는 확인되지 않았습니다.

수집된 문헌에서 망막과 관련된 내용은 thioridazine(다른 페노티아진계 약물)에 의한 색소성 망막병증 사례뿐입니다. 이는 치료 효과가 아니라 **계열 약물의 망막 독성 신호**에 해당합니다. 따라서 높은 예측 점수는 TxGNN 모델(딥러닝)이 관련 질환 간에 학습한 유사성을 반영했을 가능성이 있으며, 생물학적 근거를 의미하지는 않습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [14129300](https://pubmed.ncbi.nlm.nih.gov/14129300/) | 1964 | 증례 보고 | Am J Psychiatry | 하루 최대 1,400 mg의 thioridazine 투여와 관련된 색소성 망막병증 1례 (초록 없음, 제목 기준 요약). 치료 효과가 아닌 독성 보고 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199600631 | 페로친주(페르페나진염산염)(수출용) | 무색 내지 엷은 황색의 투명한 액이 든 갈색 투명한 앰플주사제 | (주)제일제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199600631/EE) | 유효 |
| 198500622 | 명인페르페나진정4밀리그램 | 분홍색의 원형 정제 | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500622/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-perphenazine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Perphenazine의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M232514]페르페나진염산염 | 1 |
| 주성분 (MFDS 원문) | [M091367]페르페나진 | 1 |
| 업체 | (주)제일제약 | 1 |
| 업체 | 명인제약(주) | 1 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-perphenazine-1 -->

## 안전성 고려사항

- **지식그래프상 금기 질환**: 허가사항이 아니라 TxGNN 지식그래프(PrimeKG)의 약물-질환 금기 연결에서 가져온 정보이므로 참고용입니다. 주요 항목은 다음과 같습니다.
  - 심혈관계: QT 연장 증후군, torsades de pointes, 기립성 저혈압, 심근경색, 심정지
  - 신경계: 간질, 기저핵 질환, 근긴장이상, 안검경련
  - 혈액계: 호중구감소증, 무과립구증, 혈소판감소증, 빈혈
  - 기타: 간 질환, 담낭 질환, 고혈당, 개방각 녹내장, 양성 전립선 비대증, 조증, 약물 남용/의존, 비만
- **약물 상호작용**: 조회된 상호작용은 총 100건입니다. 이 중 심각도 **Major**로 확인된 항목은 다음과 같습니다.
  - Bupropion
  - Morphine
  - Potassium citrate

  Moderate 등급에는 Epinephrine, Metformin, Pioglitazone, Atropine, Clarithromycin 등이 있습니다.
- **계열 약물 망막 독성**: 같은 페노티아진계 약물에서 색소성 망막병증이 보고되어 있습니다. 망막 질환을 대상으로 하는 재창출에서는 반드시 고려할 안전성 신호입니다.

허가사항상 경고 및 금기는 허가정보 PDF를 직접 확인해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
망막 이영양증에 대한 임상시험과 치료 효과를 지지하는 문헌이 없고, 유일한 문헌은 계열 약물의 망막 독성을 보고합니다. 기전상 연결고리도 확인되지 않아 현재 단계에서 진행할 근거가 없습니다.

**진행하려면 필요한 것:**
- 허가정보 PDF에서 적응증, 경고, 금기 확인
- 작용 기전 데이터 확보 (DrugBank 등)
- 망막 이영양증에 대한 전임상 또는 기전 연구와 망막 독성 위험 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: perphenazine prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e87e78e-d39c-44fc-95a0-70cdb2a91941) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

