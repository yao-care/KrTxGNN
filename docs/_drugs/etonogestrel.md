---
layout: default
title: Etonogestrel
parent: 모델 예측만 (L5)
nav_order: 328
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Etonogestrel: 예측 신규 적응증 무월경 (Amenorrhea) (근거 수준 L5). 기존 적응증: 허가 적응증 본문이 링크 형태로만 제공되어 구체적 문구를 확인할 수 없음 (허가사항 참조)"
monitor_inn: "ETONOGESTREL"
predicted_indications: ["amenorrhea (disease)", "breast fibrocystic disease", "blunt duct adenosis of breast", "apocrine adenosis of breast", "benign mammary dysplasia"]
---

# Etonogestrel
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **5** 건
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

## Etonogestrel: 피임에서 무월경으로
{: .text-alpha }

## 한 문장 요약

Etonogestrel은 프로게스틴 계열 호르몬제로, 한국 허가 자료의 제품은 피임용 이식제(임플라논 NXT)입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조).
TxGNN 모델은 **무월경(Amenorrhea)**에 효과가 있을 수 있다고 예측하지만, 이를 지지하는 **임상시험은 0건**이며 연관성이 있는 **문헌도 확인되지 않았습니다**.
따라서 현재는 모델 예측만 있는 단계(L5)입니다.

<!-- review:begin kr-lic-20261201s-etonogestrel-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Etonogestrel은 프로게스틴 계열 호르몬제로, 한국에서 피임용 이식제(임플라논 NXT)로 허가·시판되고 있습니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-etonogestrel-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 허가 적응증 본문이 링크 형태로만 제공되어 구체적 문구를 확인할 수 없음 (허가사항 참조) |
| 예측 신규 적응증 | 무월경 (Amenorrhea) |
| TxGNN 예측 점수 | 0.9984 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Etonogestrel 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “NEXPLANON의 피임 효과는 배란 억제, 자궁경부 점액의 점도 증가 및 자궁내막의 변화에 의해 나타난다.” 영어 원문: "The contraceptive effect of NEXPLANON is achieved by suppression of ovulation, increased viscosity of the cervical mucus, and alterations in the endometrium." ([DailyMed: Nexplanon (etonogestrel) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=487f8a62-e142-457c-97cc-2e398fde7594), 버전 2026-05-28; 확인일 2026-11-19). 알려진 정보에 따르면 etonogestrel은 프로게스틴으로, 시상하부-뇌하수체-난소 축을 억제하고 자궁내막을 위축시키는 것으로 알려져 있습니다.

이 때문에 etonogestrel 이식제 사용 시 무월경이 매우 흔하게 나타나므로, 생물학적으로는 그럴듯한 연관성이 있습니다. 다만 이는 피임제의 **예상되는 부작용 또는 출혈 양상 변화**이지, 검증된 치료 적응증이 아닙니다.

월경과다나 자궁내막증에서 치료적 무월경을 유도하는 용도로 개발될 수 있는지는 이번에 확인된 자료로는 뒷받침되지 않습니다. 높은 TxGNN 점수(0.9984)는 계산상의 예측일 뿐입니다.

**기타 예측 적응증 (모두 L5, Hold):** 유방 섬유낭성 질환(0.9961), 유방 둔관 선증(0.9929), 유방 아포크린 선증(0.9929), 양성 유선 이형성증(0.9921). 모두 프로게스틴이 에스트로겐 유발 유방 조직 증식에 대항한다는 가설적 근거만 있고, 임상시험과 문헌이 없습니다. 일부는 동일한 점수를 보여 상위 노드에서 전파된 예측일 가능성이 큽니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [33430924](https://pubmed.ncbi.nlm.nih.gov/33430924/) | 2021 | RCT 프로토콜 (무관) | Trials | COVID-19 폐렴 환자에서 BIO101의 호흡 악화 예방 효과를 평가하는 연구 계획서로, etonogestrel 및 무월경과 직접적인 관련이 없음 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200109263 | 임플라논엔엑스티이식제(에토노게스트렐) | -이식제 : 백색 내지 미황색 또는 연한갈색의 부드럽고 구부러지기 쉬운… | 한국오가논(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200109263/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-etonogestrel-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Etonogestrel의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M093855]에토노게스트렐 | 1 |
| 업체 | 한국오가논(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-etonogestrel-1 -->

## 안전성 고려사항

허가증의 경고 및 금기 데이터는 이번 보고서에 반영되지 못했습니다. 안전성 정보는 허가사항을 참조하세요.

참고로 지식 그래프 기반(허가 문구 아님) 금기 질환 후보에는 다음이 포함됩니다.
- 심혈관·대사: 고혈압, 관상동맥질환, 당뇨병, 당뇨병성 케토산증, 고지혈증, 고중성지방혈증, 비만
- 간·신장·담낭: 간 질환, 신장 질환, 담낭 질환
- 신경·정신: 간질, 불안장애, 편두통
- 기타: 유방암, 혈전정맥염, 천식, 전신홍반루푸스, 포르피린증

**약물 상호작용** (DDInter, 총 100건 중 일부, 모두 중등도): 당뇨병 치료제(acarbose, metformin, glimepiride, chlorpropamide, 인슐린 제제 등), GLP-1 계열(semaglutide, dulaglutide, albiglutide), DPP-4 억제제(alogliptin, saxagliptin), SGLT2 억제제(canagliflozin, dapagliflozin, empagliflozin), 그리고 aprepitant, clarithromycin, linaclotide가 있습니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
무월경은 etonogestrel 이식제의 흔한 부작용으로 생물학적 타당성은 있으나, 치료 적응증으로서의 임상시험과 문헌 근거가 전혀 없고 모델 예측(L5)만 존재합니다. 유방 양성 질환 예측도 동일하게 근거가 없으며, 호르몬 피임제와 유방 질환의 연관성은 엇갈려 위험-이익 평가가 선행되어야 합니다.

**진행하려면 필요한 것:**
- 허가사항(MFDS 첨부문서)의 경고·금기·적응증 본문 확보
- 상세한 약물 작용 기전(MOA) 데이터 (DrugBank 조회)
- 치료적 무월경(월경과다, 자궁내막증 등)에 대한 임상시험 및 문헌 검색
- 유방 양성 질환에 대한 프로게스틴 연구와 유방 관련 안전성의 위험-이익 평가
- 이식제 제형(투여 경로)이 신규 적응증에 적합한지 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Nexplanon (etonogestrel) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=487f8a62-e142-457c-97cc-2e398fde7594) |
| 2026-12-01 | „허가·시판되고 있음“ → 허가 자료의 제품 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

