---
layout: default
title: Oxybutynin
parent: 모델 예측만 (L5)
nav_order: 570
drugbank_id: DB01062
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Oxybutynin: 예측 신규 적응증 하지불안증후군 (Restless Legs Syndrome) (근거 수준 L5). 기존 적응증: 비억제성 반사신경성 방광에 기인한 불안정한 방광상태의 빈뇨, 절박뇨, 요실금"
monitor_inn: "OXYBUTYNIN"
predicted_indications: ["restless legs syndrome", "gastroduodenitis", "peptic ulcer disease"]
---

# Oxybutynin
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **3** 건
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

## Oxybutynin: 과민성 방광 계열 항무스카린제에서 하지불안증후군으로
{: .text-alpha }

## 한 문장 요약

Oxybutynin은 항무스카린 작용과 평활근 직접 진경 작용을 가진 약물로, 한국에서 정제와 패취제 형태로 허가되어 있습니다.
TxGNN 모델은 **하지불안증후군(Restless Legs Syndrome)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다.
이 예측은 모델 점수에만 근거하며, 기전상으로도 직관적이지 않아 보류(Hold)를 권고합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 비억제성 반사신경성 방광에 기인한 불안정한 방광상태의 빈뇨, 절박뇨, 요실금 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200902710/EE)) |
| 예측 신규 적응증 | 하지불안증후군 (Restless Legs Syndrome) |
| TxGNN 예측 점수 | 0.9974 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 3건 / 전체 4건) |
| 허가증 수 | 4건 (유효 3건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Oxybutynin 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “옥시부티닌은 방광 평활근을 이완시킨다. 옥시부티닌염산염은 평활근에 직접적인 진경 효과를 나타내며 평활근에 대한 아세틸콜린의 무스카린성 작용을 억제한다. 골격근 신경근 접합부 또는 자율신경절에서는 차단 효과(항니코틴성 효과)가 나타나지 않는다.” 영어 원문: "Oxybutynin relaxes bladder smooth muscle. Oxybutynin chloride exerts a direct antispasmodic effect on smooth muscle and inhibits the muscarinic action of acetylcholine on smooth muscle. No blocking effects occur at skeletal neuromuscular junctions or autonomic ganglia (antinicotinic effects)." ([DailyMed: Oxybutynin Chloride Extended Release (oxybutynin chloride) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b5653b7e-1e3b-4da3-b3a2-33318f448c67), 버전 2026-11-11; 확인일 2026-11-19). 알려진 정보에 따르면, Oxybutynin은 M1/M3 수용체에 선택성을 보이는 항무스카린제이며 평활근에 직접적인 진경 작용도 가집니다.

그러나 하지불안증후군은 일반적으로 도파민 기능 이상과 철 대사 이상에 연관된 질환입니다. 항무스카린 작용이 이 경로와 연결된다는 근거는 현재 데이터에서 확인되지 않습니다. 오히려 항콜린제는 진정이나 수면 방해를 일으켜 증상을 악화시킬 수 있어, 이 예측은 생물학적으로 직관적이지 않습니다.

TxGNN 점수는 매우 높지만, 기존 적응증과 신규 적응증 사이의 연관성은 아직 평가되지 않았습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-oxybutynin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Oxybutynin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01557244](https://clinicaltrials.gov/study/NCT01557244) | A Study To Find Out How Fesoterodine Works In Children Aged 6 To 17 Years With Bladder Overactivity Caused By A Neurological Condition | Phase 3 | Completed | 181 | Pusan National University Yangsan Hospital · Korea University Guro Hospital · Seoul National University Hospital 외 3곳 | 2012-07-02 – 2020-02-13 |
| [NCT06181591](https://clinicaltrials.gov/study/NCT06181591) | A Trial Evaluating the Clinical Efficacy and Safety of Hibero SR (Mirabegron) 50 mg and Ditropan (Oxybutynin Chloride) 10 mg in Children Between 5 and… | Phase 2 | Unknown | 44 | Seoul National University Hospital | 2024-04-01 – 2025-04-15 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-oxybutynin-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198600437 | 동화디트로판정(옥시부티닌염산염) | 담청색의 원형정제. | 동화약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198600437/EE) | 유효 |
| 200902710 | 유로티닌정(옥시부티닌염산염)(수출용) | 청색의 원형정제 | (주)유영제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200902710/EE) | 유효 |
| 201506765 | 오부틴정(옥시부티닌염산염)(수출용) | 담청색의 원형정제 | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201506765/EE) | 유효 |
| 202302260 | 신신옥시부티닌패취36mg(옥시부티닌)(수출용) | 모서리가 둥근 직사각형 형태의 39㎠크기의 반투명한 패취제 | 신신제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202302260/EE) | 취하 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-oxybutynin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Oxybutynin의 자료에는 허가 4건이 있고, 그중 3건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M246163]옥시부티닌염산염 | 3 |
| 업체 | (주)유영제약 | 1 |
| 업체 | 한림제약(주) | 1 |
| 업체 | 동화약품(주) | 1 |
| 제형 구성 | 단일제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 3건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-oxybutynin-1 -->

## 안전성 고려사항

- **금기 (지식 그래프 기반 참고 정보, 허가사항 문구 아님)**: 폐쇄각 녹내장, 중증근무력증, 마비성 장폐색 및 장폐색, 독성 거대결장, 궤양성 대장염 등 염증성 장질환, 방광경부 폐색, 양성 전립선비대증, 위식도역류질환 및 식도염, 열공 탈장, 갑상선기능항진증, 관상동맥질환, 심장 전도 질환, 고혈압, 신장 및 간 질환, 담낭 질환
- **약물 상호작용**: 총 100건이 확인되었으며, 일부를 아래에 정리합니다.
  - 주요(Major): 염화칼륨, 시트르산칼륨
  - 중등도(Moderate): 다른 항콜린제(Atropine, Hyoscyamine, Glycopyrronium, Dicyclomine, Trospium, Propantheline 등), 오피오이드(Morphine, Opium), Loperamide, Metoclopramide, Aprepitant, Eluxadoline, Pramlintide

허가사항의 경고 및 주의사항 원문은 이번에 확보되지 않았으므로 허가사항을 직접 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
근거가 모델 예측(L5)뿐이며 임상시험과 문헌이 전혀 없습니다. 하지불안증후군의 병태생리(도파민, 철 대사)와 항무스카린 작용 사이의 기전적 연결도 확인되지 않고, 항콜린제가 증상을 악화시킬 가능성까지 있습니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기) 원문 확보 및 파싱
- 상세한 작용 기전(MOA) 데이터 확보
- 항무스카린 작용과 하지불안증후군을 연결하는 기전 근거 또는 전임상 연구
- 관련 임상시험 및 문헌 검색 재수행
- 참고: 같은 약물의 예측 순위 2위(위십이지장염)와 3위(소화성 궤양)도 현재 L5/L4 수준이며 보류 상태입니다. 3위의 경우 역류성 식도염 유발 보고(1990)가 상부 위장관 사용에 대한 안전성 신호로 확인되었습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Oxybutynin Chloride Extended Release (oxybutynin chloride) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b5653b7e-1e3b-4da3-b3a2-33318f448c67) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 3건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

