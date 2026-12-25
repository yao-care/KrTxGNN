---
layout: default
title: Atenolol
parent: 모델 예측만 (L5)
nav_order: 94
evidence_level: L5
indication_count: 5
monitor_inn: "ATENOLOL"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome", "chronic pulmonary heart disease"]
last_modified_at: 2026-11-24
description: "Atenolol: 예측 신규 적응증 악성 고혈압성 신장질환 (근거 수준 L5). 기존 적응증: 확인 불가 (허가 적응증 텍스트 없음, 허가 문서 링크만 제공됨)"
---

# Atenolol
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **5** 건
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

## Atenolol: 기존 적응증에서 악성 고혈압성 신장질환으로
{: .text-alpha }

## 한 문장 요약

Atenolol은 베타-1 선택적 차단제로, 한국에서 단일 성분 제제로 다수 허가되어 있습니다. 다만 이번 데이터에는 허가 적응증의 실제 텍스트가 포함되어 있지 않습니다.
TxGNN 모델은 **악성 고혈압성 신장질환(malignant hypertensive renal disease)**에 효과가 있을 수 있다고 예측하지만, 이를 직접 뒷받침하는 임상시험이나 문헌은 **0건**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 확인 불가 (허가 적응증 텍스트 없음, 허가 문서 링크만 제공됨) |
| 예측 신규 적응증 | 악성 고혈압성 신장질환 |
| TxGNN 예측 점수 | 0.9985 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Atenolol 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “TENORMIN은 막 안정화 활성이나 내인성 교감신경유사(부분 효능제) 활성이 없는 베타 1 -선택적(심장선택적) 베타-아드레날린 수용체 차단제이다. 그러나 이러한 선택적 효과는 절대적이지 않으며, 고용량에서 TENORMIN은 주로 기관지 및 혈관 근육에 위치하는 베타 2 -아드레날린 수용체를 억제한다.” 영어 원문: "TENORMIN is a beta 1 -selective (cardioselective) beta-adrenergic receptor blocking agent without membrane stabilizing or intrinsic sympathomimetic (partial agonist) activities. This preferential effect is not absolute, however, and at higher doses, TENORMIN inhibits beta 2 -adrenoreceptors, chiefly located in the bronchial and vascular musculature." ([DailyMed: Tenormin (atenolol) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6e850b1e-28a4-4ff8-8ed7-bb0b29faa28a), 버전 2025-09-18; 확인일 2026-11-19). 알려진 약리 정보에 따르면 atenolol은 베타-1 선택적 차단제로, 심박수와 심박출량을 줄이고 레닌 분비를 억제하여 혈압을 낮춥니다. 이는 고혈압성 신장질환과 생물학적으로 연관될 수 있습니다.

그러나 악성 고혈압은 정맥 투여로 빠르게 용량을 조절하는 약물로 관리하는 고혈압 응급 상황입니다. 경구 atenolol은 일반적인 선택지가 아닙니다. 현재 지지 근거는 TxGNN 점수뿐입니다.

<!-- review:begin kr-lt-20261225-atenolol-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Atenolol을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01079962](https://clinicaltrials.gov/study/NCT01079962) | An Active-controlled, Clinical Trial to Assess Central Hemodynamic Effects of Bisoprolol in Hypertensive Patients (Central Hemodynamic Assessment Meas… | Phase 4 | Completed | 209 | Severance Hosptial, 250, Seongsanno, Seodaemungu | 2009-12 – 2011-10 |
| [NCT02547597](https://clinicaltrials.gov/study/NCT02547597) | Comparison of Carvedilol and Atenolol on Anti-anginal and Metabolic Effects in Patients With Stable Angina Pectoris | Phase 4 | Completed | 99 | Gachon University Gil Medical Center | 2011-04 – 2013-08 |
| [NCT01736488](https://clinicaltrials.gov/study/NCT01736488) | Clinical Study to Evaluate the Antihypertensive Efficacy and Changes of Neurohormonal Markers of Fimasartan and Atenolol With Exaggerated Blood Pressu… | Phase 4 | Completed | 25 | Hallym University Medical Center · Gachon University Gil Hospital · Severance Hospital 외 1곳 | 2012-10 |
| [NCT01904981](https://clinicaltrials.gov/study/NCT01904981) | Comparison of Beta-blocker Versus Angiotensin Receptor Blocker for Suppression of Aneurysm Expansion in Patients With Small Abdominal Aortic Aneurysm… | Phase 4 | Completed | 19 | Severance Hospital | 2014-01 – 2017-04-18 |
| [NCT01445964](https://clinicaltrials.gov/study/NCT01445964) | Effect of SLCO2B1 Genotype and Apple Juice on Pharmacokinetics of Atenolol After Oral Administration in Healthy Male Korean | Phase 4 | Completed | 12 | Seoul National University Hospital | 2011-05 – 2011-12 |
| [NCT01715207](https://clinicaltrials.gov/study/NCT01715207) | Comparison of Aliskiren vs Negative Controls on Aortic Stiffness in Patients With MFS | Phase 3 | Completed | 30 | Samsung Medical Center | 2010-06 – 2014-12 |
| [NCT01839253](https://clinicaltrials.gov/study/NCT01839253) | The Effect of Antihypertensive Agents Concerning With Hemodynamics and Reduction of Anaesthetics in Orthognathic Surgery | N/A | Completed | 75 | Department of Anesthesiology and Pain Medicine, Yonsei University College of Medicine | 2012-08 – 2014-03 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 7건이 확인되었고 그중 7건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-atenolol-1 -->

## 한국 시판 정보

허가 적응증 텍스트는 제공되지 않았고 허가 문서 링크만 있습니다. 아래 목록은 일부이며, 허가증 건수와 상태는 빠른 개요에 있습니다.

<!-- review:begin kr-lic-20261124c-atenolol-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “아래 목록은 일부이며, 전체 허가증은 최소 20건입니다(단일 성분 20건, 복합제 0건).” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목에는 단일 성분 제제와 복합 성분 제제가 함께 있습니다. 이 자료에는 허가의 일부만 수록되어 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-atenolol-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198301004 | 현대테노레틱정 | 거의 백색에 가까운 양면이 볼록한 원형 제피정 | 현대약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198301004/EE) | 유효 |
| 199400865 | 아테노린정25밀리그램(아테놀롤)(수출용) | 등황색의 원형 필름코팅정. | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199400865/EE) | 유효 |
| 200401353 | 베테놀정(아테놀롤) | 흰색의 원형 필름코팅정 | (주)메디카코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200401353/EE) | 유효 |
| 200403255 | 케이엠에스아테놀올정50mg | 흰색의 원형 필름코팅정 | 케이엠에스제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200403255/EE) | 유효 |
| 200404611 | 아테날정(아테놀롤) | 흰색의 원형 필름코팅정 | 성원애드콕제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200404611/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-atenolol-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Atenolol의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M201140]아테놀롤 | 15 |
| 주성분 (MFDS 원문) | [M080475]아테놀올\|[M201140]아테놀롤 | 2 |
| 주성분 (MFDS 원문) | [M080475]아테놀올 | 2 |
| 주성분 (MFDS 원문) | [M040615]클로르탈리돈\|[M201140]아테놀롤 | 1 |
| 업체 | 현대약품(주) | 3 |
| 업체 | 명인제약(주) | 2 |
| 업체 | 신일제약(주) | 2 |
| 업체 | (주)메디카코리아 | 1 |
| 업체 | 케이엠에스제약(주) | 1 |
| 업체 | 그 밖에 11종 | 11 |
| 제형 구성 | 단일제 | 17 |
| 제형 구성 | 복합제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-atenolol-1 -->

## 안전성 고려사항

- **지식그래프상 금기 관계**: 지식그래프(PrimeKG)에 금기로 기록된 질환은 간부전, 천식, 제1형·제2형 당뇨병, 당뇨병성 케토산증, 방실차단, 레이노병, 아나필락시스, 통풍, 건선, 췌장염, 전신홍반루푸스, 무뇨증, 불안장애 등입니다. 이는 허가 문서 내용이 아니라 그래프 관계입니다.
- **약물 상호작용**: 조회된 상호작용은 총 100건이며, 일부는 다음과 같습니다.
  - 중등도: 에피네프린, 히드로코르티손, 히오시아민, 부프로피온, 트리암시놀론, 모르핀, 아세토헥사미드, 아트로핀, 베타메타손, 부데소니드, 칼슘염류
  - 경미: 아세틸살리실산, 수산화알루미늄, 아타풀자이트

허가사항의 경고 및 금기는 허가 문서를 직접 확인해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
악성 고혈압성 신장질환에 대한 임상시험과 문헌이 없고 모델 예측만 있어 근거 수준은 L5입니다. 악성 고혈압의 표준 치료 방식과도 맞지 않습니다.

**진행하려면 필요한 것:**
- 허가 문서(경고, 금기, 적응증)의 확인 및 분석
- 작용 기전 데이터 확보
- 악성 고혈압성 신장질환에 대한 임상 및 전임상 근거 탐색
- 투여 경로 적합성 평가

---

### 참고: 다른 예측 적응증

데이터에 포함된 다른 예측 후보도 모두 Hold 판정입니다.

- **폐질환·저산소증에 의한 폐고혈압, 원인 불명의 다인성 폐고혈압**: 직접 연구가 없습니다. 쥐 저산소 실험 결과는 서로 상충하며(PMID 8590992, 6212672), 베타차단이 우심실 기능을 해칠 위험이 있습니다.
- **Braddock 증후군**: 근거가 없고 기전적 연관성도 확인되지 않았습니다.
- **만성 폐성심**: 직접 연구가 없고 고혈압 일반 문헌이 대부분입니다. 근거 수준은 L5입니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Tenormin (atenolol) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6e850b1e-28a4-4ff8-8ed7-bb0b29faa28a) |
| 2026-11-24 | 단일·복합 표기: “아래 목록은 일부이며, 전체 허가증은 최소 20건입니다(단일 성분 20건…” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 7건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

