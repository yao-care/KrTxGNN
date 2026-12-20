---
layout: default
title: Larotrectinib Sulfate
parent: 모델 예측만 (L5)
nav_order: 616
evidence_level: L5
indication_count: 2
drugbank_id: DB14723
monitor_inn: "Larotrectinib"
predicted_indications: ["multiple endocrine neoplasia", "HER2 positive breast carcinoma"]
last_modified_at: 2026-12-20
description: "Larotrectinib Sulfate: 예측 신규 적응증 다발성 내분비 종양증 (multiple endocrine neoplasia) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Larotrectinib Sulfate
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **2** 건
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

## Larotrectinib Sulfate: 다발성 내분비 종양증 (multiple endocrine neoplasia)
{: .text-alpha }

## 한 문장 요약

라로트렉티닙 황산염은 NTRK1/2/3를 선택적으로 억제하는 TRK 억제제 계열의 약물입니다.
TxGNN 모델은 **다발성 내분비 종양증(multiple endocrine neoplasia)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 임상시험이나 문헌은 확인되지 않았습니다.
현재 간접적으로 관련된 **1건의 임상시험**과 **2편의 문헌**이 있으며, 근거 수준은 모델 예측 단계(L5)입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202003383/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202003385/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202003384/EE) |
| 예측 신규 적응증 | 다발성 내분비 종양증 (multiple endocrine neoplasia) |
| TxGNN 예측 점수 | 0.9924 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 |
| 허가증 수 | 3건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되지 않았습니다. 알려진 정보에 따르면 라로트렉티닙은 NTRK1/2/3 수용체 티로신 키나아제를 선택적으로 억제하는 약물입니다.

다발성 내분비 종양증 2형(MEN2)은 RET 유전자의 활성화 변이로 발생하며, 수질성 갑상선암과 갈색세포종을 일으킵니다. 라로트렉티닙은 RET 억제제가 아니므로 두 질환의 연결은 간접적입니다. 두 경로 모두 수용체 티로신 키나아제이며 RAS/MAPK, PI3K/AKT 같은 하위 신호전달을 공유한다는 정도입니다.

RET 억제제에 대한 내성 연구(2024)는 다른 키나아제를 통한 우회 신호가 관여할 수 있음을 시사하지만, TRK가 실제로 관여하는지는 가설 단계입니다. 라로트렉티닙은 MEN 환자에서 NTRK 융합 양성 종양이 드물게 동반된 경우에만 의미가 있을 수 있습니다. 높은 TxGNN 점수는 계산에 의한 예측이며 직접적인 임상 자료로 뒷받침되지 않습니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT02465060](https://clinicaltrials.gov/study/NCT02465060) | Phase 2 | 진행 중 (모집 종료) | 6452 | NCI-MATCH: 유전자 검사 기반으로 치료를 배정하는 고형암·림프종 대상 바스켓 시험. NTRK 융합 표적 치료군을 포함하나 MEN을 위해 설계되지 않았고, MEN 환자에서의 라로트렉티닙 결과는 확인되지 않음 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [31322645](https://pubmed.ncbi.nlm.nih.gov/31322645/) | 2019 | Review | Endocrine Reviews | 진행성 갑상선암의 키나아제 억제제 표적치료 개관 |
| [38438731](https://pubmed.ncbi.nlm.nih.gov/38438731/) | 2024 | 전임상/기전 연구 | NPJ Precision Oncology | RET 변이 수질성 갑상선암 환자에서 셀퍼카티닙 내성의 우회 기전 보고 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202003383 | 비트락비캡슐25밀리그램(라로트렉티닙황산염) | 미색 - 노란색 - 분홍색을 띤 노란색 고체가 든 “Bayer cross… | 바이엘코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202003383/EE) | 유효 |
| 202003384 | 비트락비캡슐100밀리그램(라로트렉티닙황산염) | 미색 - 노란색 - 분홍색을 띤 노란색 고체가 든 “Bayer cross… | 바이엘코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202003384/EE) | 유효 |
| 202003385 | 비트락비액(라로트렉티닙황산염) | 무색 - 노란색 또는 오렌지색 또는 빨간색 또는 갈색을 띤 이물이 없는… | 바이엘코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202003385/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 표적치료제 (TRK 억제제) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 |

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
다발성 내분비 종양증을 직접 연구한 임상시험이나 문헌이 없고, 기전적 연결도 간접적인 가설 수준입니다. 높은 TxGNN 점수만으로는 임상 개발을 정당화하기 어렵습니다.

**진행하려면 필요한 것:**
- MEN 환자에서 NTRK 융합 양성 여부를 확인한 사례 또는 코호트 자료
- 상세한 약물 작용 기전(MOA) 데이터 확보
- 국내 허가사항(경고, 금기, 상호작용)의 확인 및 안전성 검토
- MEN 관련 종양에서 TRK 억제의 타당성을 보여주는 전임상 또는 임상 근거
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

