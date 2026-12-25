---
layout: default
title: Silodosin
parent: 모델 예측만 (L5)
nav_order: 691
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Silodosin: 예측 신규 적응증 Ambras형 범발성 선천성 다모증 (Ambras type hypertrichosis universalis congenita) (근거 수준 L5). 기존 적응증: 전립선 비대증에 수반하는 배뇨장애"
monitor_inn: "SILODOSIN"
predicted_indications: ["Ambras type hypertrichosis universalis congenita", "hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "familial isolated trichomegaly"]
---

# Silodosin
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

## Silodosin: 양성 전립선 비대증에서 Ambras형 범발성 선천성 다모증으로
{: .text-alpha }

## 한 문장 요약

Silodosin은 선택적 알파-1A 아드레날린 수용체 길항제로, 한국에서 전립선 관련 배뇨 증상 치료제로 허가·시판되고 있습니다. TxGNN 모델은 **Ambras형 범발성 선천성 다모증(Ambras type hypertrichosis universalis congenita)**에 효과가 있을 것으로 예측했지만, 이를 뒷받침하는 **임상시험은 0건, 문헌도 0건**입니다. 모델 점수만 있는 예측이며 기전상 근거도 확인되지 않았습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 전립선 비대증에 수반하는 배뇨장애 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201502717/EE)) |
| 예측 신규 적응증 | Ambras형 범발성 선천성 다모증 (Ambras type hypertrichosis universalis congenita) |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 12건 / 전체 16건) |
| 허가증 수 | 16건 (유효 12건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Silodosin 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “실로도신은 인간의 전립선, 방광 기저부, 방광경부, 전립선 피막 및 전립선 요도에 위치하는 시냅스후 알파-1 아드레날린 수용체의 선택적 길항제이다. 이러한 알파-1 아드레날린 수용체의 차단은 이들 조직의 평활근을 이완시켜 요류를 개선하고 BPH 증상을 감소시킬 수 있다.” 영어 원문: "Silodosin is a selective antagonist of post-synaptic alpha-1 adrenoreceptors, which are located in the human prostate, bladder base, bladder neck, prostatic capsule, and prostatic urethra. Blockade of these alpha-1 adrenoreceptors can cause smooth muscle in these tissues to relax, resulting in an improvement in urine flow and a reduction in BPH symptoms." ([DailyMed: silodosin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=94bca72c-c74a-4181-8b6a-a0a2f654a0a7), 버전 2026-10-30; 확인일 2026-11-19). 알려진 정보에 따르면 Silodosin은 알파-1A 수용체를 선택적으로 차단하여 전립선과 방광 경부의 평활근을 이완시키는 약물입니다.

Ambras 증후군은 모낭 발달에 영향을 주는 유전적·염색질 구조 변화(예: TRPS1 인근 구조 변이)와 관련된 희귀 선천성 다모증입니다. 알파-1A 차단과는 직접적인 기전 연결이 확인되지 않습니다.

따라서 매우 높은 TxGNN 점수(0.9999)는 TxGNN 모델(딥러닝)이 산출한 값으로, 관련 질환 간에 모델이 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아닙니다. 상위 6개 예측(다모증, 치아·치주 기형 증후군, Dandy-Walker 기형 증후군, 유전성 모간 이상, 가족성 속눈썹 과장증)도 모두 같은 한계를 가집니다. 특히 다모증은 약물이 오히려 증상을 악화시킬 가능성도 배제할 수 없어 효과 방향이 불확실합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-silodosin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Silodosin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01260129](https://clinicaltrials.gov/study/NCT01260129) | Safety and Efficacy of QD Versus BID Silodosin With Lower Urinary Tract Symptoms Suggestive of BPH | Phase 4 | Completed | 424 | The Catholic Univ., Bucheon ST.Mary's Hospital · Busan National Univ. Hospital · Konkuk Univ, Chungju Hospital 외 11곳 | 2010-10 – 2011-10 |
| [NCT02106182](https://clinicaltrials.gov/study/NCT02106182) | Efficacy and Safety of Silodosin on Nocturia for Patients With Benign Prostatic Hyperplasia | Phase 4 | Completed | 135 | Bucheon St.Mary's Hospital · Ajou University Hospital · Pusan Natonal University Hospital 외 3곳 | 2014-01-02 – 2016-08-01 |
| [NCT01533389](https://clinicaltrials.gov/study/NCT01533389) | Efficacy and Safety of Silodosin in the Treatment of Natural Expulsion in Patients With Ureteral Stones | Phase 4 | Completed | 114 | NHIC Ilsan Hospital · Myongji Hospital · Kangbuk Samsung Medical Center 외 2곳 | 2011-10 – 2012-08 |
| [NCT01259531](https://clinicaltrials.gov/study/NCT01259531) | Study of a α1A Adrenoceptor Selective Antagonist Silodosin to Treat Severe Benign Prostatic Hyperplasia(BPH) | Phase 4 | Completed | 100 | Seoul national university hospital | 2010-12 – 2011-09 |
| [NCT01228370](https://clinicaltrials.gov/study/NCT01228370) | Efficacy and Safety of Silodosin on Voiding Dysfunction Associated With Neurogenic Bladder | Phase 4 | Completed | 95 | Daegu Catholic Univ. Medical Center · Daegu Fatima Hospital · Keimyung Univ. Dongsan Medical Center 외 3곳 | 2011-04 – 2012-01 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 5건이 확인되었고 그중 5건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-silodosin-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201502717 | 트루패스구강붕해정8밀리그램(실로도신) | 흰색 또는 미황색의 원형 구강붕해정 | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201502717/EE) | 유효 |
| 201508351 | 트루렌정4밀리그램(실로도신) | 흰색의 원형 필름코팅정 | 위더스제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201508351/EE) | 유효 |
| 201508347 | 트루테라정4밀리그램(실로도신) | 흰색의 원형 필름코팅정 | (주)메디카코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201508347/EE) | 유효 |
| 201508378 | 트루윈정4밀리그램(실로도신) | 흰색의 원형 필름코팅정 | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201508378/EE) | 유효 |
| 201502417 | 실루로신캡슐4밀리그램(실로도신) | 흰색 내지 연한 황백색의 과립 또는 가루가 든 상하부 불투명 흰색의 경질… | (주)비보존제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201502417/EE) | 유효 |

위 표는 허가 16건 중 5건입니다.

<!-- licenses:end -->

이 외에도 실도신캡슐 4mg·8mg, 유리도신정, 수출용 실버도신캡슐 4mg·8mg, 후리패스캡슐, 트루패스정 허가가 있습니다(허가 건수와 상태는 빠른 개요 참조). 허가 적응증 원문은 링크로만 제공되어 요약하지 못했습니다.

<!-- review:begin kr-lic-20261201s-silodosin-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “이 외에도 유효 허가가 7건 더 있습니다(실도신캡슐 4mg·8mg, 유리도신정, 수출용 실버도신캡슐 4mg·8mg, 후리패스캡슐, 트루패스정).” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-silodosin-1 -->

<!-- review:begin kr-lf-20261225-silodosin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Silodosin의 자료에는 허가 16건이 있고, 그중 12건이 유효하며 4건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M230909]실로도신 | 12 |
| 업체 | 제이더블유중외제약(주) | 2 |
| 업체 | 한미약품(주) | 2 |
| 업체 | (주)종근당 | 2 |
| 업체 | 위더스제약(주) | 1 |
| 업체 | (주)메디카코리아 | 1 |
| 업체 | 그 밖에 4종 | 4 |
| 제형 구성 | 단일제 | 12 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 12건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-silodosin-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 99건이 확인되었습니다. 주요(Major) 등급으로는 **Clarithromycin**이 있습니다. 보통(Moderate) 등급으로는 Bupropion, Aprepitant, Morphine, Dexamethasone, Cimetidine, Miconazole, Clotrimazole, SGLT2 억제제(Canagliflozin, Dapagliflozin, Empagliflozin, Ertugliflozin) 등이 있습니다.
- **지식 그래프상 금기 질환**(허가 문서가 아닌 TxGNN 지식 그래프 기반): 다계통 위축증, 체위성 기립성 빈맥 증후군, 기립성 저혈압, 간부전, 신장 질환, 요관농양, 수술 중 홍채 이완 증후군(IFIS)

허가사항의 경고·금기 정보는 이번 데이터에 포함되지 않았으므로 허가사항을 직접 확인하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
임상시험과 문헌이 모두 없고 모델 예측(L5)만 존재합니다. 알파-1A 차단과 모낭 발달·선천성 다모증 사이의 기전적 연결도 확인되지 않아, 높은 점수만으로는 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기) 확보: 식약처 허가 문서 PDF 내려받아 분석
- 작용 기전(MOA) 데이터 보완: DrugBank 조회
- 알파-1A 차단과 모낭 또는 다모증 사이의 기전적 연관성을 보여주는 전임상 근거
- 효과 방향(치료 vs 악화) 검증
- 현재 예측된 질환들이 대부분 유전적 구조 결함인 만큼, 다른 후보 적응증에 대한 재탐색

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: silodosin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=94bca72c-c74a-4181-8b6a-a0a2f654a0a7) |
| 2026-12-01 | „유효 허가가 7건 더“ → 품목명만 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 12건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 5건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

