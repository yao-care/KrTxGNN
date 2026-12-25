---
layout: default
title: Alpelisib
parent: 모델 예측만 (L5)
nav_order: 44
evidence_level: L5
indication_count: 1
monitor_inn: "Alpelisib"
predicted_indications: ["pulmonary hypertension"]
last_modified_at: 2026-11-24
description: "Alpelisib: 예측 신규 적응증 폐고혈압 (pulmonary hypertension) (근거 수준 L5). 기존 적응증: 호르몬 수용체(HR) 양성, 사람 상피세포성장인자수용체 2 (HER2) 음성 및 PIK3CA 변이가 양성인…"
---

# Alpelisib
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **1** 건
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

## Alpelisib: PI3K 억제제 → 폐고혈압 (pulmonary hypertension)
{: .text-alpha }

## 한 문장 요약

Alpelisib은 PI3K 경로를 표적으로 하는 약물로, 한국 허가 자료의 제품은 단일 성분 제제입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조).
TxGNN 모델은 **폐고혈압(pulmonary hypertension)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 임상시험은 없으며 관련 문헌 1편도 치료 효과가 아닌 약물 유발 간질성 폐질환 사례 보고입니다.

<!-- review:begin kr-lic-20261201s-alpelisib-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Alpelisib은 PI3K 경로를 표적으로 하는 약물로, 한국에서 단일 성분 제제로 허가되어 있습니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-alpelisib-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 호르몬 수용체(HR) 양성, 사람 상피세포성장인자수용체 2 (HER2) 음성 및 PIK3CA 변이가 양성인 폐경 후여성 및 남성의 진행성 또는 전이성 유방암에 내분비요법 후 질환이 진행된 경우 풀베스트란트와 병용투여 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202103823/EE)) |
| 예측 신규 적응증 | 폐고혈압 (pulmonary hypertension) |
| TxGNN 예측 점수 | 0.9903 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Alpelisib 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “알펠리시브는 주로 PI3Kα에 대해 억제 활성을 갖는 포스파티딜이노시톨-3-키나아제(PI3K) 억제제이다. PI3K의 촉매 α-소단위를 암호화하는 유전자(PIK3CA)의 기능획득 돌연변이는 시험관 내 및 생체 내 모델에서 PI3Kα 및 Akt 신호전달의 활성화, 세포 형질전환 및 종양 생성을 초래한다.” 영어 원문: "Alpelisib is an inhibitor of phosphatidylinositol-3-kinase (PI3K) with inhibitory activity predominantly against PI3Kα. Gain-of-function mutations in the gene encoding the catalytic α-subunit of PI3K (PIK3CA) lead to activation of PI3Kα and Akt-signaling, cellular transformation and the generation of tumors in in vitro and in vivo models." ([DailyMed: Piqray (alpelisib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b20b4e18-7a4b-4500-a08f-06c6dab0ee5b), 버전 2026-10-28; 확인일 2026-11-19). Alpelisib은 PI3K 경로를 표적으로 하는 약물로 알려져 있으며, PI3K 경로 활성화는 폐혈관 리모델링과 관련이 있어 이론적으로는 기전상 연결 고리가 있을 수 있습니다.

그러나 이는 가설 수준입니다. 폐고혈압에서 alpelisib의 치료 효과를 직접 검증한 연구는 확인되지 않았습니다. 오히려 확인된 유일한 문헌은 alpelisib 투여 후 간질성 폐질환이 발생한 사례로, 폐 독성 신호가 있어 사용에 신중해야 합니다. 높은 TxGNN 점수는 모델의 예측일 뿐 임상적 근거가 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [35730191](https://pubmed.ncbi.nlm.nih.gov/35730191/) | 2023 | 증례 보고 (이상반응) | Journal of Oncology Pharmacy Practice | 진행성 유방암 환자에서 alpelisib 유발 간질성 폐질환 사례. 치료 효과가 아닌 이상반응 보고 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202103823 | 피크레이정50밀리그램(알펠리십), 피크레이정150밀리그램(알펠리십), 피크레이정200밀리그램(알펠리십) | 1. 50밀리그램: 밝은 분홍색의 원형 필름코팅정 2. 150밀리그램:… | 한국노바티스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202103823/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 표적치료제 (PI3K 억제제) |
| 골수억제 위험 | 관련 데이터 없음. 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 관련 데이터 없음. 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 |

<!-- review:begin kr-lf-20261225-alpelisib-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Alpelisib의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M280473]알펠리십 | 1 |
| 업체 | 한국노바티스(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-alpelisib-1 -->

## 안전성 고려사항

- **주요 신호**: 문헌에서 alpelisib 유발 간질성 폐질환 사례가 보고되었습니다. 폐 질환 대상 사용 시 특히 유의해야 합니다.
- **약물 상호작용**: 총 100건이 확인되었으며, 일부 목록은 모두 중등도(Moderate) 수준입니다. 주요 항목은 다음과 같습니다.
  - 당뇨병 치료제: acarbose, albiglutide, alogliptin, metformin, pioglitazone, acetohexamide, canagliflozin, chlorpropamide, dapagliflozin, dulaglutide, empagliflozin, ertugliflozin, exenatide, glimepiride, glipizide
  - 기타: alosetron, bupropion, dexamethasone, dronabinol, fidaxomicin

## 결론 및 다음 단계

**결정: Hold**

**사유:**
폐고혈압에 대한 alpelisib의 효능을 직접 연구한 임상시험이나 문헌이 없어 근거 수준은 L5(모델 예측만 존재)입니다. 유일한 문헌은 폐 독성 이상반응 보고로, 치료 가능성보다 안전성 우려를 시사합니다.

**진행하려면 필요한 것:**
- 폐고혈압 모델에서의 전임상 연구 등 직접적인 기전·효능 근거
- 상세한 작용 기전(MOA) 데이터
- 허가사항(경고·금기) 확인 및 폐 독성에 대한 안전성 평가
- 한국 허가 적응증 및 시판 상태의 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Piqray (alpelisib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b20b4e18-7a4b-4500-a08f-06c6dab0ee5b) |
| 2026-12-01 | „허가되어 있음“ → 허가 자료의 제품 + 표 안내 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

