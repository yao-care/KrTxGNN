---
layout: default
title: Guselkumab
parent: 모델 예측만 (L5)
nav_order: 397
evidence_level: L5
indication_count: 8
monitor_inn: "Guselkumab"
predicted_indications: ["drug-induced osteoporosis", "severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "renal osteodystrophy", "congenital hypotrichosis with juvenile macular dystrophy", "primary release disorder of platelets", "Glanzmann thrombasthenia", "non-renal secondary hyperparathyroidism"]
last_modified_at: 2026-11-24
description: "Guselkumab: 예측 신규 적응증 약물 유발 골다공증 (drug-induced osteoporosis) (근거 수준 L5). 기존 적응증: 1. 판상 건선 광선 요법 또는 전신치료요법을 필요로 하는 중등도에서 중증의 성인 판상 건선의 치료 2…"
---

# Guselkumab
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

## Guselkumab: IL-23 억제 단클론항체 → 약물 유발 골다공증 (drug-induced osteoporosis)
{: .text-alpha }

## 한 문장 요약

Guselkumab은 IL-23를 표적으로 하는 유전자재조합 단클론항체 주사제입니다.
TxGNN 모델은 **약물 유발 골다공증(drug-induced osteoporosis)**에 효과가 있을 수 있다고 예측하지만, 현재 이 방향을 직접 지지하는 **임상시험은 0건**, **문헌도 0편**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 판상 건선 광선 요법 또는 전신치료요법을 필요로 하는 중등도에서 중증의 성인 판상 건선의 치료 2. 손발바닥 농포증 보편적인 치료에 반응이 불충분한 중등도에서 중증의 성인 손발바닥 농포증의 치료 3. 건선성 관절염 이전에 DMARDs(disease-modifying… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202104066/EE)) |
| 예측 신규 적응증 | 약물 유발 골다공증 (drug-induced osteoporosis) |
| TxGNN 예측 점수 | 0.9984 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 3건 / 전체 3건) |
| 허가증 수 | 3건 (유효 3건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Guselkumab 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “구셀쿠맙은 인터루킨 23(IL-23)의 p19 소단위에 선택적으로 결합하여 IL-23 수용체와의 상호작용을 억제하는 인간 단클론 IgG1λ 항체이다. IL-23은 정상적인 염증 및 면역 반응에 관여하는 자연 발생 사이토카인이다.” 영어 원문: "Guselkumab is a human monoclonal IgG1λ antibody that selectively binds to the p19 subunit of interleukin 23 (IL-23) and inhibits its interaction with the IL-23 receptor. IL-23 is a naturally occurring cytokine that is involved in normal inflammatory and immune responses." ([DailyMed: Tremfya (guselkumab) prescribing information, Janssen Biotech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6dc9ae-1c4c-42d9-87aa-c315ecc51b56), 버전 2026-10-20; 확인일 2026-11-19). Guselkumab은 IL-23 신호 경로를 억제하는 단클론항체로 알려져 있으며, IL-23/IL-17 축은 뼈 재형성과 이론적으로 연관될 수 있습니다.

그러나 글루코코르티코이드 등 약물로 인한 골소실에 guselkumab이 효과가 있다는 직접 근거는 제공된 데이터에 없습니다. 이 예측은 현 단계에서 모델 점수에만 의존합니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202104066 | 트렘피어원프레스오토인젝터주(구셀쿠맙,유전자재조합) | 무색 내지 노란 빛을 띠는 갈색의 투명 내지 유백광의 액이 든 무색투명한… | (주)한국얀센 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202104066/EE) | 유효 |
| 201801604 | 트렘피어프리필드시린지주(구셀쿠맙,유전자재조합) | 무색 내지 노란 빛을 띄는 갈색의 투명 내지 유백광의 액이 무색투명한 프… | (주)한국얀센 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201801604/EE) | 유효 |
| 202502173 | 트렘피어정맥주사(구셀쿠맙, 유전자재조합) | 무색 내지 노란 빛을 띄는 갈색의 투명 내지 유백광의 액이 무색투명한 유… | (주)한국얀센 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202502173/EE) | 유효 |

<!-- licenses:end -->

## 안전성 고려사항

- **약물 상호작용**: 조회된 상호작용은 총 100건이며, 그중 일부는 다음과 같습니다.
  - **Major**: Adalimumab
  - **Moderate**: Simvastatin, Apixaban, Warfarin, Rivaroxaban, Dicoumarol, Lidocaine, Hydrocodone, Theophylline, Roflumilast, Aminophylline, Oxtriphylline, Tacrolimus, Fentanyl, Nifedipine, 파상풍 톡소이드 항원
  - **Minor**: 아연 제제(Zinc sulfate, acetate, gluconate, chloride)

주요 경고와 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 약물 유발 골다공증에 대한 임상시험과 문헌이 모두 없어 근거 수준이 L5(모델 예측만 존재)입니다.
- IL-23 억제와 약물 유발 골소실 사이의 기전적 연결도 입증되지 않았습니다.

**진행하려면 필요한 것:**
- 약물 유발 골다공증과 IL-23/IL-17 축의 관련성을 다루는 전임상 및 기전 연구
- 허가사항(경고, 금기)의 확인과 안전성 검토
- 상세한 작용 기전(MOA) 데이터 확보
- 한국 시판 상태(허가 유지 여부) 확인
- 골 관련 평가변수를 포함한 임상 연구 설계 검토

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Tremfya (guselkumab) prescribing information, Janssen Biotech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6dc9ae-1c4c-42d9-87aa-c315ecc51b56) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

