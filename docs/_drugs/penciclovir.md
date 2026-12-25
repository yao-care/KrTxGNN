---
layout: default
title: Penciclovir
parent: 모델 예측만 (L5)
nav_order: 588
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Penciclovir: 예측 신규 적응증 파스시올라증 (Fascioliasis) (근거 수준 L5). 기존 적응증: 단순포진 바이러스 감염증(입술포진)"
monitor_inn: "Penciclovir"
predicted_indications: ["fascioliasis"]
---

# Penciclovir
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

## Penciclovir: 단순포진 치료제에서 파스시올라증(Fascioliasis) 예측으로
{: .text-alpha }

## 한 문장 요약

Penciclovir는 헤르페스바이러스 감염 치료에 사용되는 뉴클레오시드 유사체 항바이러스제로, 한국 허가 자료에는 외용 크림제가 있습니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). TxGNN 모델은 **파스시올라증(Fascioliasis)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다. 기전상 타당한 연관성도 확인되지 않아 모델 예측 수준에 머물러 있습니다.

<!-- review:begin kr-lic-20261201s-penciclovir-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Penciclovir는 헤르페스바이러스 감염 치료에 사용되는 뉴클레오시드 유사체 항바이러스제로, 한국에서는 외용 크림제로 시판되고 있습니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-penciclovir-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 단순포진 바이러스 감염증(입술포진) ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201908697/EE)) |
| 예측 신규 적응증 | 파스시올라증 (Fascioliasis) |
| TxGNN 예측 점수 | 0.9906 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 2건) |
| 허가증 수 | 2건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Penciclovir 처방 정보(Prescribing Information)의 “Mechanism of Action” 및 “Microbiology” 항목에 따르면(비공식 번역): “펜시클로비르는 알파 헤르페스바이러스에 활성을 갖는 항바이러스제이다. […] 펜시클로비르는 단순포진바이러스 1형(HSV-1) 및 2형(HSV-2)에 대해 억제 활성을 갖는다. HSV-1 또는 HSV-2에 감염된 세포에서 바이러스 티미딘 키나아제가 펜시클로비르를 일인산 형태로 인산화하고, 이는 다시 세포 키나아제에 의해 활성형인 펜시클로비르 삼인산으로 전환된다.” 영어 원문: "Penciclovir is an antiviral agent active against alpha herpes viruses. […] Penciclovir has inhibitory activity against herpes simplex virus types 1 (HSV-1) and 2 (HSV-2). In cells infected with HSV-1 or HSV-2, the viral thymidine kinase phosphorylates penciclovir to a monophosphate form that, in turn, is converted by cellular kinases to the active form penciclovir triphosphate." ([DailyMed: Denavir (penciclovir) prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=61229829-55a0-4d6f-a423-4b48a2b4d8e5), 버전 2018-11-26; 확인일 2026-11-19). 일반적으로 알려진 바에 따르면, Penciclovir는 구아노신 뉴클레오시드 유사체로서 바이러스 티미딘 키나아제에 의해 인산화된 뒤 헤르페스바이러스 DNA 중합효소를 억제합니다.

파스시올라증은 흡충류(trematode) 기생충 감염으로, 바이러스 티미딘 키나아제 활성화 경로도, Penciclovir가 작용하는 DNA 중합효소 표적도 없습니다. 따라서 기존 적응증과 예측 신규 적응증 사이에서 타당한 기전적 연결고리는 확인되지 않습니다. 높은 TxGNN 점수는 네트워크상 유사성에 근거한 계산적 예측일 뿐입니다.

같은 맥락에서 순위가 높은 다른 예측들(낭미충증, 코엔우로시스, 장내 연충증 등)도 모두 기생충 질환이며, 기전적 근거가 없습니다. 중피종 계열 예측은 HSV-TK 자살유전자 요법이라는 이론적 연관성만 있고, 이는 유전자 전달이 필요해 Penciclovir 단독 효과가 아닙니다. 또한 국내 제품은 외용 크림제이므로 전신 또는 장관 노출도 매우 제한적일 것으로 판단됩니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201908697 | 펜시비어크림(펜시클로버) | 흰색의 크림제 | 주식회사제뉴원사이언스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201908697/EE) | 유효 |

위 표는 허가 2건 중 1건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-penciclovir-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Penciclovir의 자료에는 허가 2건이 있고, 그중 1건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M093652]펜시클로버 | 1 |
| 업체 | 주식회사제뉴원사이언스 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-penciclovir-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
파스시올라증에 대한 임상시험과 문헌이 전혀 없고 근거 수준은 L5(모델 예측만 존재)입니다. 바이러스 표적에 의존하는 약물 특성상 흡충류 감염에 대한 기전적 타당성도 없어, 현 단계에서 진행하기는 어렵습니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기, 허가 적응증 원문) 확보 및 안전성 검토
- 상세한 작용 기전(MOA) 데이터 확보
- 파스시올라증에 대한 항기생충 활성을 확인하는 in vitro/전임상 근거
- 외용제 특성을 고려한 투여 경로 적합성 평가
- 더 타당한 예측 후보가 있는지 재검토 (예: 중피종 계열은 HSV-TK 자살유전자 요법 맥락에서 별도 검토 가능)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Denavir (penciclovir) prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=61229829-55a0-4d6f-a423-4b48a2b4d8e5) |
| 2026-12-01 | „외용 크림제로 시판“ → 허가 자료에 있음 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

