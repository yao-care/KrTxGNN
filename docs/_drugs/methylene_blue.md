---
layout: default
title: Methylene Blue
parent: 모델 예측만 (L5)
nav_order: 510
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Methylene Blue: 예측 신규 적응증 기관지염 (Bronchitis) (근거 수준 L5). 기존 적응증: 약물에 의한 메트헤모글로빈혈증"
monitor_inn: "METHYLENE BLUE"
predicted_indications: ["bronchitis"]
---

# Methylene Blue
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **1** 건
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

## Methylene Blue: 기존 적응증에서 기관지염으로
{: .text-alpha }

## 한 문장 요약

Methylene blue(메틸렌블루)의 한국 허가 자료상 제품은 주사제(프로베블루주 0.5%)입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). TxGNN 모델은 **기관지염(bronchitis)**에 효과가 있을 수 있다고 예측하지만, 현재 임상시험은 **0건**이며 문헌 8편은 모두 치료 근거와 무관합니다. 따라서 이 예측은 모델 점수에만 의존하고 있습니다.

<!-- review:begin kr-lic-20261201s-methylene_blue-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Methylene blue(메틸렌블루)는 국내에서 주사제(프로베블루주 0.5%)로 허가·시판 중인 약물입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-methylene_blue-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 약물에 의한 메트헤모글로빈혈증 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201708376/EE)) |
| 예측 신규 적응증 | 기관지염 (Bronchitis) |
| TxGNN 예측 점수 | 0.9997 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Methylene Blue 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “메틸렌블루는 metHb가 헤모글로빈으로 전환되는 비효소적 산화환원 반응을 촉진하는 수용성 티아진 염료이다. 생체 내에서 메틸렌블루는 먼저 NADPH 환원효소를 통해 류코메틸렌블루(LMB)로 전환된다. 이후 metHb의 3가 철(ferric iron)을 정상 헤모글로빈의 2가 철(ferrous) 상태로 환원시키는 것은 LMB 분자이다.” 영어 원문: "Methylene blue is a water soluble thiazine dye that promotes a non-enyzmatic redox conversion of metHb to hemoglobin. In situ, methylene blue is first converted to leucomethylene blue (LMB) via NADPH reductase. It is the LMB molecule which then reduces the ferric iron of metHb to the ferrous state of normal hemoglobin." ([DailyMed: Provayblue (methylene blue) prescribing information, American Regent, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4f6848e5-35ed-4046-b13c-3032b5ba3232), 버전 2025-05-28; 확인일 2026-11-19). 이론적으로 methylene blue는 일산화질소 합성효소와 구아닐산 고리화효소를 억제하는 것으로 알려져 있어 기도 염증과 평활근 긴장도에 영향을 줄 가능성이 있습니다. 다만 이는 추측 수준입니다.

검색된 문헌에서 methylene blue는 기관지 내시경 검사의 진단용 염색제로만 등장합니다. 기관지염 치료 효과를 시사하는 자료는 없습니다. 이 예측(점수 0.9997)은 치료 근거보다는 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성을 반영했을 가능성이 크며, 생물학적 근거는 아닙니다.

참고로 같은 약물의 예측 목록에는 메트헤모글로빈혈증(알파형 및 메트헤모글로빈 환원효소 결핍형)도 있습니다. 이쪽은 기전적 타당성이 높지만, 기관지염과는 별개의 예측입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

검색된 문헌은 모두 기관지염 치료와 직접 관련이 없습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [9387672](https://pubmed.ncbi.nlm.nih.gov/9387672/) | 1996 | 진단 염색 연구 | Zhonghua Wai Ke Za Zhi | 기관지 내시경에서 methylene blue 염색으로 중심형 폐암 진단 (염색 양성률 97.14%, 기관지염 8.33%) |
| [7313968](https://pubmed.ncbi.nlm.nih.gov/7313968/) | 1981 | 진단 염색 연구 | Terapevticheskii Arkhiv | 위장관·기관지 종양의 양성/악성 감별을 위한 methylene blue 색소내시경 |
| [8420409](https://pubmed.ncbi.nlm.nih.gov/8420409/) | 1993 | 방법론 연구 | Am Rev Respir Dis | 기관지폐포세척액 내 폐포 체액량 정량을 위한 표지자 중 하나로 methylene blue 사용 |
| [6121761](https://pubmed.ncbi.nlm.nih.gov/6121761/) | 1982 | 전임상 약리 | Int J Clin Pharmacol Ther Toxicol | 새로운 베타차단제 연구에서 순환시간 측정에 methylene blue 사용 |
| [31419501](https://pubmed.ncbi.nlm.nih.gov/31419501/) | 2020 | 전임상 (동물 조직) | J Ethnopharmacol | Lippia alnifolia 정유의 기니피그 기관 이완 효과 (methylene blue와 무관) |
| [21767626](https://pubmed.ncbi.nlm.nih.gov/21767626/) | 2011 | 전임상 (동물) | J Ethnopharmacol | Aloysia gratissima의 항우울·신경보호 효과 (기관지염은 전통 용도로만 언급) |
| [29254574](https://pubmed.ncbi.nlm.nih.gov/29254574/) | 2018 | 분석/센서 방법 | Anal Chim Acta | 테오필린 검출용 전기화학 앱타센서 |
| [20084922](https://pubmed.ncbi.nlm.nih.gov/20084922/) | 2009 | 증례 보고 | Mikrobiyol Bul | 면역능이 정상인 환자의 Moraxella catarrhalis 심내막염 1례 |

<!-- review:begin kr-lt-20261225-methylene_blue-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Methylene Blue을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01797978](https://clinicaltrials.gov/study/NCT01797978) | Methylene Blue in Severe Sepsis and Septic Shock | Phase 3 | Unknown | 354 | Seoul National University Bundang Hospital · Seoul National University Hospital · SMG - SNU Boramae Medical Center | 2013-02 – 2017-03 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-methylene_blue-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201708376 | 프로베블루주0.5%(메틸렌블루) | 짙은 청색의 액이 무색투명한 유리앰플에 든 주사제 | (주)삼오제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201708376/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-methylene_blue-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Methylene Blue의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M203114]메틸렌블루 | 1 |
| 업체 | (주)삼오제약 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-methylene_blue-1 -->

## 안전성 고려사항

- **금기 가능 질환 (지식 그래프 기반)**: 허가사항 본문이 아니라 TxGNN 지식 그래프의 약물-질환 금기 연결에서 추출한 정보입니다. 주요 항목은 다음과 같습니다.
  - G6PD 결핍 (용혈 위험)
  - 간질환·간부전, 신장질환
  - 울혈성 심부전, 관상동맥질환, 고혈압, 심장 전도장애, 심정지
  - 당뇨병, 당뇨병성 케톤산증
  - 혈액응고장애, 혈우병, 빈혈
  - 중증근무력증 등 신경근접합부 질환
- **약물 상호작용**: 총 100건이 확인되었고, 아래는 일부입니다. 세로토닌 증후군과 관련된 약물이 다수 포함됩니다.
  - **Major**: Bupropion, Morphine, Ondansetron, Granisetron, Palonosetron, Dolasetron, Phentermine, Fenfluramine, Dexfenfluramine, Lorcaserin, Mazindol, Diethylpropion, Ephedrine, Isometheptene, Opium
  - **Moderate**: Epinephrine (전신·안과·국소), Ephedrine (비강)

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 점수는 매우 높지만(0.9997) 임상시험이 없고, 검색된 문헌에도 기관지염 치료 효과를 뒷받침하는 자료가 없습니다. 근거 수준은 L5이며, 안전성 측면에서도 금기 가능 질환과 Major 상호작용이 많습니다.

**진행하려면 필요한 것:**
- 허가사항(MFDS 첨부문서)의 적응증, 경고, 금기 확인
- 작용 기전(MOA) 데이터 확보 및 기관지염과의 기전적 연관성 검토
- 기관지염에 대한 전임상 또는 임상 근거 확보 (기도 염증·평활근 모델 등)
- 투여 경로 적합성 검토 (현재 국내 제형은 주사제만 있음)
- 참고: 메트헤모글로빈혈증 관련 예측은 기전적 타당성이 높아 별도 검토할 가치가 있습니다. 다만 알파형(M-헤모글로빈 변이)은 반응이 불량할 수 있고, 환원효소 결핍형은 이미 표준 진료에서 다뤄지고 있어 재창출 가치는 제한적입니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Provayblue (methylene blue) prescribing information, American Regent, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4f6848e5-35ed-4046-b13c-3032b5ba3232) |
| 2026-12-01 | „허가·시판 중“ → 허가 자료상 제품 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

