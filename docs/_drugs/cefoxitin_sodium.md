---
layout: default
title: Cefoxitin Sodium
parent: 모델 예측만 (L5)
nav_order: 207
evidence_level: L5
indication_count: 8
drugbank_id: DB01331
monitor_inn: "Cefoxitin"
predicted_indications: ["infectious otitis media", "chronic otitis media", "suppurative otitis media", "middle ear disease", "Ureaplasma urethritis", "toxocariasis", "otosalpingitis", "non-suppurative otitis media"]
last_modified_at: 2026-12-19
description: "Cefoxitin Sodium: 예측 신규 적응증 감염성 중이염 (infectious otitis media) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Cefoxitin Sodium
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **8** 건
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

## Cefoxitin Sodium: 감염성 중이염 (infectious otitis media)
{: .text-alpha }

## 한 문장 요약

Cefoxitin Sodium은 세균 세포벽 합성을 억제하는 세팜마이신계 베타락탐 항생제입니다.
TxGNN 모델은 **감염성 중이염(infectious otitis media)**에 효과가 있을 수 있다고 예측하지만(점수 0.9930), 이 질환을 직접 연구한 임상시험이나 문헌은 확인되지 않아 근거 수준은 **L5(모델 예측 단계)**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200909490/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198000067/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201111539/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199601457/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199201614/EE);  |
| 예측 신규 적응증 | 감염성 중이염 (infectious otitis media) |
| TxGNN 예측 점수 | 0.9930 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 7건 / 전체 7건) |
| 허가증 수 | 7건 (유효 7건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되지 않았습니다. 알려진 정보에 따르면 Cefoxitin은 세팜마이신계 베타락탐 항생제로, 세균 세포벽 합성을 억제하며 여러 베타락타마제에 안정적입니다. 따라서 혐기성균이나 베타락타마제 생성 균주 등 일부 중이염 원인균에는 활성을 보일 가능성이 있습니다.

다만 이 가능성은 이론적 추정에 그칩니다. Cefoxitin은 MRSA에 활성이 없으며, 연결된 유일한 문헌은 MRSA의 역학과 항생제 내성을 다룬 종설로, 중이염에 대한 직접적인 임상 근거를 제공하지 않습니다. 높은 TxGNN 점수는 모델 예측일 뿐 효능을 입증하지 않습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [33061472](https://pubmed.ncbi.nlm.nih.gov/33061472/) | 2020 | Review | Infection and Drug Resistance | MRSA의 역학, 병독성, 항생제 내성을 다룬 종설로, 중이염은 MRSA 유발 질환의 하나로만 언급됨. Cefoxitin의 중이염 치료 효과에 대한 직접 근거는 없음 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198000067 | 파세틴주(세폭시틴나트륨) | 백색-엷은 황백색의 분말이 충진된 바이알제. | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198000067/EE) | 유효 |
| 199201614 | 한국유나이티드세폭시틴나트륨주(수출용) | 백색-엷은 황백색의 입자 또는 분말이 든 무색투명한 바이알 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199201614/EE) | 유효 |
| 199601457 | 제이틴주(세폭시틴나트륨) | 흰색 내지 엷은 황백색 분말이 들어있는 무색 투명한 바이알 | 삼진제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199601457/EE) | 유효 |
| 200501510 | 유니온세폭시틴주1g(세폭시틴나트륨) | 흰색 내지 엷은 황백색 분말이 들어있는 무색 투명한 바이알 | 한국유니온제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200501510/EE) | 유효 |
| 200909490 | 세포틴주(세폭시틴나트륨)(수출용) | 백색 내지 엷은 황백색 분말이 들어있는 무색 투명한 바이알 | 한국코러스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200909490/EE) | 유효 |

위 표는 허가 7건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
감염성 중이염에 대해 직접 연구한 임상시험과 문헌이 없고, 근거는 모델 예측뿐입니다. 연결된 문헌도 MRSA 종설이어서 이 적응증을 지지하지 못합니다.

**진행하려면 필요한 것:**
- 중이염 환자에서 Cefoxitin의 효능을 평가한 임상 연구 또는 후향 자료
- 허가사항의 경고, 금기 등 안전성 정보 확보
- 작용 기전 자료 보완 (DrugBank 등)
- 주요 중이염 원인균에 대한 Cefoxitin 감수성 자료 (Pseudomonas 및 AmpC 생성균의 내성 가능성 포함)
- 주사제 단독 제형이 중이염의 일반적인 치료 경로에 적합한지 검토
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

