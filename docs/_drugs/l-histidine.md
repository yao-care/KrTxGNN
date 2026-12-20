---
layout: default
title: L-Histidine
parent: 모델 예측만 (L5)
nav_order: 598
evidence_level: L5
indication_count: 2
drugbank_id: DB00117
monitor_inn: "Histidine"
predicted_indications: ["gastroparesis (disease)", "sclerosing cholangitis"]
last_modified_at: 2026-12-20
description: "L-Histidine: 예측 신규 적응증 위마비 (gastroparesis (disease)) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# L-Histidine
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

## L-Histidine: 위마비 (gastroparesis (disease))
{: .text-alpha }

## 한 문장 요약

L-히스티딘은 국내에서 여러 종합 아미노산 주사제의 성분으로 허가되어 있는 아미노산입니다.
TxGNN 모델은 **위마비(gastroparesis)**에 효과가 있을 수 있다고 예측하지만, 이를 직접 뒷받침하는 임상시험은 없고 관련 문헌도 **1편**에 그칩니다. 그마저 L-히스티딘을 평가한 연구가 아니어서 근거 수준은 L5입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199203486/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197700052/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198400056/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198400178/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500114/EE);  |
| 예측 신규 적응증 | 위마비 (gastroparesis (disease)) |
| TxGNN 예측 점수 | 0.9955 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 |
| 허가증 수 | 최소 20건 (목록이 일부만 제시되었을 수 있음) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 없습니다. 이 보고서를 위해 수집된 데이터에서 L-히스티딘은 복합 아미노산 주사제의 구성 성분으로만 확인되며, 위마비와의 기전적 연결을 설명할 자료는 없습니다.

가능한 가설로는 히스티딘의 대사산물인 히스타민이 위 운동과 위산 분비에 관여한다는 점이 있습니다. 그러나 이 가설을 검증한 자료는 이번 데이터에 없습니다. 검색된 문헌 1편(PMID 42668409)은 유전성 ATTR 아밀로이드증에서 나타나는 위 아밀로이드 병리와 점막 신경 소실을 다룬 질환 병리 연구입니다. 히스티딘이나 그 유도체 중재는 평가하지 않았습니다. TxGNN 점수가 매우 높더라도 이는 모델의 예측일 뿐, 치료 효과의 근거가 아닙니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [42668409](https://pubmed.ncbi.nlm.nih.gov/42668409/) | 2026 | 전임상/임상 병리 연구 | Amyloid | ATTRv 아밀로이드증의 위 아밀로이드 병리와 점막 신경 소실을 분석했으며, 히스티딘은 평가하지 않음 |

관련 임상시험 등록은 현재 없습니다.

## 한국 시판 정보

목록에 제시된 허가는 모두 복합제 허가이며 유효 상태입니다. 단일 성분 허가는 확인되지 않았습니다. 허가 적응증 텍스트는 문서 링크로만 제공되어 요약하지 않았습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 197700052 | 바이타솔주(수출명:CHOONGWAEEVASOLINJ.) | 이 약은 폴리프로필렌제 수성 주사제 용기에 든 무색 내지 미황색의 투명한… | 제이더블유생명과학(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197700052/EE) | 유효 |
| 198400056 | 파미솔주사 | 무색 내지 미황색의 액이 무색 투명한 유리병에 든 주사제(내수용) 폴리프… | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198400056/EE) | 유효 |
| 198400178 | 푸로아민주 | 무색투명한 액이 무색투명한 바이알에 든 주사제 | 한올바이오파마(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198400178/EE) | 유효 |
| 198500114 | 후리아민8.5%주(수출명:AMINOGOLD8.5%Inj,AMIGOLD8.5%Inj.) | 다층필름플라스틱용기, 폴리프로필렌제 수성 주사제 용기에 든 무색 내지 미… | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500114/EE) | 유효 |
| 198500115 | 후리아민10%주(수출명:AMINOGOLD10%Inj.,AMIGOLD10%Inj.) | 다층필름플라스틱용기, 폴리프로필렌제 수성 주사제 용기에 든 무색 내지 미… | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500115/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
위마비에 대해 L-히스티딘을 직접 연구한 임상시험이나 문헌이 없고, TxGNN 점수 외에 기전적 근거도 확인되지 않았습니다. 따라서 현재로서는 모델 예측 수준(L5)에 머뭅니다.

**진행하려면 필요한 것:**
- L-히스티딘의 작용 기전 데이터 확보
- 허가사항(MFDS 첨부문서)의 경고 및 금기 정보 확인
- 히스티딘-히스타민 경로와 위 운동의 관련성을 검증하는 전임상 또는 임상 연구
- 위마비 환자를 대상으로 한 L-히스티딘 연구 존재 여부 재검색
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

