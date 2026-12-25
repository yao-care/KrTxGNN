---
layout: default
title: Pentamidine
parent: 모델 예측만 (L5)
nav_order: 589
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-01
description: "Pentamidine: 예측 신규 적응증 점상 상피성 각결막염 (Punctate Epithelial Keratoconjunctivitis) (근거 수준 L5). 기존 적응증: 1. 후천성면역결핍증(AIDS) 환자에서의 뉴우모시스티스 카리니 감염의 1차 치료 2. 후천성면역결핍증환자…"
monitor_inn: "pentamidine"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "neurotrophic keratopathy", "exposure keratitis", "non-human animal disease", "congenital analbuminemia"]
---

# Pentamidine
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

## Pentamidine: 허가 적응증 확인 불가에서 점상 상피성 각결막염으로
{: .text-alpha }

## 한 문장 요약

Pentamidine(화이자펜타미딘이세티온산염주 300mg)의 한국 허가 자료상 제품은 주사용 분말 제제이며(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조), 이번 데이터에는 허가 적응증의 본문이 포함되어 있지 않습니다(허가 문서 링크만 확인됨).
TxGNN 모델은 **점상 상피성 각결막염(Punctate Epithelial Keratoconjunctivitis)**에 효과가 있을 수 있다고 예측하지만, 현재 **임상시험 0건**, **문헌 0건**으로 모델 예측 외의 근거가 없습니다.

<!-- review:begin kr-lic-20261201s-pentamidine-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Pentamidine(화이자펜타미딘이세티온산염주 300mg)은 한국에서 주사용 분말 제제로 시판 중이며, 이번 데이터에는 허가 적응증의 본문이 포함되어 있지 않습니다(허가 문서 링크만 확인됨).” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-pentamidine-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 후천성면역결핍증(AIDS) 환자에서의 뉴우모시스티스 카리니 감염의 1차 치료 2. 후천성면역결핍증환자 이외의 뉴우모시스티스 카리니 감염의 2차 치료 3. 리슈마니아증(장기와 피부)의 2차 치료(리슈마니아 에치오피카에는 1차 치료제로 사용할 수 있음) 4. 트리파노소마병의 2차… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200009199/EE)) |
| 예측 신규 적응증 | 점상 상피성 각결막염 (Punctate Epithelial Keratoconjunctivitis) |
| TxGNN 예측 점수 | 0.9973 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Pentamidine 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “방향족 디아미딘인 펜타미딘 이세티오네이트는 Pneumocystis carinii에 대해 활성을 나타내는 것으로 알려져 있다. 펜타미딘의 작용 방식은 완전히 규명되지 않았다.” 영어 원문: "Pentamidine isethionate, an aromatic diamidine, is known to have activity against Pneumocystis carinii. The mode of action of pentamidine is not fully understood." ([DailyMed: Pentam 300 (pentamidine isethionate) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cc2b635e-4840-4dc3-a177-5484371680e8), 버전 2022-09-13; 확인일 2026-12-01). Pentamidine은 일반적으로 항원충·항진균 작용을 가진 약물로 알려져 있으며, 이 보고서에 사용된 데이터에서는 기전과 예측 질환 간의 연관성이 확인되지 않았습니다.

점상 상피성 각결막염은 흔히 바이러스성 또는 염증성 원인으로 발생합니다. 아칸트아메바 같은 감염성 각막염에서 항미생물 활성이 이론적으로 관련될 수는 있으나, 이는 추측일 뿐 뒷받침하는 자료가 없습니다. 높은 TxGNN 점수(0.9973)는 계산상 예측일 뿐입니다.

참고로 상위 예측 질환은 다음과 같으며, 모두 L5(모델 예측만 존재), Hold입니다.

| 순위 | 예측 질환 | 점수 | 비고 |
|------|----------|------|------|
| 2 | 신경영양성 각막병증 | 0.9967 | 각막 신경 지배 손상이 원인이며, pentamidine의 신경영양 작용은 알려져 있지 않음 |
| 3 | 노출성 각막염 | 0.9936 | 주로 눈꺼풀 폐쇄 불완전에 따른 건조·기계적 문제로, 항미생물 작용으로 해결되기 어려움 |
| 4 | 비인간 동물 질환 | 0.9913 | 인간 임상 적응증이 아닌 온톨로지 분류입니다. 이 점수는 TxGNN 모델(딥러닝)이 관련 질환 간에 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거가 아니므로 우선순위에서 제외 권장 |
| 5 | 선천성 무알부민혈증 | 0.9909 | 알부민 합성 유전 질환으로, pentamidine이 작용하는 경로가 알려져 있지 않음 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200009199 | 화이자펜타미딘이세티온산염주300mg | 무색 투명한 바이알에 충전된 흰색((혹은 거의 흰색)의 무취(혹은 거의… | 한국화이자제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200009199/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-pentamidine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Pentamidine의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M261497]펜타미딘이세티온산염 | 1 |
| 업체 | 한국화이자제약(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-pentamidine-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 337건이 조회되었으며, 이 중 목록에 포함된 20건은 모두 '중등도(Moderate)' 등급입니다.
  - 혈당강하제: acarbose, albiglutide, alogliptin, metformin, pioglitazone, canagliflozin, chlorpropamide, dapagliflozin
  - 위산억제제: famotidine, rabeprazole, omeprazole
  - 항진균제: amphotericin B, amphotericin B (lipid complex)
  - 위장관계 약물: loperamide, mesalazine, balsalazide, bisacodyl, picosulfuric acid, polyethylene glycol (전해질 포함)
  - 항생제: clarithromycin
- **지식 그래프 기반 금기 관련 질환** (허가사항이 아닌 TxGNN 지식 그래프 기준): 고혈압, 저혈압, 심실빈맥(torsades de pointes), 심장 전도 질환, 심정지, 신장 질환, 췌장염, 간 질환, 담낭 질환, 혈소판감소증, 백혈구감소증, 빈혈(대구성 빈혈 포함), 고혈당, 저혈당, 당뇨병, 당뇨병성 케톤산증, 천식, 고칼슘혈증, 신석회화증, 인 대사 질환, 요관농축증

위 지식 그래프 정보는 공식 허가사항의 금기와 다를 수 있으므로, 반드시 허가사항으로 확인해야 합니다. 또한 허가사항의 경고·금기 정보는 이번 데이터에 포함되지 않아 별도 확인이 필요합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
임상시험과 문헌 근거가 전혀 없고, 작용 기전 데이터도 없어 TxGNN 예측(점수 0.9973)만으로는 임상적 판단을 내릴 수 없습니다. 안전성 면에서도 지식 그래프상 금기 질환이 다수이고, 허가사항 기반 경고·금기 정보가 확보되지 않았습니다.

**진행하려면 필요한 것:**
- 식약처(MFDS) 허가사항 PDF에서 기존 적응증, 경고 및 금기 정보 확보
- DrugBank 등에서 작용 기전(MOA) 데이터 확보 및 점상 상피성 각결막염과의 기전적 연관성 분석
- 안구 질환에 대한 임상시험 및 문헌 검색
- 주사용 제제의 안구 적용 가능성(투여 경로) 평가
- 비인간 동물 질환 등 모호한 예측 항목은 우선순위에서 제외

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | „주사용 분말로 시판 중“ → 허가 자료상 제품 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Pentam 300 (pentamidine isethionate) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cc2b635e-4840-4dc3-a177-5484371680e8) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

