---
layout: default
title: Zolmitriptan
parent: 모델 예측만 (L5)
nav_order: 794
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "ZOLMITRIPTAN"
predicted_indications: ["atrophoderma vermiculata", "ulerythema ophryogenesis"]
description: "Zolmitriptan: 예측 신규 적응증 Atrophoderma vermiculata (근거 수준 L5). 기존 적응증: (정제) 전조증상을 수반하거나 수반하지 않는 편두통의 급성치료"
---

# Zolmitriptan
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

## Zolmitriptan: Atrophoderma vermiculata
{: .text-alpha }

## 한 문장 요약

Zolmitriptan은 선택적 5-HT1B/1D 수용체 작용제(트립탄 계열)로, 원래 급성 편두통 치료에 사용되었습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | (정제) 전조증상을 수반하거나 수반하지 않는 편두통의 급성치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199907046/EE)) |
| 예측 신규 적응증 | Atrophoderma vermiculata |
| TxGNN 예측 점수 | 0.9990 |
| 근거 수준 | L5 (전임상·기전 및 리뷰 수준의 근거만 있음) |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold (연구 질문 단계) |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Zolmitriptan 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “Zolmitriptan은 사람 재조합 5-HT 1D 및 5-HT 1B 수용체에 높은 친화도로 결합하며, 5-HT 1A 수용체에는 중등도의 친화도를 가진다. N-desmethyl 대사체 또한 5-HT 1B/1D에 높은 친화도를, 5-HT 1A 수용체에 중등도의 친화도를 가진다.” 영어 원문: "Zolmitriptan binds with high affinity to human recombinant 5-HT 1D and 5-HT 1B receptors, and moderate affinity for 5-HT 1A receptors. The N-desmethyl metabolite also has high affinity for 5-HT 1B/1D and moderate affinity for 5-HT 1A receptors." ([DailyMed: Zolmiptriptan (zolmitriptan) prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a734b368-6008-441c-ab44-5634e46be9a4), 버전 2026-01-29; 확인일 2026-11-19). 다만 문헌에 따르면 zolmitriptan은 5-HT1B/1D 수용체 작용제이며, 말초뿐 아니라 중추에서도 삼차신경혈관 활성화를 억제하는 것으로 보고되었습니다(전임상 연구, PMID 9399012).

뇌간 조짐 편두통은 조짐을 동반하는 편두통의 하위 유형으로, 삼차신경혈관계 활성화, CGRP 방출 등 병태생리를 공유합니다. 이 점에서 생물학적 개연성은 있습니다.

그러나 중요한 주의점이 있습니다. 트립탄은 뇌간 조짐 편두통과 편마비 편두통에서 혈관수축 위험에 대한 이론적 우려 때문에 역사적으로 주의 또는 금기 대상이었습니다. 실제로 이 약물의 지식 그래프 금기 정보에도 가족성 또는 산발성 편마비 편두통이 포함되어 있습니다. 따라서 이 예측은 효능 가능성뿐 아니라 안전성 측면에서 신중한 평가가 필요합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

뇌간 조짐 편두통에서 zolmitriptan을 직접 시험한 문헌은 없습니다. 아래는 편두통 전반 또는 조짐 편두통과 관련된 대표 문헌입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [25600718](https://pubmed.ncbi.nlm.nih.gov/25600718/) | 2015 | Review | Headache | 미국두통학회의 성인 급성 편두통 약물치료 근거 평가 |
| [12083998](https://pubmed.ncbi.nlm.nih.gov/12083998/) | 2002 | Review | Expert Opin Pharmacother | 위약 대조 이중맹검 시험에서 zolmitriptan이 2시간 반응률과 무통률 면에서 우수한 효능을 보였고, 구역·광과민·소리공포증도 개선 |
| [10473025](https://pubmed.ncbi.nlm.nih.gov/10473025/) | 1999 | Review | Drugs | 중등도~중증 편두통에서 zolmitriptan 2.5mg, 5mg이 45분부터 유의한 두통 완화를 보이고 위약보다 효과적 |
| [25916333](https://pubmed.ncbi.nlm.nih.gov/25916333/) | 2015 | Review (메타분석) | J Headache Pain | 조짐 편두통에서 frovatriptan과 zolmitriptan 등 다른 트립탄의 효능 비교. 조짐 단계에서 트립탄 효과가 불확실하며 무작위 자료가 부족하다고 지적 |
| [22644173](https://pubmed.ncbi.nlm.nih.gov/22644173/) | 2012 | 하위군 분석 | Neurol Sci | 조짐 편두통 환자 18명 하위군에서 frovatriptan 2.5mg과 zolmitriptan 2.5mg 비교 |
| [9399012](https://pubmed.ncbi.nlm.nih.gov/9399012/) | 1997 | 전임상 | Cephalalgia | 5-HT1B/1D 부분 작용제로서 중추 및 말초 삼차신경혈관 활성화 억제 |
| [12864759](https://pubmed.ncbi.nlm.nih.gov/12864759/) | 2003 | 임상 연구 | Headache | 편두통 발작에서 zolmitriptan 또는 sumatriptan 투여 전후 경두개 도플러 비교 |
| [22298171](https://pubmed.ncbi.nlm.nih.gov/22298171/) | 2012 | 증례 보고 | Cardiol J | zolmitriptan 유발 급성 심근경색 증례 (안전성 경고 신호) |
| [25538676](https://pubmed.ncbi.nlm.nih.gov/25538676/) | 2014 | Review | Front Neurol | 전정 편두통의 치료 옵션 정리 |
| [17177580](https://pubmed.ncbi.nlm.nih.gov/17177580/) | 2007 | 시판 후 조사 | Clin Drug Investig | zolmitriptan 5mg 비강 스프레이의 실사용 효과 및 만족도 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199907046 | 조믹정2.5밀리그램(졸미트립탄) | 원형의 노란색 필름코팅정 | 에스케이케미칼(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199907046/EE) | 유효 |

<!-- licenses:end -->

제조사는 에스케이케미칼(주)입니다(허가 건수와 상태는 빠른 개요와 위 표 참조).

<!-- review:begin kr-lic-20261124c-zolmitriptan-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “제조사는 에스케이케미칼(주)이며, 현재 유효한 단일제 1건입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-zolmitriptan-1 -->

<!-- review:begin kr-lf-20261225-zolmitriptan-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Zolmitriptan의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M090949]졸미트립탄 | 1 |
| 업체 | 에스케이케미칼(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-zolmitriptan-1 -->

## 안전성 고려사항

- **금기(지식 그래프 기반, 허가사항 문구 아님)**: 고혈압, 신장질환, 간질환, 담낭질환, 관상동맥질환, 심근경색, 뇌졸중·뇌경색, 일과성 허혈 발작, 말초혈관질환, 레이노병, 프린츠메탈 협심증, WPW 증후군, 허혈성 장질환, 가족성 또는 산발성 편마비 편두통 등. 혈관수축 작용과 관련된 심뇌혈관 질환이 다수를 차지합니다.
- **약물 상호작용**: 총 82건이 확인되었습니다. 주요(Major) 상호작용 약물은 다음과 같습니다.
  - 5-HT3 길항제: ondansetron, granisetron, dolasetron, palonosetron
  - 세로토닌 관련 약물: lorcaserin, fenfluramine, dexfenfluramine, sibutramine
  - 중등도(Moderate): morphine, cimetidine, obeticholic acid
- **문헌상 경고 신호**: zolmitriptan 유발 급성 심근경색 증례가 보고되었습니다(PMID 22298171).

허가사항의 경고 및 금기 문구는 이번 자료에 포함되지 않았으므로 식약처 허가사항을 직접 확인해야 합니다.

## 결론 및 다음 단계

**결정: Hold (연구 질문 단계)**

**사유:**
또한 트립탄은 이 아형에서 혈관수축 위험에 대한 이론적 우려가 있어, 안전성 검토 없이 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- 식약처 허가사항(경고·금기·적응증 문구) 확보 및 분석
- DrugBank 등에서 상세 작용 기전(MOA) 데이터 보강
- 뇌간 조짐 편두통에서 트립탄 사용에 대한 가이드라인과 안전성 자료 검토
- 심뇌혈관 위험 인자를 가진 환자군에 대한 위험-이익 평가
- 필요 시 소규모 탐색 연구 설계

**참고:** 같은 약물에 대해 예측된 다른 적응증(위축성 벌레먹은 모양 피부위축증, 눈썹 홍반성 모공각화증)은 TxGNN 점수 외에 임상시험, 문헌, 기전적 근거가 전혀 없어 추가 검토 없이 보류가 적절합니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Zolmiptriptan (zolmitriptan) prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a734b368-6008-441c-ab44-5634e46be9a4) |
| 2026-11-24 | 단일·복합 표기: “제조사는 에스케이케미칼(주)이며, 현재 유효한 단일제 1건입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

