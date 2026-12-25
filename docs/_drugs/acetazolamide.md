---
layout: default
title: Acetazolamide
parent: 모델 예측만 (L5)
nav_order: 19
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Acetazolamide: 예측 신규 적응증 운동 유발성 악성 고열증 (exercise-induced malignant hyperthermia) (근거 수준 L5). 기존 적응증: * 다음 질환의 치료 보조 : ㆍ울혈심부전에 의한 부종 ㆍ녹내장의 완화 ㆍ뇌전증 ㆍ폐기종에서의 호흡성…"
monitor_inn: "Acetazolamide"
predicted_indications: ["exercise-induced malignant hyperthermia", "hypertrophic cardiomyopathy", "congenital myopathy with excess of thin filaments", "hypertrophic cardiomyopathy due to intensive athletic training", "distal myopathy, Tateyama type", "cirrhotic cardiomyopathy", "cardiomyopathy", "intestinal obstruction", "glycogen storage disease due to acid maltase deficiency, late-onset", "unclassified intestinal pseudoobstruction"]
---

# Acetazolamide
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

## Acetazolamide: 허가 적응증에서 운동 유발성 악성 고열증으로
{: .text-alpha }

## 한 문장 요약

Acetazolamide는 한국에서 주사제와 정제로 허가·시판 중인 탄산탈수효소 억제제 계열 약물입니다. TxGNN 모델은 **운동 유발성 악성 고열증(exercise-induced malignant hyperthermia)**에 효과가 있을 수 있다고 예측하지만, 이 적응증을 직접 지지하는 **임상시험은 0건, 문헌도 0편**입니다. 현재는 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | * 다음 질환의 치료 보조 : ㆍ울혈심부전에 의한 부종 ㆍ녹내장의 완화 ㆍ뇌전증 ㆍ폐기종에서의 호흡성 산증의 개선 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199701927/EE)) |
| 예측 신규 적응증 | 운동 유발성 악성 고열증 (exercise-induced malignant hyperthermia) |
| TxGNN 예측 점수 | 0.9995 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Acetazolamide 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “아세타졸아미드는 강력한 탄산탈수효소 억제제로서, 체액 분비의 조절(예: 일부 유형의 녹내장), 특정 경련성 질환의 치료(예: 뇌전증), 그리고 비정상적인 체액 저류의 경우(예: 심장성 부종) 이뇨 촉진에 효과적이다. 아세타졸아미드는 수은계 이뇨제가 아니다.” 영어 원문: "Acetazolamide is a potent carbonic anhydrase inhibitor, effective in the control of fluid secretion (e.g., some types of glaucoma), in the treatment of certain convulsive disorders (e.g., epilepsy), and in the promotion of diuresis in instances of abnormal fluid retention (e.g., cardiac edema). Acetazolamide is not a mercurial diuretic." ([DailyMed: acetazolamide prescribing information, Chartwell RX, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8e48a25-5f6c-4b5a-a5f2-ee87aabea33b), 버전 2026-11-10; 확인일 2026-11-19). 일반적으로 acetazolamide는 탄산탈수효소를 억제하여 산-염기 균형과 이온 이동에 영향을 주는 것으로 알려져 있습니다. 이 때문에 근육의 이온 조절에 영향을 줄 가능성을 이론적으로 생각해 볼 수 있습니다.

그러나 악성 고열증은 주로 리아노딘 수용체(ryanodine receptor)와 칼슘 조절 이상으로 발생합니다. 이번에 정리된 데이터에서는 탄산탈수효소 억제가 이 질환과 연결된다는 근거를 찾을 수 없었습니다. 따라서 이 예측은 TxGNN 모델(딥러닝)이 산출한 점수일 뿐이며, 모델이 관련 질환 사이에서 학습한 유사성을 반영할 수 있고 생물학적 근거는 아니므로, 검증된 기전적 연결고리가 아닙니다.

<!-- review:begin kr-lt-20261225-acetazolamide-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Acetazolamide을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02090738](https://clinicaltrials.gov/study/NCT02090738) | A Randomized, Open-label Study on Helicobacter Pylori Eradication With Standard Triple Regimen Plus Acetazolamide | Phase 2 | Withdrawn | 0 | severnace Hospital | 2014-03 |
| [NCT01131377](https://clinicaltrials.gov/study/NCT01131377) | Acetazolamide Facilitates Ventilator Weaning | N/A | Unknown | 150 | AMC MICU; Asan medical center | 2010-05 – 2011-05 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-acetazolamide-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199701927 | 졸라딘주사(아세타졸아미드) | 흰색의 결정성 동결 건조분말이 무색투명한 유리바이알에 든 주사제 | (주)비씨월드제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199701927/EE) | 유효 |
| 201403403 | 아세타졸정(아세타졸아미드) | 흰색의 원형 정제 | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201403403/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-acetazolamide-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Acetazolamide의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040351]아세타졸아미드 | 2 |
| 업체 | (주)비씨월드제약 | 1 |
| 업체 | 한림제약(주) | 1 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-acetazolamide-1 -->

## 안전성 고려사항

- **약물 상호작용**: 상호작용 조회 결과 총 100건이 확인되었으며, 이 중 일부를 확인했습니다.
  - **주의 필요 (Major)**: Acetylsalicylic acid(아스피린), Cisapride
  - **중등도 (Moderate)**: 당뇨병 치료제(Acarbose, Acetohexamide, Alogliptin, Canagliflozin, Dapagliflozin, Chlorpropamide, Albiglutide, Dulaglutide), 스테로이드(Dexamethasone, Betamethasone, Beclomethasone), Amphotericin B 제제, 변비약(Bisacodyl, Castor oil)
  - **경미 (Minor)**: Doxycycline
- **후보 질환별 안전 신호** (문헌 및 기전 검토 기준):
  - 장폐색 및 가성 장폐색: acetazolamide 유발 무력성 장폐색(adynamic ileus) 증례가 보고되어, 이득보다 위해 가능성이 큽니다.
  - 심근병증: 정맥 투여 후 비심인성 폐부종이 유발된 증례가 있습니다.
  - 간경변성 심근병증: 신장의 암모니아 저류가 증가하여 간성 뇌증을 유발할 수 있습니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
운동 유발성 악성 고열증에 대한 임상시험과 문헌이 없고, 탄산탈수효소 억제와 이 질환의 병태생리 사이에 기전적 연결도 확인되지 않았습니다. 근거 수준은 L5로, 점수는 높지만 모델 예측에 그칩니다.

**진행하려면 필요한 것:**
- MFDS 허가사항(경고, 금기, 허가 적응증)을 내려받아 확인
- 작용 기전(MOA) 데이터 보강 (예: DrugBank 조회)
- 악성 고열증과의 기전적 연결을 검증하는 전임상 연구 또는 문헌 검토
- 상위 후보 중 심근병증 계열은 간접적인 심부전 이뇨 근거만 있으므로, 우선순위를 재검토하고 장폐색 계열은 안전 신호 때문에 진행하지 않을 것을 권장

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: acetazolamide prescribing information, Chartwell RX, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8e48a25-5f6c-4b5a-a5f2-ee87aabea33b) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

