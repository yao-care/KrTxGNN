---
layout: default
title: Econazole Nitrate
parent: 모델 예측만 (L5)
nav_order: 351
evidence_level: L5
indication_count: 2
drugbank_id: DB01127
monitor_inn: "Econazole"
predicted_indications: ["ectothrix infectious disease", "endothrix infectious disease"]
last_modified_at: 2026-12-19
description: "Econazole Nitrate: 예측 신규 적응증 외모근 감염성 질환 (ectothrix infectious disease) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Econazole Nitrate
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

## Econazole Nitrate: 외모근 감염성 질환 (ectothrix infectious disease)
{: .text-alpha }

## 한 문장 요약

Econazole Nitrate는 이미다졸계 항진균제로, 국내에서는 주로 외용제(크림, 연고, 외용액)로 허가되어 있습니다.
TxGNN 모델은 **외모근 감염성 질환(ectothrix infectious disease)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 **임상시험과 문헌은 0건**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198000484/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198100252/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201502317/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200184/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200300672/EE);  |
| 예측 신규 적응증 | 외모근 감염성 질환 (ectothrix infectious disease) |
| TxGNN 예측 점수 | 0.9997 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 13건 / 전체 16건) |
| 허가증 수 | 16건 (유효 13건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Econazole Nitrate 처방 정보(Prescribing Information)의 “Mechanism of Action” 및 “Microbiology” 항목에 따르면(비공식 번역): “Ecoza topical foam은 아졸계 항진균제이다. […] 아졸계 항진균제인 에코나졸 질산염은 진균의 사이토크롬 P-450 매개 14 알파-라노스테롤 탈메틸화효소를 억제한다. 이 효소는 라노스테롤을 에르고스테롤로 전환하는 기능을 한다. 14 알파-메틸 스테롤의 축적은 이후 진균 세포벽에서의 에르고스테롤 소실과 상관관계가 있으며, 에코나졸의 진균정지 활성의 원인일 수 있다.” 영어 원문: "Ecoza topical foam is an azole antifungal. […] Econazole nitrate, an azole antifungal agent, inhibits fungal cytochrome P-450-mediated 14 alpha-lanosterol demethylase enzyme. This enzyme functions to convert lanosterol to ergosterol. The accumulation of 14 alpha-methyl sterols correlates with the subsequent loss of ergosterol in the fungal cell wall and may be responsible for the fungistatic activity of econazole." ([DailyMed: Ecoza (econazole nitrate) prescribing information, Resilia Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0bb5fa27-32ed-ed13-e063-6394a90a1577), 버전 2023-12-04; 확인일 2026-12-19). 일반적으로 알려진 바에 따르면, econazole nitrate는 진균의 라노스테롤 14-알파-디메틸라제(CYP51)를 억제하여 에르고스테롤 합성을 차단하고 진균 세포막의 완전성을 무너뜨리는 이미다졸계 항진균제입니다. 이 설명은 제공된 데이터가 아니라 약물 계열에 대한 일반 지식에 근거합니다.

외모근 감염(모발 표면을 침범하는 피부사상균 감염, 주로 Microsporum 또는 Trichophyton 속)은 이러한 기전에 감수성이 있는 피부사상균이 원인이므로, 모델 예측은 생물학적으로 그럴듯합니다. 다만 모발 모낭으로의 국소제 침투가 제한적이어서, 이 유형의 감염(특히 두부백선)에는 보통 전신 치료가 필요하다는 약동학적 한계가 있습니다. 또한 국소 아졸제는 이미 피부사상균증에 확립되어 있어, 엄밀한 의미의 재창출이라고 보기 어려운 면이 있습니다.

## 한국 시판 정보

단일 성분 허가는 유효 건이 없고, 유효 허가 13건은 모두 복합제입니다. 복합제 허가는 단일 성분 약물의 허가 사항을 설명하지 않으므로 아래에는 참고용으로 주요 제품만 나열합니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198000453 | 에코론크림(에코나졸,트리암시놀론아세토니드) | 흰색의 크림제 | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198000453/EE) | 유효 |
| 198000484 | 에코암시론크림 | 흰색의 친수성 크림제 | (주)씨엠지제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198000484/EE) | 유효 |
| 198100022 | 엔딕스크림 | 흰색의 크림제 | 동광제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198100022/EE) | 유효 |
| 198100252 | 에피덤연고(수출용) | 흰색의 친수성 연고제 | 일양약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198100252/EE) | 유효 |
| 198400439 | 에코라스연고(수출용) | 흰색 연고제 | 태극제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198400439/EE) | 유효 |

위 표는 허가 16건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 높지만(0.9997) 이 질환을 직접 다룬 임상시험이나 문헌이 없어 근거 수준이 L5입니다. 또한 모낭 내 침투 한계로 국소 제형의 효과가 제한적일 수 있습니다.

**진행하려면 필요한 것:**
- 허가사항(MFDS 첨부문서)의 경고·금기 정보 확보
- 상세한 약물 작용 기전(MOA) 데이터 확보
- 외모근 감염에 대한 econazole의 임상·전임상 연구 근거 탐색
- 모발 모낭 침투 및 전신 치료 병용 필요성 검토

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Ecoza (econazole nitrate) prescribing information, Resilia Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0bb5fa27-32ed-ed13-e063-6394a90a1577) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

