---
layout: default
title: Tenecteplase
parent: 모델 예측만 (L5)
nav_order: 724
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "TENECTEPLASE"
predicted_indications: ["congenital coronary artery anomaly", "coronary stenosis", "partial deletion of the short arm of chromosome 16", "beta-thalassemia with other manifestations", "hemolytic anemia due to glucophosphate isomerase deficiency", "pyropoikilocytosis, hereditary", "pyruvate kinase deficiency of red cells"]
description: "Tenecteplase: 예측 신규 적응증 Congenital coronary artery anomaly (근거 수준 L5). 기존 적응증: 성인 급성 허혈성 뇌졸중 (증상 발현 후 4.5 시간 이내에 적절한 영상기법(예, 두개골 CT 또는 출혈을…"
---

# Tenecteplase
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **7** 건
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

## Tenecteplase: Congenital coronary artery anomaly
{: .text-alpha }

## 한 문장 요약

Tenecteplase는 섬유소 특이적 조직 플라스미노겐 활성화제로, 한국 허가 자료에는 혈전 용해 목적의 주사제가 있습니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조).
이 예측을 직접 뒷받침하는 **임상시험은 0건**, **문헌도 0편**입니다.

<!-- review:begin kr-lic-20261201s-tenecteplase-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Tenecteplase는 섬유소 특이적 조직 플라스미노겐 활성화제로, 혈전 용해 목적의 주사제로 한국에서 허가되어 있습니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-tenecteplase-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 성인 급성 허혈성 뇌졸중 (증상 발현 후 4.5 시간 이내에 적절한 영상기법(예, 두개골 CT 또는 출혈을 민감하게 진단할 수 있는 다른 진단 영상방법)으로 두개 내 출혈이 없음을 확인 후 가능한 신속하게 투여한다. 치료효과는 시간-의존적이므로, 치료가 신속할수록 호전 가능성이… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202502617/EE)) |
| 예측 신규 적응증 | Congenital coronary artery anomaly |
| TxGNN 예측 점수 | 0.9961 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 2건) |
| 허가증 수 | 2건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Tenecteplase 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “테넥테플라제는 인간 조직 플라스미노겐 활성화제(tPA)의 변형된 형태로, 피브린에 결합하여 플라스미노겐을 플라스민으로 전환시킨다. 시험관 내 연구에서 피브린 존재 시 테넥테플라제 매개 플라스미노겐의 플라스민 전환은 피브린 부재 시의 전환에 비해 증가하는 것으로 나타났다.” 영어 원문: "Tenecteplase is a modified form of human tissue plasminogen activator (tPA) that binds to fibrin and converts plasminogen to plasmin. In the presence of fibrin, in vitro studies demonstrate that tenecteplase-mediated conversion of plasminogen to plasmin is increased relative to its conversion in the absence of fibrin." ([DailyMed: Tnkase (tenecteplase) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e647640d-c395-4b4b-a0be-1162f9c21d84), 버전 2025-12-15; 확인일 2026-11-19). 알려진 정보에 따르면 tenecteplase는 섬유소 특이적 조직 플라스미노겐 활성화제 계열로, 혈전의 섬유소를 분해해 막힌 혈관의 흐름을 회복시킵니다. 급성 ST 상승 심근경색의 혈전 용해 치료로 확립되어 있습니다.

후외측 심근경색은 같은 질환(관상동맥 혈전성 폐색)의 해부학적 하위 유형입니다. 따라서 높은 예측 점수는 기전상 그럴듯합니다. 다만 새로운 질환으로의 확장이라기보다 기존 용도의 세분화에 가깝고, 이 용어에 대해 제공된 시험이나 문헌은 없습니다.

후순위 예측 중에서는 **관상동맥 협착(coronary stenosis)**이 소규모 연구(관상동맥 내 저용량 tenecteplase의 타당성·안전성 연구 등)로 L3 수준의 근거를 가장 많이 확보했습니다. 다만 이는 고정된 죽상경화성 협착이 아닌 혈전성 폐색에 대한 보조 요법에 해당합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-tenecteplase-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Tenecteplase을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00148460](https://clinicaltrials.gov/study/NCT00148460) | Trial to Compare the Efficacy and Safety of a Single Bolus of TNK-tPA (Tenecteplase, Metalyse®) With Accelerated Infusion of Rt-PA (Alteplase, Actilys… | Phase 3 | Completed | 270 | Dongsan Medical Center · Chunnam University Hospital · Dong-A University Hospital 외 5곳 | 2001-03 – 2006-02 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-tenecteplase-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202502617 | 메탈라제주사25밀리그램(테넥테플라제) | 흰색 또는 연한 노랑색의 덩어리가 무색투명한 바이알에 들어있는 주사제로서… | 한국베링거인겔하임(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202502617/EE) | 유효 |

위 표는 허가 2건 중 1건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-tenecteplase-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Tenecteplase의 자료에는 허가 2건이 있고, 그중 1건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M098520]테넥테플라제 | 1 |
| 업체 | 한국베링거인겔하임(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-tenecteplase-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건의 상호작용이 확인되었으며, 일부 주요 항목은 다음과 같습니다.
  - **Major**: Abciximab, Apixaban, Betrixaban, Acalabrutinib, Avapritinib, Deferasirox, Ibritumomab tiuxetan, Tositumomab
  - **Moderate**: 아스피린, Ibuprofen, Ketorolac, Celecoxib, Aminocaproic acid, Omega-3 지방산, Fenfluramine, Dexfenfluramine, Sibutramine
  - 항응고제·항혈소판제·NSAID와의 병용 시 출혈 위험 증가에 유의해야 합니다.

그 외 경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
해당 용어에 대한 임상시험과 문헌이 없어 근거가 모델 예측(L5)에 그칩니다.

**진행하려면 필요한 것:**
- MFDS 허가사항(적응증, 경고, 금기) 확보 및 분석
- 작용 기전(MOA) 데이터 보완
- 기존 허가 적응증(급성 심근경색)에 후외측 심근경색이 이미 포함되는지 확인
- 재창출 가치가 있는 후보(예: 관상동맥 협착에서의 혈전성 병변 보조 요법)에 대한 추가 문헌 검토 및 임상시험 탐색

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Tnkase (tenecteplase) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e647640d-c395-4b4b-a0be-1162f9c21d84) |
| 2026-12-01 | „주사제로 허가되어 있음“ → 허가 자료에 있음 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

