---
layout: default
title: Tretinoin
parent: 모델 예측만 (L5)
nav_order: 760
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Tretinoin: 예측 신규 적응증 류마티스 결절증 (rheumatoid nodulosis) (근거 수준 L5). 기존 적응증: 심상성 여드름(보통 여드름) 및 광노화(미세주름, 과색소 침착)완화"
monitor_inn: "TRETINOIN"
predicted_indications: ["rheumatoid nodulosis", "rheumatoid factor-positive polyarticular juvenile idiopathic arthritis", "juvenile idiopathic arthritis", "juvenile chronic polyarthritis", "juvenile arthritis due to defect in LACC1", "osteoarthritis", "pseudoachondroplasia", "acromesomelic dysplasia, Hunter-Thompson type", "Quinquaud's folliculitis decalvans"]
---

# Tretinoin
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

## Tretinoin: 허가 적응증 정보 미확인 상태에서 류마티스 결절증으로
{: .text-alpha }

## 한 문장 요약

Tretinoin은 한국에서 크림, 겔, 외용액, 연질캡슐 등으로 허가된 레티노이드 계열 약물입니다(허가 건수와 상태는 빠른 개요 참조). TxGNN 모델은 **류마티스 결절증(rheumatoid nodulosis)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 **임상시험은 0건**이고 직접 관련된 **문헌도 없습니다**. 현재는 모델 예측만 있는 단계입니다.

<!-- review:begin kr-lic-20261124b-tretinoin-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “Tretinoin은 한국에서 크림, 겔, 외용액, 연질캡슐 등 7건이 허가된 레티노이드 계열 약물입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 허가 건수가 자료와 맞지 않아, 건수를 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124b-tretinoin-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 심상성 여드름(보통 여드름) 및 광노화(미세주름, 과색소 침착)완화 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201604596/EE)) |
| 예측 신규 적응증 | 류마티스 결절증 (rheumatoid nodulosis) |
| TxGNN 예측 점수 | 0.9984 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 9건 / 전체 14건) |
| 허가증 수 | 14건 (유효 9건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Tretinoin 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “트레티노인은 배양 및 생체 내에서 APL 세포의 세포분화와 증식 감소를 유도한다. APL 환자에서 트레티노인 치료는 백혈병 클론에서 유래한 원시 전골수구의 초기 성숙을 일으키며, 이어서 완전관해(CR)에 도달한 환자에서는 골수와 말초혈액이 정상적인 다클론성 조혈세포로 재증식된다.” 영어 원문: "Tretinoin induces cytodifferentiation and decreased proliferation of APL cells in culture and in vivo. In APL patients, tretinoin treatment produces an initial maturation of the primitive promyelocytes derived from the leukemic clone, followed by a repopulation of the bone marrow and peripheral blood by normal, polyclonal hematopoietic cells in patients achieving complete remission (CR)." ([DailyMed: tretinoin prescribing information, Par Health USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9c4ae9d9-c2a0-4995-a27a-e3f0f0284db9), 버전 2026-08-20; 확인일 2026-11-19). 알려진 정보에 따르면 tretinoin은 레티노이드 계열 약물로, 레티노산 수용체(RAR) 신호를 통해 세포 분화와 면역 반응에 관여할 수 있습니다.

이를 근거로 T세포 분화와 염증성 사이토카인에 영향을 주어 류마티스 질환에 작용할 가능성을 생각해 볼 수 있습니다. 다만 이는 이론적 추정일 뿐이며, 류마티스 결절증에 대한 직접적인 근거는 없습니다. 이 점수는 TxGNN 모델(딥러닝)에서 나온 것으로, 모델이 관련 질환 사이에서 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아닙니다. 따라서 높은 점수만으로 효능이 입증되지는 않습니다.

예측 순위 상위 10개 중 대부분(류마티스 결절증, 소아 특발성 관절염 계열, 척추관절병증 감수성 등)은 관절·면역 질환군에 속합니다. 소아 관절염 계열 항목들은 서로 동의어이거나 중복되는 개념이어서 독립적인 근거로 볼 수 없습니다. 이 외에 골이형성증과 모낭염 항목도 있으며, 모낭염(Quinquaud 탈모성 모낭염)이 피부과적으로는 가장 그럴듯하지만 이 역시 근거가 없습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

류마티스 결절증에 대한 직접 문헌은 없습니다. 다음은 상위 예측 중 골관절염 항목에서 검색된 문헌이지만, tretinoin의 효능을 지지하지 않습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [34745498](https://pubmed.ncbi.nlm.nih.gov/34745498/) | 2021 | 리뷰/빅데이터 분석 | Journal of Healthcare Engineering | 무릎 골관절염에서 PRP 관절강 내 주사를 다룬 연구로, tretinoin과 무관 |
| [18463343](https://pubmed.ncbi.nlm.nih.gov/18463343/) | 2008 | 증례 보고 | American Journal of Health-System Pharmacy | 급성 전골수성백혈병에서 삼산화비소 투여 후 급성 신부전, 위장관 출혈, 심장 부정맥이 발생한 증례로, 효능 근거가 아님 |

<!-- review:begin kr-lt-20261225-tretinoin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Tretinoin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT03933774](https://clinicaltrials.gov/study/NCT03933774) | PHNA, Efficacy of Tretinoin Cream on Post-phototherapy Hyperpigmentation | N/A | Completed | 25 | St. Vincent's Hospital | 2019-04-29 – 2019-11-29 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-tretinoin-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200711978 | 아큐어겔(트레티노인·에리트로마이신)(수출용) | 미황색~황색의 투명한 겔 | (주)에이프로젠바이오로직스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200711978/EE) | 유효 |
| 201604596 | 투앤티크림0.025%(트레티노인) | 흰색 또는 연한 노란색의 균질한 크림제 | 주식회사더유제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201604596/EE) | 유효 |
| 199504168 | 베사노이드연질캡슐10밀리그램(트레티노인) | 황색의 유액이 든 상면 : 불투명한 황색, 하면 : 불투명한 적갈색의 난… | 디케이에스에이치코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199504168/EE) | 유효 |
| 201605430 | 프리앤티크림 | 미황색의 크림제 | 주식회사더유제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201605430/EE) | 유효 |
| 199800853 | 하이틴겔(수출용) | 전질이 고른 흰색 ~ 연한노란색의 불투명한 겔 | 아주약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199800853/EE) | 유효 |

위 표는 허가 14건 중 5건입니다.

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 레티노이드 계열(분화 유도 약물). 경구 캡슐 제품은 항종양 용도로 사용될 수 있습니다. |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 (레티노이드는 최기형성이 있어 임신 가능성이 있는 취급자는 주의 필요) |

<!-- review:begin kr-lf-20261225-tretinoin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Tretinoin의 자료에는 허가 14건이 있고, 그중 9건이 유효하며 5건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M051617]트레티노인\|[M223129]에리트로마이신 | 3 |
| 주성분 (MFDS 원문) | [M051617]트레티노인 | 3 |
| 주성분 (MFDS 원문) | [M051981]히드로퀴논\|[M051617]트레티노인\|[M040741]플루오시놀론아세토니드 | 2 |
| 주성분 (MFDS 원문) | [M040818]히드로코르티손\|[M051981]히드로퀴논\|[M051617]트레티노인 | 1 |
| 업체 | 주식회사더유제약 | 2 |
| 업체 | (주)에이프로젠바이오로직스 | 1 |
| 업체 | 디케이에스에이치코리아(주) | 1 |
| 업체 | 아주약품(주) | 1 |
| 업체 | 주식회사제뉴원사이언스 | 1 |
| 업체 | 그 밖에 3종 | 3 |
| 제형 구성 | 복합제 | 6 |
| 제형 구성 | 단일제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 9건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-tretinoin-1 -->

## 안전성 고려사항

- **금기 관련 지식그래프 정보** (허가사항이 아닌 모델 지식그래프 기반): 선번, 불안장애, 신장 질환, 췌장염, 간 질환, 담낭 질환, 울혈성 심부전, 부신피질 기능부전, 크론병, 염증성 장질환, 아토피 피부염, 골다공증, 정신병적 장애, 균상식육종 및 원발성 피부 T세포 림프종, 당뇨병, 당뇨병성 케톤산증 등이 연관되어 있습니다.
- **약물 상호작용** (총 100건 중 주요 항목):
  - **Major**: Doxycycline, Tetracycline, Minocycline, Vitamin A
  - **Moderate**: Aprepitant, Clarithromycin, Naltrexone
  - **Minor**: Levofloxacin
- **소아 사용 주의**: 전신 레티노이드는 최기형성과 성장기 아동의 골격 독성 우려가 있어, 소아 관절염 계열 예측에는 추가적인 안전성 검토가 필요합니다.

허가사항 기반의 경고 및 금기는 확인되지 않았으므로 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 예측 점수는 높지만(0.9984) 임상시험과 직접 관련 문헌이 없어 근거 수준이 L5에 머뭅니다. 허가 적응증 본문과 허가사항 안전성 정보도 확인되지 않아 안전성 1차 검토를 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 식약처 허가증(PDF)에서 적응증, 경고, 금기 정보 확보
- DrugBank 등에서 작용 기전(MOA) 데이터 확보
- 류마티스 결절증 및 관련 관절 질환에서 레티노이드의 효능을 다룬 전임상·임상 문헌 검색
- 투여 경로 적합성 검토 (현재 허가 제형은 외용제와 경구 캡슐이며, 예측 질환에 적합한 경로는 미확인)
- 소아 관절염 계열은 최기형성 및 골격 독성에 대한 별도 안전성 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: tretinoin prescribing information, Par Health USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9c4ae9d9-c2a0-4995-a27a-e3f0f0284db9) |
| 2026-11-24 | 허가 건수: “Tretinoin은 한국에서 크림, 겔, 외용액, 연질캡슐 등 7건이 허가된 레티노이드…” → 자료 기준으로 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 9건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

