---
layout: default
title: Entacapone
parent: 모델 예측만 (L5)
nav_order: 310
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Entacapone: 예측 신규 적응증 PLA2G6 관련 신경변성 (PLA2G6-associated neurodegeneration) (근거 수준 L5). 기존 적응증: 레보도파/도파탈탄산효소(Dopadecarboxylase ; DDC) 억제제 표준치료제로 개선되지 않는…"
monitor_inn: "ENTACAPONE"
predicted_indications: ["PLA2G6-associated neurodegeneration", "Rasmussen subacute encephalitis", "myelitis", "paralysis agitans, juvenile, of Hunt", "transaldolase deficiency", "lethal infantile mitochondrial myopathy", "Lewy body dementia", "fructose-1,6-bisphosphatase deficiency", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "progressive supranuclear palsy-corticobasal syndrome"]
---

# Entacapone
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

## Entacapone: 파킨슨병에서 PLA2G6 관련 신경변성으로
{: .text-alpha }

## 한 문장 요약

Entacapone은 COMT 억제제로, 한국에서 levodopa/carbidopa의 보조 요법(파킨슨병)으로 허가되어 사용되는 약물입니다.
TxGNN 모델은 **PLA2G6 관련 신경변성(PLA2G6-associated neurodegeneration)**에 효과가 있을 수 있다고 예측하지만(점수 0.9976), 이 질환에 대한 **임상시험과 문헌은 0건**으로 모델 예측만 존재합니다.
상위 10개 예측 중 임상시험이나 문헌이 연결된 것은 Lewy소체 치매와 진행성 핵상마비-피질기저핵증후군 두 건뿐이며, 그마저도 간접적인 근거입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 레보도파/도파탈탄산효소(Dopadecarboxylase ; DDC) 억제제 표준치료제로 개선되지 않는 파킨슨씨병 환자의 운동 동요 증상(end-of-dose motor fluctuations)의 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200410072/EE)) |
| 예측 신규 적응증 | PLA2G6 관련 신경변성 (PLA2G6-associated neurodegeneration) |
| TxGNN 예측 점수 | 0.9976 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Entacapone 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “엔타카폰은 COMT의 선택적이고 가역적인 억제제이다. 포유류에서 COMT는 여러 장기에 분포하며, 간과 신장에서 활성이 가장 높다. COMT는 또한 심장, 폐, 평활근 및 골격근, 장관, 생식기관, 여러 분비샘, 지방조직, 피부, 혈액세포 및 신경조직, 특히 신경교세포에도 존재한다.” 영어 원문: "Entacapone is a selective and reversible inhibitor of COMT. In mammals, COMT is distributed throughout various organs with the highest activities in the liver and kidney. COMT also occurs in the heart, lung, smooth and skeletal muscles, intestinal tract, reproductive organs, various glands, adipose tissue, skin, blood cells, and neuronal tissues, especially in glial cells." ([DailyMed: entacapone prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee02a04a-4b42-4cfa-8d9d-b1459c0ee9fd), 버전 2026-02-16; 확인일 2026-11-19). 알려진 정보에 따르면 entacapone은 COMT(카테콜-O-메틸전이효소) 억제제로, levodopa의 말초 분해를 줄여 반감기를 늘리는 보조제입니다. 이 약은 단독 질환 치료제가 아니라 도파민 보충 요법을 보조하는 증상 완화 약물입니다.

PLA2G6 관련 신경변성(PLAN)에는 근긴장이상-파킨슨증 표현형이 포함되어 도파민계 관여가 있으므로, levodopa 보조제가 증상 완화에 도움이 될 가능성은 이론적으로 있습니다. 그러나 이 질환의 근본 기전은 인지질 대사와 미토콘드리아/막 기능 이상이며, entacapone은 이를 해결하지 못합니다. 이를 뒷받침하는 시험이나 문헌도 없습니다.

## 임상시험 근거

현재 PLA2G6 관련 신경변성에 대한 관련 임상시험 등록이 없습니다.

참고로 다른 상위 예측 질환에 연결된 시험은 다음과 같으며, 모두 entacapone의 효능을 평가하는 시험이 아닙니다.

| 시험 번호 | 연결 질환 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|---------|------|------|----------|---------|
| [NCT04246437](https://clinicaltrials.gov/study/NCT04246437) | Lewy소체 치매 | Phase 1 | 모집 중 | 40 | 자율신경부전 환자 대상 [18F]F-DOPA PET 영상 연구. 진단 영상 보조 목적으로 추정되며 치료 효능 근거 없음 |
| [NCT02994719](https://clinicaltrials.gov/study/NCT02994719) | 진행성 핵상마비-피질기저핵증후군 | 해당 없음 | 활성, 모집 종료 | 120 | 신경질환 환자의 보행 패턴 분석(비중재 연구). entacapone 평가 아님 |

## 문헌 근거

PLA2G6 관련 신경변성에 대한 관련 문헌이 없습니다.

참고로 Lewy소체 치매에 연결된 문헌은 다음과 같습니다(전임상 수준).

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [39259788](https://pubmed.ncbi.nlm.nih.gov/39259788/) | 2024 | 전임상 (iPSC 유래 오가노이드) | Science Advances | SNCA 삼중복제 환자 유래 피질 오가노이드로 Lewy소체병을 모델링하고 치료 후보 약물을 탐색 |
| [23913715](https://pubmed.ncbi.nlm.nih.gov/23913715/) | 2013 | 시험관 내 연구 | J Neurosci Res | 항파킨슨 약물이 β-아밀로이드 및 α-시누클레인 올리고머 형성에 미치는 영향 평가 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199906916 | 콤탄정200밀리그램(엔타카폰) | 갈색을 띤 오렌지색의 타원형 필름코팅정 | 알보젠코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199906916/EE) | 유효 |
| 201206385 | 명인엔타카폰정200밀리그램 | 연한 갈색의 타원형 필름코팅정제 | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201206385/EE) | 유효 |
| 200410072 | 스타레보필름코팅정100/25/200밀리그램 | 적갈색의 타원형 필름코팅정 | 알보젠코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200410072/EE) | 유효 |
| 200410073 | 스타레보필름코팅정150/37.5/200밀리그램 | 적갈색의 달걀형 필름코팅정 | 알보젠코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200410073/EE) | 유효 |
| 200805910 | 스타레보필름코팅정200/50/200밀리그램 | 진한 적갈색의 타원형 필름코팅정 | 알보젠코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200805910/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

이 밖에 스타레보 50/12.5/200, 75/18.75/200, 125/31.25/200 용량 제품과 레보도파·카르비도파·엔타카폰 복합제(트리레보정, 트리도파정)도 허가 자료에 있습니다. 허가 건수는 빠른 개요와 위 표에 있습니다. 스타레보는 entacapone, levodopa, carbidopa 3성분 제제로 보이나, 허가 데이터상 단일 성분으로 분류되어 있습니다.

<!-- review:begin kr-lic-20261124b-entacapone-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “이 밖에 스타레보 50/12.5/200, 75/18.75/200, 125/31.25/200 용량 제품이 있어 총 8건이 유효합니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 허가 건수가 자료와 맞지 않아, 건수를 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-12-01 수정: 고정된 허가 건수·상태 문구를 삭제했습니다. 최신 현황은 빠른 개요와 표를 참조하십시오. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124b-entacapone-1 -->

<!-- review:begin kr-lf-20261225-entacapone-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Entacapone의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040122]레보도파\|[M256275]카르비도파수화물\|[M088786]엔타카폰 | 18 |
| 주성분 (MFDS 원문) | [M088786]엔타카폰 | 2 |
| 업체 | 알보젠코리아(주) | 7 |
| 업체 | 명인제약(주) | 7 |
| 업체 | 제일약품(주) | 6 |
| 제형 구성 | 복합제 | 18 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-entacapone-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 82건이 확인되었으며, 이 중 중등도로 분류된 주요 항목은 epinephrine(전신/안과/외용), morphine(일반/리포좀), dronabinol, opium, nabilone, metoclopramide, iron입니다. pantoprazole, metformin, simvastatin 등은 등급이 미상입니다.
- **지식그래프상 금기 질환(허가 문서가 아닌 모델 지식그래프 기준)**: 기립성 저혈압, 약물유발 운동이상증, 간질, 신장 질환, 간 질환, 정신병적 장애, 당뇨병, 심근경색, 폐쇄각 녹내장 등 다수가 보고되었습니다. 허가사항으로 확인이 필요합니다.

허가사항의 경고 및 금기 정보는 이번에 확보하지 못했으므로 허가 문서를 직접 확인해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
PLA2G6 관련 신경변성에 대해서는 임상시험과 문헌이 없고 TxGNN 예측 점수만 있어(L5), 기전상으로도 근본 병태를 다루지 못합니다. 또한 허가사항의 경고·금기 정보를 확보하지 못해 안전성 검토를 시작할 수 없습니다.

**진행하려면 필요한 것:**
- 한국 허가사항(경고, 금기, 적응증 본문) 확보 및 분석
- entacapone의 상세 작용 기전(MOA) 데이터 확보
- PLAN 환자에서 도파민 반응성에 대한 증례나 관찰 연구 문헌 조사
- 유전적 아형 구분을 전제로 한 적응증 확장 질문으로 재설정(예: 청소년 파킨슨증)
- 상위 예측 중 파킨슨증 표현형 질환(청소년 파킨슨증, Lewy소체 치매, PSP-CBS)을 별도 연구 질문으로 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: entacapone prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee02a04a-4b42-4cfa-8d9d-b1459c0ee9fd) |
| 2026-12-01 | 허가 건수: “이 밖에 스타레보 50/12.5/200, 75/18.75/200, 125/31.25/2…” → 자료 기준으로 수정(건수는 빠른 개요와 표) | 정정 (2026-12-01 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

