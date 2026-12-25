---
layout: default
title: Vinblastine Sulfate
parent: 모델 예측만 (L5)
nav_order: 970
evidence_level: L5
indication_count: 10
drugbank_id: DB00570
monitor_inn: "Vinblastine"
predicted_indications: ["rhabdomyosarcoma (disease)", "botryoid-type embryonal rhabdomyosarcoma of the vagina", "parameningeal embryonal rhabdomyosarcoma", "embryonal extrahepatic bile duct rhabdomyosarcoma", "prostate embryonal rhabdomyosarcoma", "extrahepatic bile duct rhabdomyosarcoma", "liver sarcoma", "monocytic leukemia", "neuroblastoma", "ganglioneuroblastoma (disease)"]
last_modified_at: 2026-12-19
description: "Vinblastine Sulfate: 예측 신규 적응증 Rhabdomyosarcoma (disease) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Vinblastine Sulfate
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

## Vinblastine Sulfate: Rhabdomyosarcoma (disease)
{: .text-alpha }

## 한 문장 요약

Vinblastine Sulfate는 튜뷸린에 결합해 미세소관 중합을 막는 항종양제입니다.
TxGNN 모델은 **횡문근육종(rhabdomyosarcoma)**에 효과가 있을 수 있다고 예측하지만, 현재 등록된 임상시험은 없고 **7편의 문헌**(전임상 연구, 소규모 연구, 증례 보고 중심)만 이 방향을 간접적으로 지지합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199301704/EE) |
| 예측 신규 적응증 | Rhabdomyosarcoma (disease) |
| TxGNN 예측 점수 | 0.9986 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되지 않았습니다. 다만 빈블라스틴은 일반적으로 튜뷸린에 결합해 미세소관 형성을 억제하고, 빠르게 분열하는 세포를 유사분열 단계에서 멈추게 하는 약물로 알려져 있습니다.

횡문근육종은 증식이 활발한 소아 육종이어서 이런 항유사분열 기전이 적용될 수 있습니다. 전임상 연구(PMID 26024389)에서는 PLK1 억제제와 미세소관 불안정화 약물을 함께 쓰면 횡문근육종 모델에서 합성 치사 효과가 나타났습니다. 또한 횡문근육종 이종이식 모델에서 빈카 알칼로이드의 치료 선택성을 검토한 연구(PMID 3329524)도 있습니다.

다만 이 모델 점수는 예측일 뿐입니다. 근거로 제시된 문헌은 여러 약물을 병용한 요법이나 증례 보고여서, 빈블라스틴 단독의 기여도를 분리해 판단하기 어렵습니다. 횡문근육종 자체를 직접 연구한 임상시험은 이번 자료에 없으므로 근거 수준은 L5로 판정했습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [22156656](https://pubmed.ncbi.nlm.nih.gov/22156656/) | 2011 | 소규모 시험 (병용 메트로놈 요법) | Oncotarget | 소아 메트로놈 4제 요법의 예비 연구. 빈블라스틴만의 효과는 분리 불가 |
| [41216926](https://pubmed.ncbi.nlm.nih.gov/41216926/) | 2026 | 코호트 | Pediatric Blood & Cancer | 횡문근육종이 아닌 연조직 육종 소아·청소년의 CWS-96/CWS-2002P 시험 결과 (간접 근거) |
| [26024389](https://pubmed.ncbi.nlm.nih.gov/26024389/) | 2015 | 전임상 | Cell Death & Differentiation | PLK1 억제제와 미세소관 불안정화 약물의 합성 치사를 횡문근육종 모델에서 확인 |
| [3329524](https://pubmed.ncbi.nlm.nih.gov/3329524/) | 1987 | 전임상/기전 | Anti-Cancer Drug Design | 마우스 이종이식 횡문근육종 모델에서 빈카 알칼로이드의 치료 선택성 검토 |
| [38050209](https://pubmed.ncbi.nlm.nih.gov/38050209/) | 2023 | 증례 보고 및 고찰 | Medicine | 성인 회음부 횡문근육종에서 니볼루맙, 다카르바진, 시스플라틴, 빈블라스틴 투여 후 부분 반응 |
| [2451411](https://pubmed.ncbi.nlm.nih.gov/2451411/) | 1987 | 증례 보고 및 고찰 | Hinyokika Kiyo | 불응성 전립선 횡문근육종에서 시스플라틴, 빈블라스틴, 페플로마이신 병용 후 종괴 감소 |
| [14328283](https://pubmed.ncbi.nlm.nih.gov/14328283/) | 1965 | 리뷰 | Br J Clin Pract | 소아 종양 화학요법 개관 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199301704 | 벨바스틴주(빈블라스틴황산염) | (내수용) 흰색의 동결건조 분말이 든 바이알과 투명한 용액이 든 바이알… | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199301704/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 약물 (빈카 알칼로이드 계열, 미세소관 억제) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요 (일반적으로 CBC, 간기능 확인) |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

<!-- review:begin kr-lf-20261225-vinblastine_sulfate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Vinblastine Sulfate의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M223066]빈블라스틴황산염 | 1 |
| 업체 | 한국유나이티드제약(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-vinblastine_sulfate-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
횡문근육종을 직접 대상으로 한 임상시험이 없고, 문헌은 병용요법 연구, 증례 보고, 전임상 연구에 한정됩니다. 점수는 매우 높지만 예측일 뿐이며 빈블라스틴 단독 효과를 입증할 근거가 부족합니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기, 용법)을 확보해 안전성 검토 수행
- DrugBank 등에서 상세 작용 기전 데이터 확보
- 횡문근육종에서 빈블라스틴의 기여도를 분리해 평가할 수 있는 임상 자료 확인 (병용요법 연구의 하위 분석 포함)
- 소아 환자 대상 용량 및 안전성 계획 수립

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

