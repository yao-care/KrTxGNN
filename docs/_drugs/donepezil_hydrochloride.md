---
layout: default
title: Donepezil Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 368
evidence_level: L5
indication_count: 8
drugbank_id: DB00843
monitor_inn: "Donepezil"
predicted_indications: ["psychogenic movement disorders", "chronic tic disorder", "primary orthostatic tremor", "benign shuddering attacks", "extrapyramidal and movement disease", "tremor-nystagmus-duodenal ulcer syndrome", "benign paroxysmal tonic upgaze of childhood with ataxia", "lingual-facial-buccal dyskinesia"]
last_modified_at: 2026-12-20
description: "Donepezil Hydrochloride: 예측 신규 적응증 심인성 운동장애 (psychogenic movement disorders) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Donepezil Hydrochloride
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

## Donepezil Hydrochloride: 심인성 운동장애 (psychogenic movement disorders)
{: .text-alpha }

## 한 문장 요약

Donepezil Hydrochloride는 콜린에스테라제 억제제 계열 약물로, 한국에서 단일제 형태로 널리 시판되고 있습니다.
TxGNN 모델은 **심인성 운동장애(psychogenic movement disorders)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 연구한 임상시험은 없습니다.
확인된 문헌 2편은 모두 donepezil이 운동 이상(Pisa 증후군, 경부 근긴장이상)을 **유발**한 증례 보고여서, 치료 효과보다 위험 신호를 시사합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201405368/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200708819/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201307375/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200709319/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200802980/EE);  |
| 예측 신규 적응증 | 심인성 운동장애 (psychogenic movement disorders) |
| TxGNN 예측 점수 | 0.9923 |
| 근거 수준 | L5 |
| 한국 시판 현황 | ✓ 시판 중 |
| 허가증 수 | 최소 20건 (목록은 일부일 수 있음) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Donepezil Hydrochloride 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “알츠하이머병의 인지 징후 및 증상의 병인에 관한 현재의 이론들은 그중 일부를 콜린성 신경전달의 결핍에 기인하는 것으로 본다. 도네페질 염산염은 콜린성 기능을 강화함으로써 치료 효과를 발휘하는 것으로 추정된다.” 영어 원문: "Current theories on the pathogenesis of the cognitive signs and symptoms of Alzheimer's disease attribute some of them to a deficiency of cholinergic neurotransmission. Donepezil hydrochloride is postulated to exert its therapeutic effect by enhancing cholinergic function." ([DailyMed: donepezil hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41c095b6-acd9-4627-a813-bbca7ecafee5), 버전 2026-11-19; 확인일 2026-12-20). 알려진 정보에 따르면 donepezil은 콜린에스테라제 억제를 통해 콜린성 신호 전달을 높이는 약물로 분류됩니다.

그러나 이번에 확인된 문헌은 기전상 치료 적용 가능성을 뒷받침하지 않습니다. 선조체(striatum)의 콜린성 과다는 근긴장이상과 추체외로 증상을 일으킬 수 있으며, 실제로 donepezil 투여 후 Pisa 증후군과 경부 근긴장이상이 보고되었습니다. 따라서 높은 TxGNN 점수를 뒷받침하는 임상적 신호는 현재 없습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [28104598](https://pubmed.ncbi.nlm.nih.gov/28104598/) | 2017 | 증례 보고 | Age and Ageing | donepezil로 인한 Pisa 증후군. 약물 상호작용이 유발 요인으로 의심되며, 투약 중단으로 호전됨 |
| [20235482](https://pubmed.ncbi.nlm.nih.gov/20235482/) | 2010 | 증례 보고 | Rinsho Shinkeigaku | 루이소체 치매 환자에서 donepezil 투여 후 경부 근긴장이상 발생. 중단 3주 후 소실, 재투여 시 재발 |

두 문헌 모두 심인성 운동장애의 치료 효과를 다룬 것이 아니라, 약물 유발 운동 이상을 보고한 것입니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200000796 | 아리셉트정5밀리그램(도네페질염산염) | 흰색의 원형 필름코팅정 | (주)한독 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200000796/EE) | 유효 |
| 200600501 | 알도셉트정10밀리그램(도네페질염산염) | 황색의 원형 필름코팅정 | 광동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200600501/EE) | 유효 |
| 200606986 | 대원염산도네페질정5mg(도네페질염산염) | 흰색의 원형 필름코팅정 | 대원제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200606986/EE) | 유효 |
| 200704957 | 아셉정10mg(도네페질염산염)(수출용) | 황색의 원형 필름코팅정제 | 대한약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200704957/EE) | 유효 |
| 200708603 | 바스티아정(도네페질염산염) | 흰색의 원형 필름코팅정 | (주)한국파마 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200708603/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

허가증은 최소 20건이며 위 목록은 일부입니다. 모두 단일제이고 유효 상태입니다.

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

다만 확인된 문헌에서 donepezil과 관련된 Pisa 증후군, 경부 근긴장이상 등 운동 이상 이상반응 사례가 보고되었으므로, 운동장애 환자에게 사용할 경우 증상 악화 가능성에 유의해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
이 질환을 직접 연구한 임상시험이나 치료 효과를 보고한 문헌이 없어 근거 수준은 L5입니다. 확인된 문헌은 오히려 donepezil에 의한 운동 이상 유발을 시사하므로 현재로서는 진행을 권장하지 않습니다.

**진행하려면 필요한 것:**
- 심인성 운동장애에서 donepezil의 치료 효과를 직접 평가한 임상 또는 전임상 근거
- 작용 기전(MOA) 데이터 확보 및 기전적 연관성 분석
- 허가사항의 경고·금기 정보 확보 및 안전성 검토
- 운동 이상 유발 위험에 대한 위험-이익 평가

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: donepezil hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41c095b6-acd9-4627-a813-bbca7ecafee5) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

