---
layout: default
title: Pretomanid
parent: 모델 예측만 (L5)
nav_order: 627
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Pretomanid: 예측 신규 적응증 칸디다증 (Candidiasis) (근거 수준 L5). 기존 적응증: ○ 유효균종 결핵균 (Mycobacterium tuberculosis) ○ 적응증 다음의 치료에 대한…"
monitor_inn: "Pretomanid"
predicted_indications: ["candidiasis", "leprosy", "coronary artery disease", "myocardial ischemia", "anomalous left coronary artery from the pulmonary artery"]
---

# Pretomanid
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

## Pretomanid: 약제내성 결핵에서 칸디다증으로
{: .text-alpha }

## 한 문장 요약

Pretomanid는 약제내성 결핵 치료에 쓰이는 니트로이미다졸계 항결핵제입니다(한국의 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조; 허가증 원문은 링크로만 제공되어 세부 적응증 문구는 확인되지 않았습니다).
TxGNN 모델은 **칸디다증(Candidiasis)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**이며 항진균 기전 근거도 없습니다.
따라서 이 예측은 모델 점수만 있는 가설 수준(L5)입니다.

<!-- review:begin kr-lic-20261201s-pretomanid-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Pretomanid는 니트로이미다졸계 항결핵제로, 한국에서 약제내성 결핵 치료에 허가된 약물입니다(허가증 원문은 링크로만 제공되어 세부 적응증 문구는 확인되지 않았습니다).” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-pretomanid-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | ○ 유효균종 결핵균 (Mycobacterium tuberculosis) ○ 적응증 다음의 치료에 대한 베다퀼린과 리네졸리드와의 병용요법 ­ 이소니아지드, 리팜피신, 플루오로퀴놀론, 2차 주사용 항균 약물에 내성이 있는 결핵균에 의한 성인의 폐결핵 ­ 표준 요법에 불내약성 또는… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202106953/EE)) |
| 예측 신규 적응증 | 칸디다증 (Candidiasis) |
| TxGNN 예측 점수 | 0.9969 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 이번 보고서에 편입되어 있지 않습니다. 알려진 정보에 따르면 Pretomanid는 니트로이미다졸 계열의 전구약물(prodrug)로, 결핵균의 Ddn 니트로환원효소에 의해 활성화되며 마이코박테리아에 특이적으로 작용합니다.

칸디다증은 진균 감염으로, Pretomanid에는 확립된 항진균 기전이 없습니다. 결핵균 특이적 활성화 경로를 고려하면 Candida와의 기전적 연결은 지지되지 않으며, 높은 예측 점수(0.9969)는 TxGNN 모델(딥러닝)이 산출한 값으로, 모델이 학습한 관련 질환 간의 유사성을 반영했을 수 있으며 생물학적 근거는 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-pretomanid-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Pretomanid을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT07209761](https://clinicaltrials.gov/study/NCT07209761) | A Study of Quabodepistat-containing Regimens for the Treatment of Drug-resistant Pulmonary Tuberculosis | Phase 3 | Recruiting | 532 | The Catholic University of Korea, Incheon St. Mary's Hospital · Pusan National University Hospital · Asan Medical Center - Pulmonology | 2025-10-16 – 2028-09-29 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-pretomanid-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202106953 | 도브프렐라정200밀리그램(프레토마니드) | 흰색 또는 약간의 미백색을 띠고 한쪽 면에 ‘M', 다른쪽 면에 ’P20… | 비아트리스코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202106953/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-pretomanid-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Pretomanid의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M281583]프레토마니드 | 1 |
| 업체 | 비아트리스코리아(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-pretomanid-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 14건이 확인되었습니다.
  - **Major(주의 필요)**: Dexamethasone, Lumacaftor, Apalutamide, Dabrafenib, Mitotane, Lorlatinib, Enzalutamide
  - **Moderate**: Empagliflozin, Sitagliptin, Somatotropin, Somatrem, Baricitinib, Clofarabine, Methotrexate

허가사항의 경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
칸디다증에 대한 임상시험과 문헌이 전무하고, Pretomanid가 마이코박테리아에 특이적인 약물이라 항진균 기전도 뒷받침되지 않습니다. 점수가 높아도 모델 예측만으로는 진행 근거가 부족합니다.

**진행하려면 필요한 것:**
- Candida 균주에 대한 시험관 내(in vitro) 항진균 감수성 데이터
- 허가사항(경고·금기)의 확인 및 정리
- 상세한 작용 기전(MOA) 데이터 확보

**참고: 다른 예측 적응증**
- 상위 10개 예측 중 근거가 가장 많은 것은 한센병(문헌 8편, L4)입니다. 그러나 이 문헌들은 모두 약제내성 결핵(BPaL/BPaLM 요법)에 관한 것으로, 한센병 자체의 치료 근거가 아닙니다.
- 그 외(관상동맥질환, 심근허혈, 구강 칸디다증, 혈소판감소증, 간질증 등)는 모델 예측만 있고 근거가 없습니다. 혈소판감소증은 병용 약물인 linezolid의 알려진 이상반응으로, 치료 대상이 아니라 안전성 고려사항에 해당합니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | „한국에서 허가된 약물“ → 표 안내 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

