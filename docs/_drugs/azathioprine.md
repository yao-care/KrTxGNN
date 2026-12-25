---
layout: default
title: Azathioprine
parent: 모델 예측만 (L5)
nav_order: 112
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Azathioprine: 예측 신규 적응증 콜로보마성 소안구증-근위지단 이형성증 증후군 (colobomatous microphthalmia-rhizomelic dysp… (근거 수준 L5). 기존 적응증: 신장이식 후 거부반응억제, 자가 면역 질환"
monitor_inn: "AZATHIOPRINE"
predicted_indications: ["colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome", "WHIM syndrome", "granulomatous disease, chronic, autosomal recessive, 5", "osteoarthritis", "granulomatous disease with defect in neutrophil chemotaxis", "acromesomelic dysplasia, Hunter-Thompson type"]
---

# Azathioprine
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **7** 건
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

## Azathioprine: 기존 면역억제 적응증에서 콜로보마성 소안구증-근위지단 이형성증 증후군으로
{: .text-alpha }

## 한 문장 요약

Azathioprine은 퓨린 계열 항대사 면역억제제입니다. TxGNN 모델은 희귀 발생 이상 질환인 **콜로보마성 소안구증-근위지단 이형성증 증후군(colobomatous microphthalmia-rhizomelic dysplasia syndrome)**에 효과가 있을 것으로 예측했고 점수는 매우 높았습니다. 그러나 이를 지지하는 **임상시험은 0건, 문헌도 0편**이라 이 점수는 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성을 반영한 것일 수 있으며, 생물학적 근거는 아닙니다.

<!-- review:begin kr-lic-20261031-azathioprine-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “Azathioprine은 퓨린 계열 항대사 면역억제제로, 한국에서는 시판되지 않습니다.” 삭제: 허가가 취소되었거나 허가·시판되지 않는다고 했으나, 성분 기준으로 다시 맞춘 2026-10-31 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 현재 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261031-azathioprine-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 신장이식 후 거부반응억제, 자가 면역 질환 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201708459/EE)) |
| 예측 신규 적응증 | 콜로보마성 소안구증-근위지단 이형성증 증후군 (colobomatous microphthalmia-rhizomelic dysplasia syndrome) |
| TxGNN 예측 점수 | 1.0000 (전체 순위 61위) |
| 근거 수준 | L5 (모델 예측만 있음) |
| 한국 시판 현황 | 시판 중 (유효 허가 11건 / 전체 13건) |
| 허가증 수 | 13건 (유효 11건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Azathioprine의 작용 기전(비공식 번역): “아미도포스포리보실전달효소 억제제; DNA 억제제”. 영어 원문: "Amidophosphoribosyltransferase inhibitor; DNA inhibitor" ([ChEMBL CHEMBL1542 (azathioprine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1542), CC BY-SA 3.0; 확인일 2026-11-19). Azathioprine은 일반적으로 6-mercaptopurine으로 전환되어 퓨린 합성과 림프구 증식을 억제하는 면역억제제로 알려져 있으며, 이는 면역 매개 염증 질환에서 효과를 내는 기전입니다.

이번 예측 질환은 안구와 골격의 발생 이상을 보이는 희귀 증후군입니다. 면역억제나 항대사 작용이 구조적 발달 장애를 교정할 근거는 확인되지 않았습니다. 기존 적응증과의 연관성도, 기전상 적용 가능한 이유도 찾을 수 없습니다. 따라서 매우 높은 TxGNN 점수는 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성을 반영한 것일 수 있으며, 생물학적 근거는 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-azathioprine-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Azathioprine을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02579733](https://clinicaltrials.gov/study/NCT02579733) | Azathioprine Based on Endoscopy After Clinical Remission in Moderate to Severe Ulcerative Colitis | Phase 4 | Terminated | 16 | Kyungpook National University Hospital | 2016-02-01 – 2018-12-01 |
| [NCT04660539](https://clinicaltrials.gov/study/NCT04660539) | A Study to Evaluate the Safety and Efficacy of Satralizumab in Participants With Neuromyelitis Optica Spectrum Disorder (NMOSD) | Phase 3 | Completed | 119 | Korea University Anam Hospital · Asan Medical Center - PPDS | 2021-03-02 – 2024-05-28 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-azathioprine-1 -->

## 한국 시판 정보

주요 허가는 아래와 같습니다(허가 건수와 상태는 빠른 개요 참조). 허가 적응증 본문은 링크로만 제공되어 요약하지 못했고, 허가증 원문 확인이 필요합니다.

<!-- review:begin kr-lic-20261124b-azathioprine-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “총 11건 중 주요 허가 5건입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 허가 건수가 자료와 맞지 않아, 건수를 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124b-azathioprine-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201708459 | 아자프린정25밀리그램(아자티오프린) | 연한 노란색의 원형정제 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201708459/EE) | 유효 |
| 202100575 | 이무테라정(아자티오프린) | 담황색 원형 정제 | (주)셀트리온제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202100575/EE) | 유효 |
| 201707631 | 아자비오정50밀리그램(아자티오프린) | 연한 황색의 원형 필름코팅정 | (주)한국팜비오 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201707631/EE) | 유효 |
| 199203272 | 이뮤란정(아자티오프린) | 황색의 원형필름코팅정 | 삼일제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199203272/EE) | 유효 |
| 201702557 | 테바아자티오프린정 | 이 약은 노란색의 양면이 볼록한 원형의 정제이다. | (주)한독테바 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201702557/EE) | 유효 |

위 표는 허가 13건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-azathioprine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Azathioprine의 자료에는 허가 13건이 있고, 그중 11건이 유효하며 2건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M223108]아자티오프린 | 11 |
| 업체 | 한국유나이티드제약(주) | 4 |
| 업체 | (주)한국팜비오 | 3 |
| 업체 | (주)셀트리온제약 | 2 |
| 업체 | 삼일제약(주) | 1 |
| 업체 | (주)한독테바 | 1 |
| 제형 구성 | 단일제 | 11 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 11건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-azathioprine-1 -->

## 안전성 고려사항

허가사항의 경고 및 금기 정보는 확인되지 않았으므로 허가사항을 참조하세요. 아래는 지식그래프와 약물 상호작용 데이터베이스에서 확인된 참고 정보입니다.

- **지식그래프상 금기 관련 질환** (라벨 문구가 아닌 그래프 연결 정보): 췌장염, 혈소판감소증, 진균 감염, 피부사상균증, 빈혈(거대적혈구성 빈혈 포함), 신기능 장애, 감염성 질환, 림프종(원발성 중추신경계 림프종, 림프육종, 간비장 T세포 림프종 포함), 간정맥 혈전증, 버드-키아리 증후군
- **약물 상호작용**: 조회된 100건 중 표시된 20건에서 다음이 확인되었습니다.
  - 중등도: mesalazine, balsalazide, olsalazine, sulfasalazine
  - 경미: 아연 제제(zinc acetate, zinc gluconate, zinc sulfate)
  - 나머지는 등급 미상

## 결론 및 다음 단계

**결정: Hold**

**사유:**
임상시험과 문헌이 전혀 없고(L5), 면역억제·항대사 작용이 이 발생 이상 질환에 작용할 기전적 근거도 없습니다. 점수는 매우 높지만 실제 근거가 없어 개발을 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 이 질환과 azathioprine 사이의 생물학적 연결 고리를 보여주는 전임상 또는 기전 연구
- 상세한 약물 작용 기전(MOA) 데이터와 허가증 본문에 기재된 적응증, 경고, 금기 정보 확보

**참고:** 같은 데이터에서 염증성 장질환(IBD)과 궤양성 대장염은 근거 수준 L1이며 "Proceed with Guardrails" 판정을 받았습니다. 다만 이는 이미 확립된 임상 사용에 가까워 신규 재창출 후보라기보다 근거가 충분한 기존 용도로 보아야 합니다. 이 두 질환을 우선 검토 대상으로 삼는 것이 합리적입니다. 이 경우 TPMT/NUDT15 유전자형 검사, 혈구 및 간효소 모니터링, 악성종양·감염 위험 관리가 필요합니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 삭제: “면역억제제로, 한국에서는 시판되지 않습니다” | 정정 (2026-11-24 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL1542 (azathioprine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1542) |
| 2026-11-24 | 허가 건수: “총 11건 중 주요 허가 5건입니다.” → 자료 기준으로 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 11건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

