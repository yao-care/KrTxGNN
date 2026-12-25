---
layout: default
title: Almotriptan
parent: 모델 예측만 (L5)
nav_order: 43
evidence_level: L5
indication_count: 2
monitor_inn: "almotriptan"
predicted_indications: ["atrophoderma vermiculata", "ulerythema ophryogenesis"]
last_modified_at: 2026-11-24
description: "Almotriptan: 예측 신규 적응증 위축성 벌레 모양 피부증 (atrophoderma vermiculata) (근거 수준 L5). 기존 적응증: • 성인: 전조증상을 수반하거나 수반하지 않는 편두통의 급성치료. • 15세 이상의 청소년: 전조증상을…"
---

# Almotriptan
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

## Almotriptan: 5-HT1B/1D 작용제 → 위축성 벌레 모양 피부증(atrophoderma vermiculata)
{: .text-alpha }

## 한 문장 요약

Almotriptan은 5-HT1B/1D 수용체 작용제 계열의 약물로, 한국 허가 자료의 제품은 단일 성분 제제입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조).
TxGNN 모델은 **위축성 벌레 모양 피부증(atrophoderma vermiculata)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 임상시험과 문헌은 **0건**입니다.

<!-- review:begin kr-lic-20261201s-almotriptan-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Almotriptan은 5-HT1B/1D 수용체 작용제 계열의 약물로, 한국에서 단일 성분 제제로 허가되어 있습니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-almotriptan-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | • 성인: 전조증상을 수반하거나 수반하지 않는 편두통의 급성치료. • 15세 이상의 청소년: 전조증상을 수반하거나 수반하지 않고, 치료없이 4시간 이상 지속되는 편두통의 통증 급성치료. 단, 편두통 관련 증상(눈부심, 소리공포증, 구역)에 대한 이 약의 유효성은 확립되지 않았다. ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200802188/EE)) |
| 예측 신규 적응증 | 위축성 벌레 모양 피부증 (atrophoderma vermiculata) |
| TxGNN 예측 점수 | 0.9977 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Almotriptan 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “알모트립탄은 5-HT 1D, 5-HT 1B 및 5-HT 1F 수용체에 높은 친화도로 결합한다. 알모트립탄은 5-HT 1A 및 5-HT 7 수용체에 약한 친화도를 가지나, 5-HT 2, 5-HT 3, 5-HT 4, 5-HT 6; 알파 또는 베타 아드레날린; 아데노신(A 1, A 2 ); 안지오텐신(AT 1, AT 2 ); 도파민(D 1, D 2 ); 엔도텔린(ET A, ET B ); 또는 타키키닌(NK 1, NK 2, NK 3 ) 결합 부위에는 유의한 친화도나 약리 활성이 없다.” 영어 원문: "Almotriptan binds with high affinity to 5-HT 1D, 5-HT 1B, and 5-HT 1F receptors. Almotriptan has weak affinity for 5-HT 1A and 5-HT 7 receptors, but has no significant affinity or pharmacological activity at 5-HT 2, 5-HT 3, 5-HT 4, 5-HT 6; alpha or beta adrenergic; adenosine (A 1, A 2 ); angiotensin (AT 1, AT 2 ); dopamine (D 1, D 2 ); endothelin (ET A, ET B ); or tachykinin (NK 1, NK 2, NK 3 ) binding sites." ([DailyMed: almotriptan prescribing information, Ajanta Pharma USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fa380c4-c885-4743-85bf-88819ae68645), 버전 2025-12-31; 확인일 2026-11-19). 알려진 정보에 따르면 almotriptan은 5-HT1B/1D 수용체 작용제 계열이며, 이 기전은 위축성 벌레 모양 피부증의 발병 과정과 연결된 근거가 없습니다.

위축성 벌레 모양 피부증은 뺨 등에 나타나는 드문 모낭 위축성 피부질환입니다. 세로토닌 수용체 작용과의 기전적 연관성은 확립되어 있지 않습니다. 따라서 높은 예측 점수는 계산상의 예측일 뿐이며, 임상시험이나 문헌 근거로 뒷받침되지 않습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200802188 | 알모그란정(알모트립탄말산염) | 백색의 원형제피정 | (주)유한양행 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200802188/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-almotriptan-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Almotriptan의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M252241]알모트립탄말산염 | 1 |
| 업체 | (주)유한양행 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-almotriptan-1 -->

## 안전성 고려사항

- **약물 상호작용**: 이 보고서를 위해 수집된 데이터에서 총 56건이 확인되었습니다. 주요(Major) 등급 상호작용은 다음과 같습니다.
  - 5-HT3 길항제: dolasetron, granisetron, ondansetron, palonosetron
  - 세로토닌 관련 식욕억제제: dexfenfluramine, fenfluramine, lorcaserin, sibutramine
- 중등도(Moderate) 상호작용으로는 aprepitant, clarithromycin, morphine 등이 있습니다.
- 허가사항의 경고 및 금기 정보는 이 보고서의 데이터에 포함되어 있지 않으므로, 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 높지만 직접 뒷받침하는 임상시험과 문헌이 없고, 기전적 연관성도 확립되어 있지 않습니다. 근거 수준은 L5로, 모델 예측만 있는 단계입니다.

**진행하려면 필요한 것:**
- 위축성 벌레 모양 피부증에 대한 전임상 또는 기전 연구
- 상세한 약물 작용 기전(MOA) 데이터
- 허가사항(경고 및 금기) 확보와 안전성 검토
- 허가 적응증 정보 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: almotriptan prescribing information, Ajanta Pharma USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fa380c4-c885-4743-85bf-88819ae68645) |
| 2026-12-01 | „허가되어 있음“ → 허가 자료의 제품 + 표 안내 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

