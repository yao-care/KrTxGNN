---
layout: default
title: Dactinomycin
parent: 모델 예측만 (L5)
nav_order: 247
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Dactinomycin: 예측 신규 적응증 재발-완화형 다발성 경화증 (Relapsing-Remitting Multiple Sclerosis) (근거 수준 L5). 기존 적응증: 윌름즈종양, 융모상피종, 파괴성포상기태, 횡문근육종, 고환종양, 유잉육종, 포도상육종(방사선 요법과 병용시…"
monitor_inn: "DACTINOMYCIN"
predicted_indications: ["relapsing-remitting multiple sclerosis", "liver sarcoma", "upper aerodigestive tract neoplasm", "head and neck cancer"]
---

# Dactinomycin
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **4** 건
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

## Dactinomycin: 항종양 치료 적응증에서 재발-완화형 다발성 경화증으로
{: .text-alpha }

## 한 문장 요약

Dactinomycin은 DNA에 끼어들어 전사를 억제하는 세포독성 항종양제로, 한국에서는 항종양 치료 목적으로 허가되어 있습니다.
TxGNN 모델은 **재발-완화형 다발성 경화증(Relapsing-Remitting Multiple Sclerosis)**에 효과가 있을 수 있다고 예측하지만, 이 예측을 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다. 컴퓨터 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 윌름즈종양, 융모상피종, 파괴성포상기태, 횡문근육종, 고환종양, 유잉육종, 포도상육종(방사선 요법과 병용시 좋은 효과를 나타낼 수 있다.) ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199201598/EE)) |
| 예측 신규 적응증 | 재발-완화형 다발성 경화증 (Relapsing-Remitting Multiple Sclerosis) |
| TxGNN 예측 점수 | 0.9958 |
| 근거 수준 | L5 (모델 예측만 있음) |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Dactinomycin 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “닥티노마이신은 DNA에 결합하여 RNA 합성을 억제하는 세포독성 악티노마이신이다. 닥티노마이신의 세포독성 활성은 여러 인간 암의 동물 모델에서 입증되었다.” 영어 원문: "Dactinomycin is a cytotoxic actinomycin that binds DNA and inhibits RNA synthesis. The cytotoxic activity of dactinomycin has been demonstrated in animal models of different human cancers." ([DailyMed: dactinomycin prescribing information, Eugia US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5da55538-2602-4704-a9da-603c9f7ff7dc), 버전 2024-06-18; 확인일 2026-11-19). 일반적으로 알려진 바에 따르면 Dactinomycin은 DNA 삽입(intercalation)을 통해 전사를 억제하는 세포독성 항종양제입니다. 빠르게 분열하는 종양세포를 겨냥하는 약이며, 골수억제와 간독성 같은 전신 독성이 뚜렷합니다.

다발성 경화증은 면역 매개 중추신경계 탈수초 질환입니다. 이 약의 기존 적응증인 종양 치료와는 질환 특성이 크게 다릅니다. 현재 자료에서는 두 질환을 잇는 기전적 연결고리를 뒷받침할 근거가 없습니다. 0.9958이라는 높은 예측 점수는 TxGNN 모델(딥러닝)이 산출한 값으로, 모델이 관련 질환 사이에서 학습한 유사성을 반영할 수 있으나 생물학적 근거는 아닙니다. 임상시험과 문헌 근거가 전혀 없으므로 약리학적 타당성을 별도로 검증해야 합니다.

참고로 같은 모델이 예측한 다른 후보 중에는 횡문근육종(rhabdomyosarcoma) 계열 질환이 여럿 있습니다. Dactinomycin은 이들 질환의 표준 복합 화학요법(VAC/VA)에 포함되는 약입니다. 다발성 경화증보다 기전적 타당성이 훨씬 높습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-dactinomycin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Dactinomycin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01535053](https://clinicaltrials.gov/study/NCT01535053) | Dactinomycin or Methotrexate in Treating Patients With Low-Risk Gestational Trophoblastic Neoplasia | Phase 3 | Completed | 57 | Samsung Medical Center · Catholic University of Korea-Seoul Saint Mary's Hospital · Seoul National University Bundang Hospital 외 5곳 | 2012-06-18 – 2020-07-17 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-dactinomycin-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199201598 | 한국유나이티드닥티노마이신주(수출용) | 황색-밝은 홍색의 동결건조 가루가 든 바이알 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199201598/EE) | 유효 |
| 202005256 | 한국유나이티드닥티노마이신주 | 황색-밝은 홍색의 동결건조 가루가 든 갈색 바이알 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202005256/EE) | 유효 |

<!-- licenses:end -->

두 허가 모두 한국유나이티드제약(주)의 제품입니다(허가 건수와 상태는 빠른 개요와 위 표 참조).

<!-- review:begin kr-lic-20261124c-dactinomycin-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “두 허가 모두 한국유나이티드제약(주)의 단일 성분 제품이며 현재 유효합니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-dactinomycin-1 -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 약물 (항종양 항생제 계열, DNA 삽입 및 전사 억제) |
| 골수억제 위험 | 높음. 지식그래프에 호중구감소증, 혈소판감소증, 백혈구감소증, 빈혈, 재생불량성 빈혈, 무과립구증이 금기 관련 질환으로 연결되어 있음 |
| 구토 유발성 등급 | 고 (일반적인 항암제 분류 기준) |
| 모니터링 항목 | CBC(분획 포함), 간기능, 신기능, 전해질 |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요. 조제와 투여 시 방호 장비를 사용하고, 정맥 투여 시 약물 유출에 주의 |

<!-- review:begin kr-lf-20261225-dactinomycin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Dactinomycin의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M085416]닥티노마이신 | 2 |
| 업체 | 한국유나이티드제약(주) | 2 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-dactinomycin-1 -->

## 안전성 고려사항

- **지식그래프 기반 금기 관련 질환** (허가사항 문구가 아님): 간 질환, 담낭 질환, 혈소판감소증, 호중구감소증, 무과립구증, 빈혈, 대적혈구성 빈혈, 백혈구감소증, 특발성 재생불량성 빈혈, 재생불량성 빈혈, 수두-대상포진 감염, 대상포진, 간정맥 혈전증, 버드-키아리 증후군
- **약물 상호작용** (총 100건 중 상위 조회분):
  - 주요(Major): Deferiprone, Samarium (153Sm) lexidronam
  - 중등도(Moderate): Palifermin, Strontium chloride Sr-89, Fostamatinib, Mercaptopurine, Roflumilast, Chloramphenicol
  - 경미(Minor): Levofloxacin
- **문헌상 안전성 신호**: Dactinomycin 병용 요법(VAC)에서 간 독성(hepatopathy)이 보고되어 있으며, 나이가 위험 요인으로 지적되었습니다.

허가사항의 경고 및 금기 항목은 별도로 확인하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
다발성 경화증에 대해서는 임상시험도 문헌도 없고 기전적 연결고리도 확인되지 않아, 모델 예측만 존재하는 L5 단계입니다. 이 약은 골수억제와 간독성이 뚜렷한 세포독성 항종양제여서 만성 면역매개 질환에 쓰기에는 위험·이익 균형 면에서 불리합니다.

**진행하려면 필요한 것:**
- 허가 문서(첨부문서)에서 적응증, 경고, 금기 정보를 확보
- 상세한 작용 기전(MOA) 데이터를 확보하고, 다발성 경화증과의 기전적 연결 가능성을 검토
- 다발성 경화증 관련 전임상 연구와 문헌 검색을 보강
- 같은 모델이 예측한 횡문근육종 계열 질환처럼 기전적 타당성이 높은 후보를 우선 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: dactinomycin prescribing information, Eugia US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5da55538-2602-4704-a9da-603c9f7ff7dc) |
| 2026-11-24 | 단일·복합 표기: “두 허가 모두 한국유나이티드제약(주)의 단일 성분 제품이며 현재 유효합니…” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

