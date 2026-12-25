---
layout: default
title: Nefopam
parent: 모델 예측만 (L5)
nav_order: 540
evidence_level: L5
indication_count: 10
monitor_inn: "Nefopam"
predicted_indications: ["craniostenosis cataract", "diabetes mellitus type 2 associated cataract", "immature cataract", "tetanic cataract", "mature cataract", "nuclear senile cataract", "cortical cataract", "senile cataract", "diabetic cataract", "lumbar spinal stenosis"]
last_modified_at: 2026-11-24
description: "Nefopam: 예측 신규 적응증 두개골 유합증 백내장 (craniostenosis cataract) (근거 수준 L5). 기존 적응증: 급성통증의 대증요법, 특히 수술 후 통증"
---

# Nefopam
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

## Nefopam: 중추성 비마약성 진통제 → 두개골 유합증 백내장 (craniostenosis cataract)
{: .text-alpha }

## 한 문장 요약

Nefopam은 세로토닌·노르에피네프린·도파민 재흡수를 억제하는 중추작용 비마약성 진통제입니다.
TxGNN 모델은 **두개골 유합증 백내장(craniostenosis cataract)**에 효과가 있을 수 있다고 예측하지만(예측 점수 0.9998), 이를 직접 뒷받침하는 임상시험이나 문헌은 **0건**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 급성통증의 대증요법, 특히 수술 후 통증 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201601070/EE)) |
| 예측 신규 적응증 | 두개골 유합증 백내장 (craniostenosis cataract) |
| TxGNN 예측 점수 | 0.9998 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 16건 / 전체 20건) |
| 허가증 수 | 20건 (유효 16건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 DrugBank에 기록되어 있지 않습니다. 알려진 정보에 따르면 Nefopam은 세로토닌·노르에피네프린·도파민 재흡수를 억제하고 전압의존성 나트륨·칼슘 채널을 조절하는 진통제입니다.

이러한 작용과 백내장 병태생리를 연결할 만한 타당한 기전은 확인되지 않았습니다. 동일한 점수(0.9998)가 여러 백내장 아형에서 반복되어 나타나므로, 질환 특이적 신호라기보다 모델 구조에서 비롯된 공통 현상일 가능성이 있습니다. 따라서 이 예측은 모델 출력일 뿐 생물학적 근거는 없는 것으로 판단합니다.

<!-- review:begin kr-lt-20261225-nefopam-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Nefopam을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01543165](https://clinicaltrials.gov/study/NCT01543165) | Efficacy of Nefopam and Morphine in Balanced Analgesia for Acute Ureteric Colic | Phase 4 | Unknown | 111 | Seoul National University Bundang Hospital | 2012-12 – 2013-12 |
| [NCT02493231](https://clinicaltrials.gov/study/NCT02493231) | Effect of Intraoperative Nefopam on Acute Pain After Remifentanil Based Anesthesia | Phase 4 | Unknown | 60 | Hallym University Kangnam Sacred Heart Hospita | 2015-03 |
| [NCT02444897](https://clinicaltrials.gov/study/NCT02444897) | The Comparison Between Epidural and Intravenous Patient-controlled Analgesia for Laparoscopic Gastrectomy | Phase 3 | Completed | 60 | Keimyung University Dongsan Medical Center | 2013-09 – 2014-12 |
| [NCT03130010](https://clinicaltrials.gov/study/NCT03130010) | The Effect of Nefopam on Catheter-related Bladder Discomfort | N/A | Completed | 110 | Seoul National Univ. Bundang Hospital | 2017-03-31 – 2017-12-31 |
| [NCT01622881](https://clinicaltrials.gov/study/NCT01622881) | Analgesic Efficacy of Nefopam in Patients Undergoing Kidney Transplantation | N/A | Completed | 98 | Department of Anesthesiology and Pain Medicine and Anesthesia and Pain Research Institute, Yonsei University College of Medicine | 2012-06 – 2013-07 |
| [NCT05861791](https://clinicaltrials.gov/study/NCT05861791) | Comparison of Patient-controlled Analgesia Regimenfor Postoperative Pain in Patients Undergoing Total Knee Arthroplasty | N/A | Completed | 98 | ChungAng University Gwangmyeong Hospital | 2023-02-07 – 2024-07-12 |
| [NCT02561468](https://clinicaltrials.gov/study/NCT02561468) | The Preemptive Analgesic Efficacy of Nefopam | N/A | Completed | 94 | Seoul National University Bundang Hospital | 2015-04 – 2016-01 |
| [NCT04450355](https://clinicaltrials.gov/study/NCT04450355) | Effects of Continuous Infusion of Intravenous Nefopam on Postoperative Pain and Opioid Consumption After VATS | N/A | Completed | 90 | Seoul National University Hospital | 2020-07-30 – 2021-11-10 |
| [NCT02949310](https://clinicaltrials.gov/study/NCT02949310) | Effectiveness of Nefopam in Breast Cancer Surgery | N/A | Unknown | 88 | Seoul National University Bundang Hospital | 2016-10 – 2018-12 |
| [NCT02577068](https://clinicaltrials.gov/study/NCT02577068) | Combination Effect of Nefopam With Propacetamol for Postoperative Pain After Thyroidectomy | N/A | Completed | 84 | Department of Anesthesiology and Pain Medicine, Yonsei University College of Medicine | 2015-11-15 – 2016-08-23 |
| [NCT02561494](https://clinicaltrials.gov/study/NCT02561494) | Postoperative Analgesic Effect of Nefopam | N/A | Completed | 78 | Seoul National University Bundang Hospital | 2015-06 – 2016-08 |
| [NCT01808014](https://clinicaltrials.gov/study/NCT01808014) | The Analgesic Effect of Nefopam on the Fentanyl Based PCA (Patient-controlled Analgesia) After Lumbar Spinal Surgery | N/A | Unknown | 54 | Severance Hospital | 2013-02 – 2014-06 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 16건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-nefopam-1 -->

## 한국 시판 정보

대부분 주사제(앰플)이며, 캡슐제도 1건 있습니다.

<!-- review:begin kr-lic-20261105-nefopam-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “한국에서는 단일 성분 허가증 18건이 모두 유효합니다. 대부분 주사제(앰플)이며, 캡슐제도 1건 있습니다.” 삭제: 허가 건수나 상태가 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 현재 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-nefopam-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201601070 | 명문네포팜염산염주 | 무색 투명한 액을 함유하는 투명한 유리 앰플 | 명문제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201601070/EE) | 유효 |
| 201707840 | 페인솔루주(네포팜염산염) | 무색, 무취의 투명한 액이 든 무색 투명한 앰플 주사제 | 유니메드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201707840/EE) | 유효 |
| 201704469 | 네포큐어주(네포팜염산염) | 무색 투명한 액을 함유하는 투명한 유리 앰플 | 한화제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201704469/EE) | 유효 |
| 201601358 | 네프콤주사액(네포팜염산염) | 무색 투명한 액을 함유하는 투명한 유리 앰플 | (주)경보제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201601358/EE) | 유효 |
| 201205549 | 올페인캡슐(네포팜염산염) | 백색 내지 미백색의 분말이 충진된 상하부 담청색의 경질캡슐 | (주)한국팜비오 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201205549/EE) | 유효 |

위 표는 허가 20건 중 5건입니다.

<!-- licenses:end -->

허가 적응증 문구는 이번 데이터에 텍스트로 포함되어 있지 않습니다.

<!-- review:begin kr-lf-20261225-nefopam-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Nefopam의 자료에는 허가 20건이 있고, 그중 16건이 유효하며 4건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M254140]네포팜염산염 | 16 |
| 업체 | (주)한국팜비오 | 4 |
| 업체 | 명문제약(주) | 1 |
| 업체 | 유니메드제약(주) | 1 |
| 업체 | 한화제약(주) | 1 |
| 업체 | (주)경보제약 | 1 |
| 업체 | 그 밖에 8종 | 8 |
| 제형 구성 | 단일제 | 16 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 16건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-nefopam-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측된 두개골 유합증 백내장에 대한 임상시험과 문헌이 없고, 기전상 연관성도 확인되지 않아 근거 수준은 L5입니다. 모델 점수만으로 진행하기는 어렵습니다.

**진행하려면 필요한 것:**
- 약물 작용 기전(MOA) 상세 데이터 확보
- 허가사항의 경고·금기·적응증 원문 확인
- 이 질환 또는 수정체 혼탁에 대한 전임상·기전 연구 근거
- 백내장 아형에서 동일 점수가 반복되는 원인 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 삭제: “한국에서는 단일 성분 허가증 18건이 모두 유효합니다” | 정정 (2026-11-24 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 16건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

