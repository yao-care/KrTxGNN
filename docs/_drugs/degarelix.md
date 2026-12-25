---
layout: default
title: Degarelix
parent: 모델 예측만 (L5)
nav_order: 258
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Degarelix: 예측 신규 적응증 다모증 (hypertrichosis) (근거 수준 L5). 기존 적응증: 호르몬 의존성 진행성 전립선 암"
monitor_inn: "DEGARELIX"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "syndrome with a Dandy-Walker malformation as major feature", "malformation syndrome with odontal and/or periodontal component", "isolated genetic hair shaft abnormality", "allergic urticaria", "cold urticaria", "familial male-limited precocious puberty", "centra precocious puberty 1", "familial isolated trichomegaly"]
---

# Degarelix
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **10** 건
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

## 다모증 (hypertrichosis)
{: .text-alpha }

## 한 문장 요약

Degarelix는 GnRH 수용체 길항제로, 한국에서 퍼마곤주라는 제품명으로 허가되어 시판 중입니다. TxGNN 모델은 **다모증(hypertrichosis)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 지지하는 **임상시험은 0건, 문헌도 0편**입니다. 따라서 이 예측은 모델 기반 가설 수준이며, 실제 근거는 없습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 호르몬 의존성 진행성 전립선 암 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201306956/EE)) |
| 예측 신규 적응증 | 다모증 (hypertrichosis) |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Degarelix 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “데가렐릭스는 GnRH 수용체 길항제이다. 이는 뇌하수체 GnRH 수용체에 가역적으로 결합하여 생식샘자극호르몬의 분비를 감소시키고, 그 결과 테스토스테론의 분비를 감소시킨다.” 영어 원문: "Degarelix is a GnRH receptor antagonist. It binds reversibly to the pituitary GnRH receptors, thereby reducing the release of gonadotropins and consequently testosterone." ([DailyMed: Firmagon (degarelix) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ab11dd8a-0fd9-4013-89ab-e114557c7e4b), 버전 2024-01-30; 확인일 2026-11-19). 알려진 정보에 따르면 Degarelix는 GnRH 수용체 길항제로, LH/FSH 분비를 억제하여 테스토스테론과 하위 안드로겐을 낮춥니다.

다만 다모증은 일반적으로 안드로겐 의존성이 아니어서(안드로겐 의존성인 다모증 hirsutism과는 구별됨) 기전상 연관성은 약합니다. 0.9999라는 높은 점수는 TxGNN 모델(딥러닝)이 산출한 것으로, 모델이 학습한 관련 질환 간 유사성을 반영할 뿐 생물학적 근거는 아닙니다. 이를 뒷받침하는 임상시험이나 문헌은 없습니다.

참고로 상위 10개 예측 중 대부분(Ambras형 다모증, Dandy-Walker 기형 증후군, 모간 이상, 두드러기 등)도 기전적 근거나 임상 근거가 없습니다. 기전상 가장 그럴듯한 후보는 **중추성 성조숙증(순위 9, 점수 0.9967)**입니다. GnRH 축 차단이 이론적으로 타당하지만, 표준 치료는 이미 GnRH 작용제이고 소아 데이터가 없습니다. 가족성 남성 한정 성조숙증(순위 8)은 LH 수용체 활성화 변이가 원인이어서 상위 단계에서 작용하는 Degarelix로는 차단하기 어렵습니다.

<!-- review:begin kr-lt-20261225-degarelix-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Degarelix을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT04248621](https://clinicaltrials.gov/study/NCT04248621) | Androgen Deprivation Therapy on Bone Mineral Density Change in Prostate Cancer Patients | Phase 4 | Unknown | 164 | Department of Urology, Chungbuk National University, College of Medicine · Department of Urology, Kyungpook National University, School of Medicine · Department of Urology, Yeungnam University, College of Medicine 외 7곳 | 2020-01-23 – 2022-12-31 |
| [NCT01071915](https://clinicaltrials.gov/study/NCT01071915) | Efficacy and Safety of Degarelix One Month Dosing Regimen in Korean Patients With Prostate Cancer | Phase 3 | Completed | 157 | Kyoungbuk National University Hospital · Hallym University Sacred Heart Hospital · Pusan National University Yangsan Hospital 외 8곳 | 2010-03 – 2011-11 |
| [NCT01215513](https://clinicaltrials.gov/study/NCT01215513) | Long-Term Safety and Tolerability of Degarelix One-Month Dosing Regimen in Korean Patients | Phase 3 | Completed | 127 | Korea University Hospital · Seoul St. Mary's Hospital · Kyoungbuk National University Hospital 외 8곳 | 2010-09 – 2012-04 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 3건이 확인되었고 그중 3건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-degarelix-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201306956 | 퍼마곤주80밀리그램(데가렐릭스) | 흰색 또는 거의 흰색의 동결건조분말이 든 바이알 1개와 무색투명한 액이… | 한국페링제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201306956/EE) | 유효 |
| 201306959 | 퍼마곤주120밀리그램(데가렐릭스) | 흰색 또는 거의 흰색의 동결건조분말이 든 바이알 2개와 무색투명한 액이… | 한국페링제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201306959/EE) | 유효 |

<!-- licenses:end -->

두 제품 모두 한국페링제약(주)이 보유한 허가입니다.

<!-- review:begin kr-lic-20261124c-degarelix-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “두 제품 모두 한국페링제약(주)이 보유한 단일제 허가입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-degarelix-1 -->

<!-- review:begin kr-lf-20261225-degarelix-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Degarelix의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M256795]데가렐릭스 | 2 |
| 업체 | 한국페링제약(주) | 2 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-degarelix-1 -->

## 안전성 고려사항

- **관련 질환(지식 그래프 기반, 허가사항 아님)**: 긴QT증후군, 가족성 긴QT증후군, 토사드 드 포앙트(torsades de pointes), 간질환, 담낭질환, 칼륨 결핍증이 금기 관계로 연결되어 있습니다.
- **약물 상호작용**: 총 100건이 확인되었으며, 이 중 일부를 표시합니다. QT 연장과 관련된 약물이 많습니다.
  - **Major**: Cisapride, Dolasetron
  - **Moderate**: Famotidine, Loperamide, Bisacodyl, Clarithromycin, Levofloxacin, Ondansetron, Granisetron, Palonosetron 및 여러 하제(Lactulose, Magnesium citrate 등)
  - **Minor**: Metronidazole
- 이 밖에 Degarelix 자체에서 주사 부위 반응과 과민반응이 나타날 수 있어, 두드러기 예측에는 불리한 요소입니다.

허가사항의 경고 및 금기 항목은 확인되지 않았으므로 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
상위 예측 모두 임상시험과 문헌 근거가 없는 L5 수준이며, 1순위인 다모증은 기전상 연관성도 약합니다. QT 연장 관련 안전성 우려도 있어 현 시점에서 진행할 근거가 부족합니다.

**진행하려면 필요한 것:**
- 허가 문서(MFDS 첨부문서)의 적응증, 경고, 금기 정보 확보
- 상세한 작용 기전(MOA) 데이터 확보
- 다모증과 안드로겐 억제 사이의 병태생리적 연관성에 대한 전임상 또는 문헌 근거
- 기전상 가장 타당한 중추성 성조숙증은 별도 연구 질문으로 검토(소아 안전성·제형 적합성 포함)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Firmagon (degarelix) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ab11dd8a-0fd9-4013-89ab-e114557c7e4b) |
| 2026-11-24 | 단일·복합 표기: “두 제품 모두 한국페링제약(주)이 보유한 단일제 허가입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 3건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

