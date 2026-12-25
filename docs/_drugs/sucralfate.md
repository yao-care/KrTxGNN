---
layout: default
title: Sucralfate
parent: 모델 예측만 (L5)
nav_order: 705
evidence_level: L5
indication_count: 1
monitor_inn: "SUCRALFATE"
predicted_indications: ["duodenal obstruction"]
last_modified_at: 2026-12-15
description: "Sucralfate: 예측 신규 적응증 십이지장 폐쇄 (Duodenal Obstruction) (근거 수준 L5). 기존 적응증: 1. 주효능 효과 . 위산과다, 위 십이지장궤양, 다음 질환의 위점막 병변(미란, 출혈, 발적, 부종)의…"
---

# Sucralfate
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

## Sucralfate: 기존 적응증에서 십이지장 폐쇄로
{: .text-alpha }

## 한 문장 요약

Sucralfate는 국소 작용 점막 보호제로, 한국에서 단일 성분 정제 등으로 허가되어 있습니다(수출용 현탁액도 있음). 다만 허가 적응증 본문은 문서 링크로만 제공되어 구체적인 내용을 확인할 수 없습니다.
TxGNN 모델은 **십이지장 폐쇄(Duodenal Obstruction)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 연구한 임상시험은 **0건**, 문헌은 **6편**(모두 관련 질환 중심의 증례, 리뷰, 수의학 연구)에 그칩니다. 근거는 모델 예측 수준(L5)입니다.

<!-- review:begin kr-lic-20261201f-sucralfate-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “한국에서 단일 성분 정제로 허가되어 있습니다.” 정정: 원래 문장은 일부 허가 품목만 보고 제형을 단정하거나 일부 제형만 적었습니다. 같은 성분의 허가 품목 전체(원래 수집 규칙으로 집계된 품목; 식품의약품안전처 품목허가 상세 자료 2026-03과 현행 nedrug 허가 목록)의 제형으로 확인해 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보 (품목허가 상세 자료 2026-03, 현행 허가 목록)](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201f-sucralfate-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 주효능 효과 . 위산과다, 위 십이지장궤양, 다음 질환의 위점막 병변(미란, 출혈, 발적, 부종)의 개선 : 급성위염, 만성위염의 급성악화기 2. 다음 질환에도 사용할 수 있다. 역류성식도염 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202102428/EE)) |
| 예측 신규 적응증 | 십이지장 폐쇄 (Duodenal Obstruction) |
| TxGNN 예측 점수 | 0.9930 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 17건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Sucralfate 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “수크랄페이트가 십이지장 궤양의 치유를 촉진하는 기전은 아직 완전히 규명되지 않았으나, 전신 작용이 아닌 국소 작용을 통해 효과를 나타내는 것으로 알려져 있다. 다음 관찰 결과 또한 관련이 있는 것으로 보인다: 1.” 영어 원문: "Although the mechanism of sucralfate's ability to accelerate healing of duodenal ulcers remains to be fully defined, it is known that it exerts its effect through a local, rather than systemic, action. The following observations also appear pertinent: 1." ([DailyMed: Sucralfate Oral Suspension (sucralfate) prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e595c2a-edd0-43f7-a2db-69553b9557d9), 버전 2026-01-06; 확인일 2026-11-19). 알려진 정보에 따르면 Sucralfate는 국소 작용 점막 보호제입니다. 산성 환경에서 중합되어 끈적한 보호막을 형성하고, 궤양 부위에 결합하며, 담즙산과 펩신을 흡착합니다. 국소 프로스타글란딘 분비와 점막 방어를 자극할 가능성도 있습니다. 이러한 작용은 십이지장 궤양에서 확립된 효과를 설명합니다.

십이지장 궤양은 흉터나 부종으로 폐쇄를 일으킬 수 있습니다. 그러나 폐쇄는 기계적 결과이므로, 점막 보호제가 고정된 협착이나 종괴를 풀어줄 것으로 기대하기는 어렵습니다. 기껏해야 원인이 되는 소화성 궤양 질환을 치료하는 데 도움이 될 수 있습니다.

TxGNN 모델(딥러닝)의 높은 점수(0.9930)는 모델이 학습한 Sucralfate 관련 질환인 십이지장 궤양과 십이지장 폐쇄 사이의 유사성을 반영했을 가능성이 크며, 생물학적 근거를 의미하지는 않습니다. 또한 Sucralfate는 위석(bezoar)을 형성할 수 있고, 위 배출 지연 환자에서 위 출구 문제를 악화시킨 보고가 있어 이 질환에서는 안전성 우려가 있습니다.

## 문헌 근거

십이지장 폐쇄 자체를 직접 다룬 연구는 없습니다. 아래 문헌은 관련 질환(궤양 및 그 합병증)을 다루며, 대부분 Sucralfate와 직접 관련이 없습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [9596550](https://pubmed.ncbi.nlm.nih.gov/9596550/) | 1998 | Review | J Rheumatol Suppl | NSAID 관련 위장관 합병증(출혈, 천공, 위 출구 폐쇄)의 예방 전략 |
| [12635419](https://pubmed.ncbi.nlm.nih.gov/12635419/) | 2003 | Review | Gastroenterol Clin North Am | 임신 중 위·십이지장 궤양의 빈도, 증상, 치료 |
| [8165479](https://pubmed.ncbi.nlm.nih.gov/8165479/) | 1994 | 증례 보고 | Surg Endosc | 위공장문합술 후 거대 문합부 궤양과 그 합병증(폐쇄 포함) |
| [6428868](https://pubmed.ncbi.nlm.nih.gov/6428868/) | 1984 | 증례 보고 | Endoscopy | Billroth II 절제술 및 크론병 환자의 담관 결석 용해 중 Sucralfate를 맹루(blind loop)에 주입 |
| [3758011](https://pubmed.ncbi.nlm.nih.gov/3758011/) | 1986 | 수의학 연구 | Equine Vet J | 망아지의 위·십이지장 궤양 |
| [2004991](https://pubmed.ncbi.nlm.nih.gov/2004991/) | 1991 | 수의학 증례 | J Am Vet Med Assoc | 개의 십이지장 천공 궤양 수술 치료 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202102428 | 아루사민정(수크랄페이트) | 흰색의 원형 정제 | (주)인트로바이오파마 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202102428/EE) | 유효기간만료 |

위 표는 허가 최소 20건 중 1건입니다.

<!-- licenses:end -->

단일 성분 허가로는 위 표의 아루사민정((주)인트로바이오파마) 외에 수출용 현탁액(수크라메드현탁액, 슈메드현탁액 등)이 있습니다. 허가 건수와 상태는 빠른 개요와 위 표에 있습니다.

<!-- review:begin kr-lic-20261124b-sucralfate-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “허가 건수는 단일 성분 1건이며, 제조사는 (주)인트로바이오파마입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 허가 건수가 자료와 맞지 않아, 건수를 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124b-sucralfate-1 -->

<!-- review:begin kr-lf-20261225-sucralfate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Sucralfate의 자료에는 허가 20건이 있고, 그중 17건이 유효하며 3건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M223077]수크랄페이트수화물\|[M251061]비스무트시트르산염칼륨\|[M222983]라니티딘염산염 | 9 |
| 주성분 (MFDS 원문) | [M223077]수크랄페이트수화물 | 4 |
| 주성분 (MFDS 원문) | [M223077]수크랄페이트수화물\|[M222983]라니티딘염산염\|[M080503]구연산비스마스칼륨 | 1 |
| 주성분 (MFDS 원문) | [M080549]염산라니티딘\|[M223077]수크랄페이트수화물\|[M080503]구연산비스마스칼륨 | 1 |
| 주성분 (MFDS 원문) | [M080549]염산라니티딘\|[M080503]구연산비스마스칼륨\|[M050753]수크랄페이트 | 1 |
| 주성분 (MFDS 원문) | [M223077]수크랄페이트수화물\|[M262279]비스무트시트르산염칼륨\|[M222983]라니티딘염산염 | 1 |
| 업체 | (주)화이트생명과학 | 2 |
| 업체 | (주)씨엠지제약 | 1 |
| 업체 | 에스에스팜(주) | 1 |
| 업체 | 한림제약(주) | 1 |
| 업체 | 대한뉴팜(주) | 1 |
| 업체 | 그 밖에 11종 | 11 |
| 제형 구성 | 복합제 | 13 |
| 제형 구성 | 단일제 | 4 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 17건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-sucralfate-1 -->

## 안전성 고려사항

- **지식 그래프상 금기 관계** (허가 문구가 아닌 TxGNN 지식 그래프 기반): 고혈당, 만성 신장병, 만성 신부전 증후군, 말기 신부전
- **약물 상호작용**: 조회 결과 총 100건이 확인되었으며, 주요 항목은 다음과 같습니다.
  - **Major**: Dolutegravir, Bictegravir
  - **Moderate**: Doxycycline, Tetracycline, Alendronic acid, Risedronic acid, Ibandronate, Pioglitazone, Alogliptin, Acarbose, Albiglutide, Allopurinol, Ascorbic acid, Baloxavir marboxil, Calcifediol
  - **Minor**: Acebutolol, Atenolol, Betaxolol, Bisoprolol, Anagrelide
- **이 적응증과 관련된 우려**: 위석 형성 및 위 배출 지연 환자에서 위 출구 문제를 악화시킬 수 있다는 보고가 있습니다.

허가사항의 경고 및 금기 문구는 확인하지 못했으므로 허가사항을 직접 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
십이지장 폐쇄를 직접 연구한 임상시험이나 문헌이 없어 근거 수준이 L5이며, 점수는 TxGNN 모델(딥러닝)이 학습한 십이지장 궤양 등 관련 질환과의 유사성을 반영했을 가능성이 크고 생물학적 근거는 아닙니다. 기계적 폐쇄에 대한 기전적 타당성이 낮고 위석 형성 등 안전성 우려도 있어 현 단계에서는 진행을 보류합니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기, 적응증 본문) 확보: 식약처 사이트에서 허가 문서를 내려받아 분석
- 작용 기전(MOA) 데이터 보완 (DrugBank 조회)
- 십이지장 폐쇄 환자를 직접 대상으로 한 임상 또는 전임상 근거
- 위 배출 지연 및 위석 형성 위험에 대한 안전성 평가
- 신기능 저하 환자에 대한 사용 지침 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Sucralfate Oral Suspension (sucralfate) prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e595c2a-edd0-43f7-a2db-69553b9557d9) |
| 2026-11-24 | 허가 건수: “허가 건수는 단일 성분 1건이며, 제조사는 (주)인트로바이오파마입니다.” → 자료 기준으로 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | 제형: 정제 외에 현탁액 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보 (품목허가 상세 자료 2026-03, 현행 허가 목록)](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 17건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

