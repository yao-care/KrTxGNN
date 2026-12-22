---
layout: default
title: Cimetidine Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 252
evidence_level: L5
indication_count: 4
drugbank_id: DB00501
monitor_inn: "Cimetidine"
predicted_indications: ["peptic ulcer perforation", "duodenal obstruction", "acne (disease)", "abnormality of glucagon secretion"]
last_modified_at: 2026-12-20
description: "Cimetidine Hydrochloride: 예측 신규 적응증 소화성 궤양 천공 (peptic ulcer perforation) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Cimetidine Hydrochloride
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **4** 건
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

## Cimetidine Hydrochloride: 소화성 궤양 천공 (peptic ulcer perforation)
{: .text-alpha }

## 한 문장 요약

Cimetidine Hydrochloride는 위산 분비를 줄이는 H2 수용체 길항제입니다.
TxGNN 모델은 **소화성 궤양 천공(peptic ulcer perforation)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 임상시험은 없고 문헌 20편은 대부분 오래된 증례 보고·리뷰·후향 연구이며 일부는 시메티딘 치료 중 천공이 발생한 사례를 기술합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200521/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197800307/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200503802/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197800165/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200501464/EE);  |
| 예측 신규 적응증 | 소화성 궤양 천공 (peptic ulcer perforation) |
| TxGNN 예측 점수 | 0.9977 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 확보되어 있지 않습니다. 다만 시메티딘은 H2 수용체 길항제로서 위산 분비를 줄이는 약물로 알려져 있으며, 산 노출 감소는 궤양 진행과 합병증 위험을 낮출 수 있다는 점에서 이론적 연관성이 있습니다.

그러나 수집된 문헌은 시메티딘이 천공을 예방하거나 치료한다는 점을 보여주지 못합니다. 오히려 "Perforation on cimetidine"(1985), "Duodenal ulcer perforation whilst on cimetidine therapy"(1984)처럼 시메티딘 투여 중 천공이 발생한 사례가 보고되어 있습니다. 또한 시메티딘 도입 후 선택적 수술은 약 45% 줄었지만 천공은 약 10%만 감소했다는 연구(1982)가 있어, 효과는 제한적일 수 있습니다.

천공은 수술적 처치가 필요한 급성 응급 질환이므로, 이 연관성은 궤양 질환에서 간접적으로 추정한 것입니다. TxGNN 점수가 높더라도 이는 컴퓨터 모델의 예측일 뿐입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [7082957](https://pubmed.ncbi.nlm.nih.gov/7082957/) | 1982 | Cohort | Br J Surg | 15년간 후향 검토에서 시메티딘 도입 후 선택적 수술은 45% 감소, 천공은 10% 감소 |
| [6743974](https://pubmed.ncbi.nlm.nih.gov/6743974/) | 1984 | 미분류 | Br J Surg | 시메티딘 치료 중 천공이 발생한 9례를 추적, 결국 모두 미주신경 절단술과 배액술 필요 |
| [3967139](https://pubmed.ncbi.nlm.nih.gov/3967139/) | 1985 | Case report | Br J Surg | 시메티딘 투여 중 천공 보고 |
| [6113521](https://pubmed.ncbi.nlm.nih.gov/6113521/) | 1981 | Review | Lancet | 시메티딘과 소화성 궤양 |
| [2573146](https://pubmed.ncbi.nlm.nih.gov/2573146/) | 1989 | Review | Scand J Gastroenterol Suppl | NSAID 유발 손상에 대한 H2 길항제의 점막 보호 |
| [3800164](https://pubmed.ncbi.nlm.nih.gov/3800164/) | 1987 | 미분류 | Am Surg | 시메티딘 도입 후에도 십이지장 궤양 천공 발생률은 거의 변하지 않음 |
| [7423175](https://pubmed.ncbi.nlm.nih.gov/7423175/) | 1980 | 미분류 | Schweiz Med Wochenschr | 시메티딘 이후 수술은 감소했으나 천공·출혈·유문 폐쇄의 수술 적응은 유지 |
| [6150640](https://pubmed.ncbi.nlm.nih.gov/6150640/) | 1984 | 미분류 | Am J Med | 십이지장 궤양 입원은 감소했으나 천공 발생률은 크게 변하지 않음 |
| [3619780](https://pubmed.ncbi.nlm.nih.gov/3619780/) | 1987 | 미분류 | Aust Paediatr J | 백혈병 소아의 천공성 십이지장 궤양, 면역억제·스테로이드 시 시메티딘 예방 고려 |
| [8165479](https://pubmed.ncbi.nlm.nih.gov/8165479/) | 1994 | Case report | Surg Endosc | 위공장문합 후 거대 변연 궤양과 천공 등 합병증 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 197800055 | 에취투주(시메티딘)(수출명:CIMEMEDICOINJ.200mg,CIMETIDINEINJ.200mg) | 무색투명한 용기에 무색 또는 담황색 액이 든 주사제(수출용 : 갈색용기) | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197800055/EE) | 유효 |
| 197800085 | 국제시메티딘정 | 미청색의 필름코팅정 | 국제약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197800085/EE) | 유효 |
| 197800134 | 타가메트주사(시메티딘) | 무색투명 내지 미황색의 액체가 들어있는 유리앰플임. | (주)유한양행 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197800134/EE) | 유효 |
| 197800165 | 시그나틴정(시메티딘) | 이 약은 백색 원형의 필름코팅정이다. | 동화약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197800165/EE) | 유효 |
| 197800307 | 싸이메트정(시메티딘) | 담녹색의 필름코팅정임 | 부광약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197800307/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

위 목록은 일부이며, 전체 허가 목록은 다를 수 있습니다.

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
소화성 궤양 천공을 직접 연구한 임상시험이 없고, 문헌은 오래된 증례·리뷰·후향 연구 위주이며 시메티딘 투여 중 천공 사례도 포함되어 있어 근거 수준은 L5입니다. 천공은 수술적 치료가 필요한 급성 질환이라 약물 치료의 역할도 불분명합니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기) 확인 및 약물 작용 기전 데이터 보완
- 천공 예방 또는 수술 후 관리에서 시메티딘의 역할을 평가한 비교 연구 또는 체계적 문헌고찰
- 시메티딘 투여 중 천공 사례의 위험 요인 분석
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

