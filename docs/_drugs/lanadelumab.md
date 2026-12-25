---
layout: default
title: Lanadelumab
parent: 모델 예측만 (L5)
nav_order: 457
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Lanadelumab"
predicted_indications: ["serpinopathy with toxic serpin polymerization", "pancreatitis", "pseudo-von Willebrand disease", "primary release disorder of platelets", "immune-mediated necrotizing myopathy", "Glanzmann thrombasthenia", "antisynthetase syndrome", "focal myositis", "Scott syndrome"]
description: "Lanadelumab: 예측 신규 적응증 Serpinopathy with toxic serpin polymerization (근거 수준 L5). 기존 적응증: 성인 및 청소년(12세 이상)에서 유전성 혈관부종 발작의 일상적인 예방"
---

# Lanadelumab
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

## Lanadelumab: Serpinopathy with toxic serpin polymerization
{: .text-alpha }

## 한 문장 요약

Lanadelumab은 혈장 칼리크레인(plasma kallikrein)을 억제하는 단클론항체로, 유전성 혈관부종(HAE) 발작 예방에 사용되어 왔습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 성인 및 청소년(12세 이상)에서 유전성 혈관부종 발작의 일상적인 예방 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202303213/EE)) |
| 예측 신규 적응증 | Serpinopathy with toxic serpin polymerization |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L5 (데이터 기준 판정, 아래 참고) |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Proceed with Guardrails |

> **근거 수준 참고:** 완료된 Phase 3 시험은 3건(NCT05460325, NCT04070326, NCT04180163)이나 모두 소규모 단일군 공개 시험입니다. 무작위 대조 시험(RCT)으로는 JAMA 2018 HELP 연구가 있어 L1로 판정되었지만, 엄밀히는 RCT 기준의 L1보다 근거 설계가 약한 부분이 있습니다.

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되지 않았습니다. 다만 알려진 정보에 따르면 Lanadelumab은 혈장 칼리크레인(KLKB1)을 표적으로 하는 완전 인간 단클론항체입니다. C1 억제제 결핍(SERPING1 변이)이 있으면 혈장 칼리크레인 활성이 조절되지 않아 브래디키닌이 과다 생성되고, 이것이 혈관부종 발작을 일으킵니다.

따라서 칼리크레인을 직접 억제하면 이 경로를 차단할 수 있어 기전상 타당합니다. 앞서 언급한 대로 이는 이미 승인된 핵심 적응증(HAE 예방)이므로 엄밀한 의미의 약물 재창출은 아닙니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT05460325](https://clinicaltrials.gov/study/NCT05460325) | Phase 3 | 완료 | 20 | 중국 HAE 환자 대상 26주 공개 시험, 안전성·약동학·효능 평가 |
| [NCT04070326](https://clinicaltrials.gov/study/NCT04070326) | Phase 3 | 완료 | 21 | SPRING 연구, 2~12세 미만 소아 HAE 안전성·약동학·발작 예방 평가 |
| [NCT04180163](https://clinicaltrials.gov/study/NCT04180163) | Phase 3 | 완료 | 12 | 일본 HAE 1·2형 환자 대상 공개 시험, 효능·안전성 평가 |
| [NCT05397431](https://clinicaltrials.gov/study/NCT05397431) | 해당 없음 | 활동 중(모집 종료) | 155 | 일본 시판 후 장기 투여 사용성적조사(관찰 연구) |
| [NCT04583007](https://clinicaltrials.gov/study/NCT04583007) | 해당 없음 | 이용 불가 | 해당 없음 | 소아 및 정상 C1-INH 비히스타민성 혈관부종 대상 확대 접근 프로그램 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [30480729](https://pubmed.ncbi.nlm.nih.gov/30480729/) | 2018 | RCT | JAMA | Lanadelumab과 위약을 비교한 HAE 발작 예방 무작위 임상시험(HELP) |
| [34287942](https://pubmed.ncbi.nlm.nih.gov/34287942/) | 2022 | 공개 연장 시험 | Allergy | HELP OLE, 12세 이상 HAE 1·2형 환자에서 장기 효과와 안전성 평가 |
| [40434599](https://pubmed.ncbi.nlm.nih.gov/40434599/) | 2025 | 네트워크 메타분석 | Drugs in R&D | garadacimab, lanadelumab, 피하 C1INH, berotralstat 등 장기 예방 치료의 비교 효능·안전성 |
| [40504359](https://pubmed.ncbi.nlm.nih.gov/40504359/) | 2025 | 4상 관찰 연구 | Advances in Therapy | EMPOWER 연구, 최대 36개월 실제 임상 효과와 안전성 |
| [40769455](https://pubmed.ncbi.nlm.nih.gov/40769455/) | 2025 | 실사용 근거 | Annals of Allergy, Asthma & Immunology | 질병 활성도별 하위군에서 HAE 조절과 삶의 질 개선 |
| [39508959](https://pubmed.ncbi.nlm.nih.gov/39508959/) | 2024 | 체계적 문헌고찰 | Clinical Reviews in Allergy & Immunology | 장기 예방 치료 중 발생하는 HAE 발작의 비율과 특성 |
| [31560114](https://pubmed.ncbi.nlm.nih.gov/31560114/) | 2019 | Review | Drugs | 12세 이상 HAE 환자의 발작 예방에서 Lanadelumab 검토 |
| [30267321](https://pubmed.ncbi.nlm.nih.gov/30267321/) | 2018 | 약물 개요 | Drugs | 완전 인간 단클론항체로 혈장 칼리크레인을 억제, 위약 대비 발작 유의하게 감소 |
| [39836016](https://pubmed.ncbi.nlm.nih.gov/39836016/) | 2025 | 간접 비교 | J Comp Eff Res | 12세 미만 소아에서 lanadelumab과 C1 억제제 간접 비교 |
| [39399485](https://pubmed.ncbi.nlm.nih.gov/39399485/) | 2024 | 증례 보고 | Frontiers in Immunology | 심혈관 위험이 높은 신장이식 HAE 환자에서의 사용 사례 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202303213 | 탁자이로프리필드시린지주300mg(라나델루맙) | 투명에서 약간 불투명의 무색에서 약간 노란 액이 무색 투명한 프리필드시린… | 한국다케다제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202303213/EE) | 유효 |
| 202101922 | 탁자이로주(라나델루맙) | 투명에서 약간 불투명의 무색에서 약간 노란 액이 무색투명한 바이알에 든… | 한국다케다제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202101922/EE) | 유효 |

<!-- licenses:end -->

두 제품 모두 한국다케다제약(주)이 보유한 허가입니다(허가 건수와 상태는 빠른 개요와 위 표 참조).

<!-- review:begin kr-lic-20261124c-lanadelumab-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “두 제품 모두 한국다케다제약(주)이 보유한 단일제 허가이며 현재 유효합니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-lanadelumab-1 -->

<!-- review:begin kr-lf-20261225-lanadelumab-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Lanadelumab의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M280202]라나델루맙 | 2 |
| 업체 | 한국다케다제약(주) | 2 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-lanadelumab-1 -->

## 안전성 고려사항

- **약물 상호작용**: 약리학 데이터상 표적인 칼리크레인 B1(KLKB1)과의 상호작용만 확인되었으며, 이는 약물의 작용 표적을 의미합니다. 병용 약물과의 임상적 상호작용 수준은 제시되지 않았습니다.

그 외 경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Proceed with Guardrails**

**사유:**
C1 억제제 결핍(HAE)에서 Lanadelumab은 RCT(HELP), 공개 연장 시험, 3건의 완료된 Phase 3 시험, 다수의 실사용 연구로 효능과 안전성이 뒷받침됩니다. 다만 이는 이미 승인된 핵심 적응증이므로 재창출이라기보다 기존 적응증의 재확인이며, 한국 허가 문구와 안전성 정보가 확인되지 않았습니다.

**진행하려면 필요한 것:**
- MFDS 허가사항 PDF에서 허가 적응증, 경고, 금기 내용 확인
- DrugBank 등에서 작용 기전(MOA) 데이터 보완
- 한국 허가 연령(예: 12세 이상 여부)과 소아 근거(SPRING 등) 간 적용 범위 확인

> **참고:** 예측 순위 2~10위(serpinopathy, 췌장염, 가성 폰빌레브란트병, 혈소판 분비 장애 등)는 임상시험과 문헌 근거가 없는 모델 예측 단계(L5)이며, 기전상 연관성도 약하거나 불분명하여 모두 보류(Hold)로 판정됩니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 단일·복합 표기: “두 제품 모두 한국다케다제약(주)이 보유한 단일제 허가이며 현재 유효합니…” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

