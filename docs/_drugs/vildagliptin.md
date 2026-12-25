---
layout: default
title: Vildagliptin
parent: 모델 예측만 (L5)
nav_order: 784
drugbank_id: DB04876
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-25
description: "Vildagliptin: 예측 신규 적응증 고전형 강직인간증후군 (Classic Stiff Person Syndrome) (근거 수준 L5). 기존 적응증: 이 약은 빌다글립틴과 메트포르민의 병용투여가 적합한 제2형 당뇨병 환자의 혈당조절을 향상사키기 위해…"
monitor_inn: "VILDAGLIPTIN"
predicted_indications: ["classic stiff person syndrome", "focal stiff limb syndrome", "thiamine-responsive dysfunction syndrome", "opsismodysplasia", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy", "pancreatic agenesis"]
---

# Vildagliptin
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

## Vildagliptin: 제2형 당뇨병에서 고전형 강직인간증후군으로
{: .text-alpha }

## 한 문장 요약

Vildagliptin은 DPP-4 억제제로, 원래 제2형 당뇨병 치료에 사용되었습니다. TxGNN 모델은 **고전형 강직인간증후군(Classic Stiff Person Syndrome)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 **임상시험은 0건**, **문헌도 0편**입니다. 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 이 약은 빌다글립틴과 메트포르민의 병용투여가 적합한 제2형 당뇨병 환자의 혈당조절을 향상사키기 위해 식사요법 및 운동용법의 보조제로 투여한다. ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202302280/EE)) |
| 예측 신규 적응증 | 고전형 강직인간증후군 (Classic Stiff Person Syndrome) |
| TxGNN 예측 점수 | 0.9988 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 정리되어 있지 않습니다. 약리 데이터에 따르면 Vildagliptin은 DPP-4(dipeptidyl peptidase 4)를 주요 표적으로 하는 억제제이며, DPP8, DPP9, TRPV4와의 상호작용도 보고되어 있습니다. DPP-4 억제는 활성 GLP-1과 GIP를 증가시켜 인슐린 분비를 개선하고 글루카곤 분비를 억제합니다.

강직인간증후군은 GAD65 항체와 관련된 자가면역성 신경계 질환입니다. DPP-4 억제제와 GABA 신경계 기능 이상 사이에는 확립된 기전적 연결고리가 없습니다. 이 점수는 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성을 반영했을 가능성이 있으며, 생물학적 근거는 아닙니다.

같은 점수(0.9988)를 받은 국소 강직사지증후군(focal stiff limb syndrome)이 함께 예측된 점도 주의할 만합니다. 이는 약물 고유의 생물학보다 질환 분류 체계의 공통 노드에서 예측이 전파되었음을 시사합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-vildagliptin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Vildagliptin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01528254](https://clinicaltrials.gov/study/NCT01528254) | VERIFY:A Study to Compare Combination Regimen With Vildagliptin & Metformin Versus Metformin in Treatment-naïve Patients With Type 2 Diabetes Mellitus | Phase 4 | Completed | 2004 | Novartis Investigative Site | 2012-03-30 – 2019-04-04 |
| [NCT01099137](https://clinicaltrials.gov/study/NCT01099137) | Effect of Vildagliptin in Type 2 Diabetes Treated With Sulphonylurea and Metformin | Phase 4 | Completed | 344 | Seoul National University Bundang Hospital | 2010-01 – 2013-05 |
| [NCT01882907](https://clinicaltrials.gov/study/NCT01882907) | Safety and Efficacy Study to Compare Vildagliptin to Pioglitazone as Adding on Metformin in Type 2 Diabetes | Phase 4 | Completed | 287 | Busan Saint Mary's Medical Center · Dong-AUniversity Medical Center · Inje University Baik Hospital 외 12곳 | 2009-12 – 2013-03 |
| [NCT00975065](https://clinicaltrials.gov/study/NCT00975065) | Galvus on Met Phase 4 Study : Study to Evaluate the Efficacy and Safety of Early Combination of Vildagliptin and Metformin in Patients With Type 2 Dia… | Phase 4 | Completed | 266 | Handok Pharmaceuticals | 2009-08 – 2012-04 |
| [NCT01339143](https://clinicaltrials.gov/study/NCT01339143) | Compare the Effect of DPP-IV Inhibitor or TZD on Glycemic Variability and Oxidative Stress in Patient With 2 Diabetes | Phase 4 | Unknown | 80 | Korea University Anam Hospital | 2010-04 – 2013-05 |
| [NCT01404676](https://clinicaltrials.gov/study/NCT01404676) | The Effect of Vildagliptin Based Treatment Versus Sulfonylurea on Glycemic Variability, Oxidative Stress, GLP-1, and Endothelial Function in Patients… | Phase 4 | Completed | 34 | Division of Endocrinology and Metabolism, Department of Internal Medicine, Samsung Medical Center, Sungkyunkwan University School of Medicine | 2010-06 – 2012-05 |
| [NCT01812122](https://clinicaltrials.gov/study/NCT01812122) | Effects of Vildagliptine and Glimepiride on Glucose Variability | Phase 4 | Completed | 16 | Seoul National University Hospital | 2013-03 – 2015-10 |
| [NCT00860288](https://clinicaltrials.gov/study/NCT00860288) | Efficacy and Long-Term Safety of Vildagliptin as Add-on Therapy to Metformin in Patients With Type 2 Diabetes | Phase 2/3 | Completed | 1988 | Eulji General Hospital · Kangbuk Samsung Medical center · Korea University Guro Hospital 외 2곳 | 2009-02 – 2011-03 |
| [NCT01233622](https://clinicaltrials.gov/study/NCT01233622) | Safety and Efficacy of Galvus as add-on Therapy to Metformin Plus Glimepiride | Phase 3 | Completed | 317 | Novartis Investigative Site · Novartis Investigative Site #1 · Novartis Investigative Site #2 외 1곳 | 2010-10 – 2011-11 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 9건이 확인되었고 그중 9건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-vildagliptin-1 -->

## 한국 시판 정보

한국의 허가 건수와 상태는 빠른 개요와 아래 표에 있으며, 아래는 주요 5건입니다. 허가 적응증은 본문이 아닌 허가 문서 링크로만 제공됩니다.

<!-- review:begin kr-lic-20261125c-vildagliptin-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “한국에서 총 20건의 허가증이 유효하며(취소 0건),” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-25 데이터) 기준으로 수정했습니다: 이 페이지의 자료는 허가의 일부만 수록하고 있어(빠른 개요에 「최소 …건」으로 표시), 본문에 쓴 건수가 전체 건수가 아닙니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-12-01 수정: 고정된 허가 건수·상태 문구를 삭제했습니다. 최신 현황은 빠른 개요와 표를 참조하십시오. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125c-vildagliptin-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200803516 | 가브스메트정50/850밀리그램 | 황색의 타원형 필름 코팅정 | 한국노바티스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200803516/EE) | 유효 |
| 201908043 | 에이브스정50밀리그램(빌다글립틴) | 흰색 내지 밝은 노란빛을 띄는 원형 정제 | 안국약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201908043/EE) | 유효 |
| 202101225 | 빌다글정50밀리그램(빌다글립틴염산염) | 흰색 내지 밝은 노란색의 원형 정제 | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202101225/EE) | 유효 |
| 202200347 | 가블리정(빌다글립틴) | 흰색 내지 밝은 노란빛을 띄는 원형정제 | 신풍제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202200347/EE) | 유효 |
| 202302280 | 다야브스메트정50/850밀리그램(빌다글립틴, 메트포르민염산염) | 노란색의 타원형 필름코팅정 | 한국휴텍스제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202302280/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-vildagliptin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Vildagliptin의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M244179]메트포르민염산염\|[M221584]빌다글립틴 | 10 |
| 주성분 (MFDS 원문) | [M221584]빌다글립틴 | 4 |
| 주성분 (MFDS 원문) | [M244179]메트포르민염산염\|[M268387]빌다글립틴염산염 | 2 |
| 주성분 (MFDS 원문) | [M268387]빌다글립틴염산염 | 1 |
| 주성분 (MFDS 원문) | [M244179]메트포르민염산염\|[M281472]빌다글립틴질산염 | 1 |
| 주성분 (MFDS 원문) | [M281472]빌다글립틴질산염 | 1 |
| 주성분 (MFDS 원문) | 그 밖에 1종 | 1 |
| 업체 | 한미약품(주) | 3 |
| 업체 | 한국휴텍스제약(주) | 2 |
| 업체 | (주)마더스제약 | 2 |
| 업체 | 대웅바이오(주) | 2 |
| 업체 | 신풍제약(주) | 2 |
| 업체 | 그 밖에 7종 | 9 |
| 제형 구성 | 복합제 | 14 |
| 제형 구성 | 단일제 | 6 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-vildagliptin-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
모델 예측 점수만 높을 뿐 임상시험과 문헌이 전혀 없고(L5), DPP-4 억제와 강직인간증후군 사이에 알려진 기전적 연결도 없습니다. 같은 점수의 인접 질환이 함께 예측된 점은 이 신호가 질환 분류 체계에서 비롯된 인공물일 가능성을 시사합니다.

**진행하려면 필요한 것:**
- 강직인간증후군에서 DPP-4 억제 또는 GLP-1 경로가 어떻게 작용하는지 보여주는 기전 연구 또는 전임상 근거
- 허가사항(경고, 금기)의 확보와 안전성 검토
- 상세한 약물 작용 기전(MOA) 데이터 보완

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | 허가 건수: “한국에서 총 20건의 허가증이 유효하며(취소 0건),” → 건수를 쓰지 않도록 수정(건수는 빠른 개요와 표) | 정정 (2026-12-01 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 9건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

