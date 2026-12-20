---
layout: default
title: Fludarabine Phosphate
parent: 중등도 근거 (L3-L4)
nav_order: 462
evidence_level: L3
indication_count: 10
drugbank_id: DB01073
monitor_inn: "Fludarabine"
predicted_indications: ["plasma cell myeloma", "hyperthyroidism", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome", "indolent plasma cell myeloma", "resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "brain small vessel disease 1 with or without ocular anomalies", "myelodysplastic syndrome", "unclassified myelodysplastic syndrome", "partial deletion of the long arm of chromosome 5", "diabetic nephropathy"]
last_modified_at: 2026-12-20
description: "Fludarabine Phosphate: 예측 신규 적응증 형질세포 골수종 (plasma cell myeloma) (근거 수준 L3). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Fludarabine Phosphate
{: .fs-9 }

근거 수준: **L3** | 예측 적응증: **10** 건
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

## Fludarabine Phosphate: 형질세포 골수종 (plasma cell myeloma)
{: .text-alpha }

## 한 문장 요약

플루다라빈 포스페이트는 DNA 합성을 억제하는 퓨린 뉴클레오시드 유사체 계열의 주사용 항종양제입니다.
TxGNN 모델은 **형질세포 골수종(plasma cell myeloma)**에 효과가 있을 수 있다고 예측합니다.
이 보고서에 정리된 자료에는 **33건의 임상시험**과 **20편의 문헌**이 있습니다. 다만 대부분은 플루다라빈을 조혈모세포이식 전처치 요법이나 CAR-T 림프구 제거 요법의 구성 성분으로 쓴 연구입니다. 플루다라빈 단독의 골수종 치료 효과를 직접 검증한 연구는 아닙니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200801541/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201402854/EE) |
| 예측 신규 적응증 | 형질세포 골수종 (plasma cell myeloma) |
| TxGNN 예측 점수 | 0.9982 |
| 근거 수준 | L3 |
| 한국 시판 현황 | ✓ 시판 중 |
| 허가증 수 | 2건 (단일제, 모두 유효) |
| 권장 결정 | Proceed with Guardrails |

## 이 예측이 타당한 이유는?

이 보고서에 정리된 자료에는 상세한 작용 기전 데이터가 기록되어 있지 않습니다. 일반적으로 플루다라빈은 퓨린 유사체로서 DNA 합성을 억제하며, 림프구를 강하게 감소시키는 면역 억제 효과가 있습니다.

골수종에서 플루다라빈은 단독 항골수종제가 아닙니다. 주된 역할은 두 가지입니다. 첫째, 동종 조혈모세포이식 전의 감량 강도 또는 비골수제거 전처치 요법의 구성 성분입니다. 둘째, BCMA CAR-T 세포 투여 전의 림프구 제거 요법(주로 플루다라빈/사이클로포스파미드)입니다. 즉 이식된 세포나 CAR-T 세포가 자리 잡도록 돕는 지원적 역할이며, 이 점이 모델의 높은 점수를 설명하는 맥락으로 보입니다.

따라서 이 예측은 "플루다라빈 단독으로 골수종을 치료한다"는 의미보다는 "골수종의 이식·세포치료 요법에서 핵심 구성 약물로 쓰인다"는 의미로 해석하는 것이 타당합니다.

## 임상시험 근거

골수종 환자를 직접 대상으로 한 시험을 우선하여 최대 10건을 정리했습니다.

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT00054353](https://clinicaltrials.gov/study/NCT00054353) | Phase 1/2 | 완료 | 16 | 다발골수종에서 플루다라빈·멜팔란·전신방사선 감량 강도 전처치 후 동종 이식 평가 |
| [NCT01131169](https://clinicaltrials.gov/study/NCT01131169) | Phase 2 | 완료 | 66 | 재발·고위험 다발골수종에서 부설판·멜팔란·플루다라빈 전처치 후 T세포 제거 동종 이식 및 공여자 림프구 주입 |
| [NCT00719888](https://clinicaltrials.gov/study/NCT00719888) | Phase 2 | 완료 | 135 | 골수종 포함 혈액질환에서 사이클로포스파미드/플루다라빈/전신방사선 전처치 후 제대혈 이식 |
| [NCT03602612](https://clinicaltrials.gov/study/NCT03602612) | Phase 1 | 완료 | 35 | 다발골수종에서 항BCMA CAR-T 안전성 평가 (플루다라빈은 림프구 제거 요법으로 사용된 것으로 추정) |
| [NCT03338972](https://clinicaltrials.gov/study/NCT03338972) | Phase 1 | 완료 | 28 | BCMA 양성 다발골수종에서 BCMA CAR-T 세포의 부작용과 적정 용량 평가 |
| [NCT00281879](https://clinicaltrials.gov/study/NCT00281879) | Phase 2 | 조기 종료 | 200 | 혈액악성종양에서 비혈연 공여자 조혈모세포 이식 (조기 종료로 해석에 제한) |
| [NCT05005299](https://clinicaltrials.gov/study/NCT05005299) | Phase 1 | 불명 | 18 | 베네토클락스와 플루다라빈/사이클로포스파미드 비골수제거 전처치 병용 안전성 평가 |
| [NCT00301951](https://clinicaltrials.gov/study/NCT00301951) | Phase 1 | 완료 | 7 | 감량 강도 제대혈 이식 파일럿 (실현 가능성 확인 수준) |
| [NCT00800150](https://clinicaltrials.gov/study/NCT00800150) | Phase 1 | 조기 종료 | 6 | 플루다라빈·멜팔란과 병용한 방사선 용량 증량 전처치 연구 |
| [NCT00544115](https://clinicaltrials.gov/study/NCT00544115) | Phase 2 | 진행 중 (모집 종료) | 260 | 진행성 혈액악성종양에서 비혈연 공여자 말초혈 줄기세포 이식 |

골수종에 한정된 시험은 모두 단일군 시험이며, 플루다라빈을 분리 변수로 검증한 무작위 시험은 없습니다. 규모가 작은 초기 단계 시험이 많고, 일부는 조기 종료되었습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [42144192](https://pubmed.ncbi.nlm.nih.gov/42144192/) | 2026 | 후향 연구 | Transplant Cell Ther | 재발/불응성 골수종 CAR-T에서 신장 기능 장애와 림프구 제거 요법이 결과에 미치는 영향 분석. 표준 요법은 플루다라빈/사이클로포스파미드이며, 벤다무스틴이 신장 장애 환자에서 더 안전한 대안일 수 있음 |
| [40972962](https://pubmed.ncbi.nlm.nih.gov/40972962/) | 2025 | 실사용 연구 | Transplant Cell Ther | 이데캅타진 비클루셀(BCMA CAR-T) 치료 후 플루다라빈 노출 정도가 독성과 연관됨. 약동학적 변동이 큼 |
| [39365257](https://pubmed.ncbi.nlm.nih.gov/39365257/) | 2025 | 코호트 | Blood | 실제 진료 환경의 실타카비타진 오토류셀(BCMA CAR-T) 안전성·효능. 236명이 투여받았으며 54%는 CARTITUDE-1 적격 기준을 충족하지 않음 (플루다라빈 자체를 평가한 연구는 아님) |
| [35333600](https://pubmed.ncbi.nlm.nih.gov/35333600/) | 2022 | 코호트 | J Clin Oncol | BCMA·CD19 CAR-T 병용 요법의 장기 추적 결과 |
| [38659046](https://pubmed.ncbi.nlm.nih.gov/38659046/) | 2024 | 코호트 | J Hematol Oncol | LEGEND-2 시험 5년 추적: LCAR-B38M CAR-T의 장기 관해와 생존 |
| [41019073](https://pubmed.ncbi.nlm.nih.gov/41019073/) | 2025 | 코호트 | Front Immunol | 재발/불응성 골수종 BCMA CAR-T 치료 후 단일 기관 장기 추적 결과 |
| [10553260](https://pubmed.ncbi.nlm.nih.gov/10553260/) | 1999 | 리뷰 | Hematol Oncol Clin North Am | 동종 조혈모세포이식의 이식편대악성종양 효과. 급성 골수성 백혈병과 다발골수종도 반응할 수 있음 |
| [31058154](https://pubmed.ncbi.nlm.nih.gov/31058154/) | 2019 | 리뷰 | Front Med | 혈액악성종양 영상 진단을 위한 [18F]-플루다라빈 (치료 효능 근거는 아님) |

문헌 대부분은 CAR-T 또는 이식 치료의 결과를 다룹니다. 플루다라빈의 효능을 단독으로 검증한 연구는 확인되지 않았습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200801541 | 플루다라주(플루다라빈포스페이트) | 백색의 동결건조분말이 무색투명한 바이알에 든 주사제 | (주)사노피-아벤티스코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200801541/EE) | 유효 |
| 201402854 | 삼오플루다라빈주(플루다라빈포스페이트) | 케이크로 압축된 흰색의 분말 또는 다공성의 물질 | (주)삼오제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201402854/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 약물 (퓨린 뉴클레오시드 유사체) |
| 골수억제 위험 | 고 (호중구감소증, 혈소판감소증, 빈혈 등) |
| 구토 유발성 등급 | 저 |
| 모니터링 항목 | 혈구 검사(CBC, 분류 포함), 신기능, 간기능, 신경학적 증상, 감염 징후 |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

이 항목은 약물 분류에 따른 일반적 판단입니다. 구체적인 경고 및 주의사항은 허가사항을 참조하세요.

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Proceed with Guardrails**

**사유:**
골수종 환자를 직접 대상으로 한 이식 전처치 시험과 CAR-T 림프구 제거 요법 관련 자료가 있어, 지원적 역할의 근거는 있습니다. 그러나 완료된 무작위 시험으로 플루다라빈의 기여를 분리해 확인한 근거는 없으므로 근거 수준은 L3입니다. 단독 항골수종제가 아니라 이식·세포치료 요법의 구성 성분이라는 전제로 신중히 접근해야 합니다.

**진행하려면 필요한 것:**
- 플루다라빈의 기여를 분리해 비교한 골수종 특이적 연구 (전처치 요법 간 비교 등)
- 허가사항의 경고, 금기, 신기능 저하 시 용량 조정 등 안전성 정보 확인
- 림프구 제거 요법에서 플루다라빈 노출과 독성의 관계(약동학적 변동) 검토
- 상세한 작용 기전 데이터 보충
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

