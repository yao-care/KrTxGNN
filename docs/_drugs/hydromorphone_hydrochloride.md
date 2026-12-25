---
layout: default
title: Hydromorphone Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 486
evidence_level: L5
indication_count: 6
drugbank_id: DB00327
monitor_inn: "Hydromorphone"
predicted_indications: ["pharyngitis", "allergic urticaria", "nasal cavity disease", "acute laryngopharyngitis", "headache disorder", "trigeminal autonomic cephalalgia"]
last_modified_at: 2026-12-19
description: "Hydromorphone Hydrochloride: 예측 신규 적응증 인두염 (pharyngitis) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Hydromorphone Hydrochloride
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **6** 건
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

## Hydromorphone Hydrochloride: 인두염 (pharyngitis)
{: .text-alpha }

## 한 문장 요약

Hydromorphone Hydrochloride는 mu-오피오이드 수용체 작용제로 진통 효과를 나타내는 약물입니다.
TxGNN 모델은 **인두염(pharyngitis)**에 효과가 있을 수 있다고 예측했으나, 인두염 자체를 직접 연구한 임상시험이나 문헌은 없습니다.
편도절제술 후 통증을 다룬 **3건의 임상시험**만 간접적으로 관련되어 있어 근거 수준은 낮습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200210692/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200308472/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200210689/EE) |
| 예측 신규 적응증 | 인두염 (pharyngitis) |
| TxGNN 예측 점수 | 0.9981 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 3건 / 전체 3건) |
| 허가증 수 | 3건 (유효 3건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Hydromorphone Hydrochloride 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “히드로모르폰은 완전 오피오이드 작용제이며 뮤-오피오이드 수용체에 상대적으로 선택적이나, 고용량에서는 다른 오피오이드 수용체에도 결합할 수 있다. 히드로모르폰의 주된 치료 작용은 진통이다.” 영어 원문: "Hydromorphone is a full opioid agonist and is relatively selective for the mu-opioid receptor, although it can bind to other opioid receptors at higher doses. The principal therapeutic action of hydromorphone is analgesia." ([DailyMed: Dilaudid (hydromorphone hydrochloride) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9eebd88a-5632-460f-b7b6-26c8a180540d), 버전 2026-07-15; 확인일 2026-12-19). 일반적으로 hydromorphone은 mu-오피오이드 수용체에 작용하여 통증 신호 전달을 억제하는 진통제입니다.

연결된 임상시험은 모두 소아 편도절제술 후 통증 조절에 관한 것입니다. 인두 부위의 통증을 줄이는 증상 완화와 관련될 수는 있으나, 감염이나 염증 자체를 치료하는 질병 조절 효과는 아닙니다. 따라서 높은 예측 점수는 인후 및 통증 관련 질환과의 연관성을 반영한 것일 가능성이 크며, 실제 치료 효과를 의미한다고 보기 어렵습니다.

## 임상시험 근거

인두염을 직접 대상으로 한 시험은 없으며, 아래는 편도절제술 후 통증 관리 시험입니다.

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT04230681](https://clinicaltrials.gov/study/NCT04230681) | Early Phase 1 | 완료 | 189 | 소아 편도절제술 후 통증에서 hydromorphone과 fentanyl 비교 |
| [NCT06576830](https://clinicaltrials.gov/study/NCT06576830) | Phase 4 | 모집 중 | 440 | 소아 편도절제술에서 수술 중 methadone과 단기 작용 오피오이드(fentanyl/hydromorphone) 비교 |
| [NCT05244226](https://clinicaltrials.gov/study/NCT05244226) | Phase 2 | 완료 | 66 | 편도절제술 후 통증에서 methadone과 단기 작용 오피오이드 비교 (파일럿) |

<!-- review:begin kr-lt-20261225-hydromorphone_hydrochloride-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Hydromorphone Hydrochloride을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01621100](https://clinicaltrials.gov/study/NCT01621100) | Study to Evaluate Effectiveness and Tolerability of OROS Hydromorphone for Cancer Pain Treatment in Korean Patients | Phase 4 | Completed | 106 | Cheonan · Cheongju-si · Daejeon 외 3곳 | 2011-12 – 2012-09 |
| [NCT02084355](https://clinicaltrials.gov/study/NCT02084355) | Study of Opioid Rotation Versus Opioid Escalation in Patients With Moderate to Severe Cancer Pain | Phase 3 | Unknown | 136 | Gyeongsang National University Hospital | 2014-04 – 2016-01 |
| [NCT02461056](https://clinicaltrials.gov/study/NCT02461056) | Synergistic Effect of Ibuprofen and Hydromorphone for Postoperative Pain | N/A | Completed | 90 | Samsung medical center | 2014-06 – 2014-07 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 3건이 확인되었고 그중 3건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-hydromorphone_hydrochloride-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200210689 | 딜리드정2밀리그램(히드로모르폰염산염) | 주황색의 원형 정제 | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200210689/EE) | 유효 |
| 200210692 | 딜리드주1밀리그람(히드로모르폰염산염) | 무색투명한 용액이 든 갈색 앰플 | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200210692/EE) | 유효 |
| 200308472 | 딜리드주2밀리그람(히드로모르폰염산염) | 무색투명한 용액이 든 갈색 앰플 | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200308472/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-hydromorphone_hydrochloride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Hydromorphone Hydrochloride의 자료에는 허가 3건이 있고, 그중 3건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M247991]히드로모르폰염산염 | 3 |
| 업체 | 하나제약(주) | 3 |
| 제형 구성 | 단일제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 3건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-hydromorphone_hydrochloride-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
인두염을 직접 연구한 임상시험과 문헌이 없고, 연결된 시험은 모두 수술 후 통증 조절에 관한 것입니다. 오피오이드는 호흡 억제와 의존성 위험이 있어, 인두염의 질병 치료 목적으로 뒷받침할 근거가 부족합니다.

**진행하려면 필요한 것:**
- 인두염 환자를 직접 대상으로 한 임상시험 또는 문헌
- 증상 완화(통증 조절)와 질병 치료 목적의 구분 및 목표 설정
- 허가사항(경고, 금기)과 작용 기전 데이터 확보

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Dilaudid (hydromorphone hydrochloride) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9eebd88a-5632-460f-b7b6-26c8a180540d) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 3건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 3건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

