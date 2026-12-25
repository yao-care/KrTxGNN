---
layout: default
title: Gemifloxacin Mesylate
parent: 모델 예측만 (L5)
nav_order: 451
evidence_level: L5
indication_count: 10
drugbank_id: DB01155
monitor_inn: "Gemifloxacin"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague", "congenital hematological disorder", "endomyometritis"]
last_modified_at: 2026-12-19
description: "Gemifloxacin Mesylate: 예측 신규 적응증 고아밀라제혈증 (hyperamylasemia) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Gemifloxacin Mesylate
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

## Gemifloxacin Mesylate: 고아밀라제혈증 (hyperamylasemia)
{: .text-alpha }

## 한 문장 요약

Gemifloxacin Mesylate는 플루오로퀴놀론계 항균제입니다.
TxGNN 모델은 **고아밀라제혈증(hyperamylasemia)**에 효과가 있을 수 있다고 예측하지만, 현재 이 예측을 지지하는 **임상시험은 0건**, **문헌도 0편**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200202740/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201307117/EE) |
| 예측 신규 적응증 | 고아밀라제혈증 (hyperamylasemia) |
| TxGNN 예측 점수 | 0.9989 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Gemifloxacin Mesylate의 작용 기전(비공식 번역): “DNA 자이라제 억제제; 토포이소머라제 IV 억제제”. 영어 원문: "DNA gyrase inhibitor; Topoisomerase IV inhibitor" ([ChEMBL CHEMBL1200621 (gemifloxacin mesylate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200621), CC BY-SA 3.0; 확인일 2026-12-19). 알려진 정보에 따르면 Gemifloxacin은 플루오로퀴놀론계 항균제로, 세균의 DNA gyrase와 topoisomerase IV를 억제하는 것으로 알려져 있습니다.

고아밀라제혈증은 치료 대상 질환이라기보다 혈중 아밀라제 수치가 상승한 검사 소견입니다. 항균제가 이를 개선할 기전적 근거는 확인되지 않습니다. 오히려 일부 약물에서는 췌장 효소 상승이 드문 이상반응 신호로 나타나므로, 이 예측은 치료 효과가 아니라 단순한 연관성을 반영했을 가능성이 있습니다.

따라서 0.9989라는 높은 점수는 모델 내부의 예측값일 뿐이며, 임상시험이나 문헌의 뒷받침은 없습니다.

<!-- review:begin kr-lt-20261225-gemifloxacin_mesylate-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Gemifloxacin Mesylate을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02368470](https://clinicaltrials.gov/study/NCT02368470) | Randomized Study on Efficacy of Gemifloxacin-based Regimen for Helicobacter Pylori Infection | Phase 3 | Unknown | 252 | Samsung Medical Center | 2015-02 – 2015-10 |
| [NCT01879007](https://clinicaltrials.gov/study/NCT01879007) | Phase I Trial for Pharmacokinetic Characteristics of Factive 200mg Intravenous Formulation (Gemifloxacin 200mg) With Factive 320mg Tablet Formulation… | Phase 1 | Completed | 16 | Asan medical center | 2006-01 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-gemifloxacin_mesylate-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200202740 | 팩티브정320밀리그램(제미플록사신메실산염) | 흰색 또는 거의 흰색의 타원형 필름코팅정 | (주)엘지화학 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200202740/EE) | 유효 |
| 201307117 | 팩티브주200밀리그램(제미플록사신메실산염) | 흰색에서 밝은 갈색의 동결건조된 분말이 갈색 바이알에 든 주사제 | (주)엘지화학 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201307117/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-gemifloxacin_mesylate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Gemifloxacin Mesylate의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M266291]제미플록사신메실산염 | 2 |
| 업체 | (주)엘지화학 | 2 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-gemifloxacin_mesylate-1 -->

## 결론 및 다음 단계

**결정: Hold**

**사유:**
고아밀라제혈증에 대한 임상시험과 문헌이 없고 기전적 연결고리도 확인되지 않아 근거 수준은 L5입니다. 높은 예측 점수만으로는 개발을 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기, 상호작용)의 확보 및 검토
- 작용 기전 데이터 보완
- 고아밀라제혈증과의 연관성을 검증하는 전임상 또는 임상 연구
- 이 예측이 치료 효과가 아닌 이상반응 연관성을 반영한 것인지 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1200621 (gemifloxacin mesylate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200621) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

