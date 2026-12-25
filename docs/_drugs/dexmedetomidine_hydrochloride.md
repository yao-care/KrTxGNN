---
layout: default
title: Dexmedetomidine Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 312
evidence_level: L5
indication_count: 5
drugbank_id: DB00633
monitor_inn: "Dexmedetomidine"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "migraine disorder", "migraine with brainstem aura", "headache disorder", "trigeminal autonomic cephalalgia"]
last_modified_at: 2026-12-19
description: "Dexmedetomidine Hydrochloride: 예측 신규 적응증 신장성 항이뇨 부적절 증후군 (nephrogenic syndrome of inappropriate antidiuresis) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Dexmedetomidine Hydrochloride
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

## Dexmedetomidine Hydrochloride: 신장성 항이뇨 부적절 증후군 (nephrogenic syndrome of inappropriate antidiuresis)
{: .text-alpha }

## 한 문장 요약

Dexmedetomidine Hydrochloride는 선택적 알파-2 아드레날린 수용체 작용제 계열의 주사제입니다.
TxGNN 모델은 **신장성 항이뇨 부적절 증후군(nephrogenic syndrome of inappropriate antidiuresis)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 임상시험과 문헌은 **0건**으로 모델 예측만 존재합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201700160/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202007831/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201606708/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201606850/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202100799/EE);  |
| 예측 신규 적응증 | 신장성 항이뇨 부적절 증후군 (nephrogenic syndrome of inappropriate antidiuresis) |
| TxGNN 예측 점수 | 0.9960 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 15건 / 전체 16건) |
| 허가증 수 | 16건 (유효 15건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Dexmedetomidine Hydrochloride 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “덱스메데토미딘은 중추성 알파-2 아드레날린 수용체 작용제이다. 조현병, 조현정동장애 또는 제I형 또는 제II형 양극성 장애와 관련된 초조의 급성 치료에서 IGALMI의 작용 기전은 시냅스전 알파-2 아드레날린 수용체의 활성화에 의한 것으로 생각된다.” 영어 원문: "Dexmedetomidine is a central alpha-2 adrenergic receptor agonist. The mechanism of action of IGALMI in the acute treatment of agitation associated with schizophrenia, schizoaffective disorder, or bipolar I or II disorder is thought to be due to activation of presynaptic alpha-2 adrenergic receptors." ([DailyMed: Igalmi (dexmedetomidine) prescribing information, BioXcel Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=99476e8c-2527-4cb0-9d67-9f9cd91343c6), 버전 2026-11-13; 확인일 2026-12-19). 알려진 정보에 따르면 dexmedetomidine은 알파-2 아드레날린 수용체 작용제로, 교감신경 긴장을 낮추고 수분 조절에 영향을 줄 수 있습니다. 알파-2 작용제는 이뇨를 촉진하고 바소프레신 분비를 줄이는 것으로 보고된 바 있습니다.

그러나 이 질환은 V2 수용체(AVPR2)의 기능 획득 돌연변이로 발생하며, 바소프레신 분비보다 하류에서 작용하는 항이뇨 상태입니다. 알파-2 작용제의 작용 방향은 이 병태와 맞지 않아 타당한 기전적 연결고리를 찾기 어렵습니다. 높은 모델 점수는 네트워크상 근접성에 따른 인위적 결과일 가능성이 큽니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-dexmedetomidine_hydrochloride-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Dexmedetomidine Hydrochloride을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02475824](https://clinicaltrials.gov/study/NCT02475824) | Midazolam With Meperidine and Dexmedetomidine vs. Midazolam With Meperidine and Propofol for Sedation During ERCP | Phase 4 | Completed | 258 | Dankook University College of Medicine | 2015-05 – 2017-01-30 |
| [NCT02245256](https://clinicaltrials.gov/study/NCT02245256) | Efficacy of Low-dose Dexmedetomidine to Prevent Delirium in Liver Transplant Patients | Phase 4 | Completed | 217 | Seoul National University Hospital | 2014-09-01 – 2018-02-01 |
| [NCT03522688](https://clinicaltrials.gov/study/NCT03522688) | Impact of Dexmedetomidine on Acute Kidney Injury Following Living Donor Liver Transplantation | Phase 4 | Unknown | 214 | Asan medical center | 2017-07-11 – 2024-07-07 |
| [NCT01886079](https://clinicaltrials.gov/study/NCT01886079) | The Effects of Dexmedetomidine on Postoperative Renal Function in Valvular Heart Surgery | Phase 4 | Unknown | 200 | Department of Anesthesiology and Pain Medicine, Yonsei University College of Medicine | 2013-05 – 2015-05 |
| [NCT02208505](https://clinicaltrials.gov/study/NCT02208505) | Antitussive Effect of Single-dose Dexmedetomidine With Low-dose Remifentanil Infusion | Phase 4 | Completed | 168 | Gangnam severance hospital | 2014-02 – 2015-12 |
| [NCT03512574](https://clinicaltrials.gov/study/NCT03512574) | Combination Effects of Pregabalin and Dexmedetomidine on Postoperative Pain | Phase 4 | Completed | 150 | WonwangUH | 2018-01-02 – 2018-03-30 |
| [NCT01774305](https://clinicaltrials.gov/study/NCT01774305) | Effect of Single-dose Dexmedetomidine on Airway Reflex in Adult With Oral Intubation After Thyroidectomy | Phase 4 | Completed | 141 | Gangnam severance hospital | 2012-12 – 2013-06 |
| [NCT02522858](https://clinicaltrials.gov/study/NCT02522858) | Anticholinergic Premedication for Sedation With Dexmedetomidine During Spinal Anesthesia | Phase 4 | Completed | 120 | Inje University Seoul Paik Hospital, Seoul, Korea | 2015-08 – 2016-01 |
| [NCT05688345](https://clinicaltrials.gov/study/NCT05688345) | Comparison of Recovery Profiles Among Propofol, Remimazolam, and Dexmedetomidine After Intraoperative Sedation | Phase 4 | Completed | 120 | Asan Medical Center | 2023-02-23 – 2023-08-13 |
| [NCT01578161](https://clinicaltrials.gov/study/NCT01578161) | The Effect of Dexmedetomidine on Emergence Agitation in Children Undergoing a Surgery Under Desflurane Anesthesia | Phase 4 | Unknown | 116 | Department of Anesthesiology and Pain Medicine, SEOUL NATIONAL UNIVERSITY BUNDANG HOSPITAL | 2012-01 – 2013-04 |
| [NCT01404689](https://clinicaltrials.gov/study/NCT01404689) | Study to Determine if the Midazolam-Meperidine-Dexmedetomidine is Superior to the Midazolam-Meperidine for Sedation During ERCP | Phase 4 | Completed | 110 | Division of Gastroenterology, Department of Internal Medicine, Seoul National University Bundang Hospital | 2011-08 – 2012-03 |
| [NCT02197403](https://clinicaltrials.gov/study/NCT02197403) | Paradoxical Excitement Response During Sedation Between Dexmedetomidine and Propofol in Hazardous Alcohol Drinker | Phase 4 | Unknown | 110 | Chonnam National University Hwasun Hospital | 2013-12 – 2019-05-31 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 109건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-dexmedetomidine_hydrochloride-1 -->

## 한국 시판 정보

단일 성분 제제 허가 15건 중 유효 15건입니다. 주요 허가는 다음과 같습니다. 허가 적응증 칸에는 허가증 문서 링크만 있고 적응증 본문은 기록되어 있지 않습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201003887 | 프리세덱스주(덱스메데토미딘염산염) | 무색투명한 액이 무색투명한 유리바이알에 든 주사제 | 한국화이자제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201003887/EE) | 유효 |
| 201606213 | 한림덱스토민주(덱스메데토미딘염산염) | 무색투명한 액이 무색투명한 바이알에 든 주사제 | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201606213/EE) | 유효 |
| 201606708 | 펜믹스덱스메데토미딘염산염주 | 무색투명한 액이 무색투명한 유리바이알에 든 주사제 | (주)펜믹스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201606708/EE) | 유효 |
| 201606850 | 옴니덱스주(덱스메데토미딘염산염) | 무색투명한 액이 무색투명한 유리바이알에 든 주사제 | (주)경보제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201606850/EE) | 유효 |
| 201700160 | 팜토미딘주(덱스메데토미딘염산염) | 무색투명한 액이 무색투명한 유리바이알에 든 주사제 | (주)한국팜비오 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201700160/EE) | 유효 |

위 표는 허가 16건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-dexmedetomidine_hydrochloride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Dexmedetomidine Hydrochloride의 자료에는 허가 16건이 있고, 그중 15건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M250146]덱스메데토미딘염산염 | 15 |
| 업체 | 동국제약(주) | 4 |
| 업체 | 한국화이자제약(주) | 2 |
| 업체 | 한림제약(주) | 2 |
| 업체 | 하나제약(주) | 2 |
| 업체 | (주)한국팜비오 | 1 |
| 업체 | 그 밖에 4종 | 4 |
| 제형 구성 | 단일제 | 15 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 15건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-dexmedetomidine_hydrochloride-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
이 질환에 대한 임상시험과 문헌이 전혀 없고 모델 점수만 있습니다. 알파-2 작용제의 작용 방향이 항이뇨 병태의 원인과 맞지 않아 기전적 근거도 부족합니다.

**진행하려면 필요한 것:**
- 알파-2 작용 및 AVPR2 기능 획득 변이 사이의 기전적 연결을 보여주는 전임상 근거
- 상세한 약물 작용 기전(MOA) 데이터
- 허가사항의 경고, 금기 등 안전성 정보 확보
- 극히 드문 질환이므로 증례 수준의 근거라도 확인할 수 있는 문헌 조사

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Igalmi (dexmedetomidine) prescribing information, BioXcel Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=99476e8c-2527-4cb0-9d67-9f9cd91343c6) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 15건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

