---
layout: default
title: Polmacoxib
parent: 모델 예측만 (L5)
nav_order: 610
evidence_level: L5
indication_count: 9
monitor_inn: "Polmacoxib"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "pseudoachondroplasia", "myosclerosis", "brachyolmia", "ankylosing spondylitis", "juvenile idiopathic arthritis", "rheumatoid nodulosis", "rheumatoid factor-positive polyarticular juvenile idiopathic arthritis"]
last_modified_at: 2026-11-24
description: "Polmacoxib: 예측 신규 적응증 말단중간형 이형성증, Hunter-Thompson형 (근거 수준 L5). 기존 적응증: 골관절염(퇴행관절염)의 증상이나 징후의 완화 선택성 COX-2 억제제인 이 약을 투여하는 경우, 개개…"
---

# Polmacoxib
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

## Polmacoxib: 골관절염에서 말단중간이형성증 헌터-톰슨형으로
{: .text-alpha }

## 한 문장 요약

Polmacoxib은 COX-2 억제제로, 한국에서 골관절염 치료제로 시판되고 있는 약물입니다. TxGNN 모델은 **말단중간형 이형성증(Hunter-Thompson형, acromesomelic dysplasia, Hunter-Thompson type)**에 효과가 있을 수 있다고 예측하지만, 현재 이 방향을 지지하는 **임상시험과 문헌은 0건**이며 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 골관절염(퇴행관절염)의 증상이나 징후의 완화 선택성 COX-2 억제제인 이 약을 투여하는 경우, 개개 환자의 전반적인 위험성을 평가해야한다. (사용상의 주의사항 5. 일반적 주의 참고 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201907587/EE)) |
| 예측 신규 적응증 | 말단중간형 이형성증, Hunter-Thompson형 |
| TxGNN 예측 점수 | 1.0000 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 10건 / 전체 11건) |
| 허가증 수 | 11건 (유효 10건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 없습니다. 알려진 정보에 따르면 Polmacoxib은 COX-2 억제제이며 탄산탈수효소(carbonic anhydrase)에도 결합하는 것으로 알려져 있고, 한국에서는 골관절염 치료제로 시판되고 있습니다.

Hunter-Thompson형 말단중간형 이형성증은 GDF5 유전자 변이로 BMP 신호전달과 연골 형성이 손상되는 희귀 골격 질환입니다. COX-2 억제나 탄산탈수효소 억제가 이 경로를 교정한다고 알려진 바는 없습니다. 즉, 뚜렷한 기전적 연결고리가 없습니다.

TxGNN 모델(딥러닝)의 매우 높은 점수는 모델이 관련 질환 간에 학습한 유사성을 반영할 수 있으며, 생물학적 근거는 아닙니다.

## 다른 예측 후보 참고

같은 약물에 대해 다음 후보도 예측되었으나 모두 L5(모델 예측만 존재)입니다.

| 순위 | 예측 질환 | TxGNN 점수 | 평가 |
|------|---------|-----------|------|
| 2 | 치아법랑질형성부전 동반 단척추증 증후군 | 1.0000 | 기전적 연결 없음, Hold |
| 3 | 거짓연골무형성증 | 1.0000 | 증상 완화 가능성만 이론적, Hold |
| 4 | 근경화증 | 1.0000 | 기전적 연결 없음, Hold |
| 5 | 단척추증 | 1.0000 | 증상 완화만 가능, Hold |
| 6 | 강직성 척추염 | 0.9998 | COX-2 억제제 계열의 근거가 있어 가장 타당, 연구 과제 |
| 7 | 소아 특발성 관절염 | 0.9998 | 증상 조절 근거, 소아 안전성 미확립, 연구 과제 |
| 8 | 류마티스 결절증 | 0.9998 | 연결 약함, Hold |
| 9 | 류마티스인자 양성 다관절 소아 특발성 관절염 | 0.9998 | 보조 요법 수준, 연구 과제 |

강직성 척추염은 NSAID(COX-2 선택적 억제제 포함)가 가이드라인상 1차 치료이므로 가장 생물학적으로 타당합니다. 다만 이는 계열 효과에 근거한 추정이며, 이번 데이터에는 Polmacoxib 자체의 시험이나 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-polmacoxib-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Polmacoxib을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT05370716](https://clinicaltrials.gov/study/NCT05370716) | Drug-Drug Interaction Study of "CG-651" in Healthy Volunteer | Phase 1 | Completed | 47 | Seoul National University Hospital | 2019-11-11 – 2020-05-19 |
| [NCT03775629](https://clinicaltrials.gov/study/NCT03775629) | Drug-Drug Interaction Study of "CG100650" in Healthy Volunteers | Phase 1 | Completed | 41 | Seoul National University Hospital | 2018-12-01 – 2019-04-10 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-polmacoxib-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201907587 | 아셀렉스정2밀리그램(폴마콕시브) | 파란색의 모서리가 둥근 삼각형 필름코팅정 | 씨지인바이츠주식회사 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201907587/EE) | 유효 |
| 202202394 | 아셀콕스캡슐2밀리그램(폴마콕시브) | 흰색에서 연한 노란색 가루가 든 상하부 흰색의 경질캡슐제 | (주)대웅제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202202394/EE) | 유효 |
| 202202343 | 폴시브캡슐2밀리그램(폴마콕시브) | 흰색에서 연한 노란색 가루가 든 상하부 흰색의 경질캡슐제 | (주)이든파마 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202202343/EE) | 유효 |
| 202202344 | 폴콕스캡슐2밀리그램(폴마콕시브) | 흰색에서 연한 노란색 가루가 든 상하부 흰색의 경질캡슐제 | (주)넥스팜코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202202344/EE) | 유효 |
| 201500622 | 아셀렉스캡슐2밀리그램(폴마콕시브) | 흰색에서 연한 노란색 가루가 든 상하부 흰색의 경질캡슐제 | 씨지인바이츠주식회사 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201500622/EE) | 유효 |

위 표는 허가 11건 중 5건입니다.

<!-- licenses:end -->

위에는 주요 허가 일부만 나열했습니다(유효·취소 건수는 빠른 개요 참조). 허가 적응증 본문은 이번 데이터에 포함되지 않아 구체적인 허가 효능·효과는 허가사항을 직접 확인해야 합니다.

<!-- review:begin kr-lic-20261124b-polmacoxib-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “전체 10건 중 주요 5건만 나열했으며, 10건 모두 단일 성분 제제로 유효 상태입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124b-polmacoxib-1 -->

<!-- review:begin kr-lf-20261225-polmacoxib-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Polmacoxib의 자료에는 허가 11건이 있고, 그중 10건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M260872]폴마콕시브 | 10 |
| 업체 | 씨지인바이츠주식회사 | 2 |
| 업체 | (주)대웅제약 | 1 |
| 업체 | (주)이든파마 | 1 |
| 업체 | (주)넥스팜코리아 | 1 |
| 업체 | 건일바이오팜주식회사 | 1 |
| 업체 | 그 밖에 4종 | 4 |
| 제형 구성 | 단일제 | 10 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 10건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-polmacoxib-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
Hunter-Thompson형 말단중간형 이형성증에 대해서는 임상시험도 문헌도 없고, COX-2 억제와 GDF5/BMP 경로 사이에 알려진 기전적 연결도 없습니다. 높은 TxGNN 점수는 모델 산물일 가능성이 큽니다.

**진행하려면 필요한 것:**
- 허가사항(첨부문서)의 경고, 금기 및 허가 적응증 문구 확보
- DrugBank 등에서 작용 기전(MOA) 데이터 확보
- 이 질환에 대한 전임상 또는 기전 연구 근거
- 대안으로, 계열 효과 근거가 있는 강직성 척추염에 대해 Polmacoxib 전용 임상시험 설계를 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 허가 건수와 단일·복합 표기: “전체 10건 중 주요 5건만 나열했으며, 10건 모두 단일 성분 제제로 …” → 고정된 단일·복합 표기 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 10건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

