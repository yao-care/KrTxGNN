---
layout: default
title: Rocuronium
parent: 모델 예측만 (L5)
nav_order: 663
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Rocuronium: 예측 신규 적응증 편두통 (Migraine disorder) (근거 수준 L5). 기존 적응증: 1. 연속마취유도 또는 빠른연속마취유도(RSI)를 하는 동안 기관삽관을 돕고 수술 중 골격근 이완을…"
monitor_inn: "Rocuronium"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "cauda equina syndrome", "atrophoderma vermiculata", "ulerythema ophryogenesis", "obsolete neurogenic bladder (disease)", "irritable bowel syndrome", "sciatic neuropathy", "headache disorder"]
---

# Rocuronium
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **9** 건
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

## Rocuronium: 신경근 차단에서 편두통으로?
{: .text-alpha }

## 한 문장 요약

Rocuronium은 비탈분극성 신경근 차단제로, 마취 시 근이완을 위해 주사제로 사용되는 약물입니다. TxGNN 모델은 **편두통(migraine disorder)**에 효과가 있을 수 있다고 예측했지만, 이 예측을 직접 뒷받침하는 임상시험이나 문헌은 없습니다. 근거 수준은 **L5(모델 예측만 있음)**이며, 기전상 연관성도 확인되지 않았습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 연속마취유도 또는 빠른연속마취유도(RSI)를 하는 동안 기관삽관을 돕고 수술 중 골격근 이완을 유도하기 위한 전신마취시의 보조제 2. 중환자실(ICU)에서 기관삽관과 기계적 환기를 돕기 위한 보조제 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201108958/EE)) |
| 예측 신규 적응증 | 편두통 (Migraine disorder) |
| TxGNN 예측 점수 | 0.9990 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 11건 / 전체 11건) |
| 허가증 수 | 11건 (유효 11건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

Rocuronium은 신경근접합부의 니코틴성 아세틸콜린 수용체를 경쟁적으로 차단하는 비탈분극성 신경근 차단제입니다. 현재 상세한 작용 기전 데이터는 별도로 수집되지 않았으며, 위 내용은 일반적으로 알려진 약리 정보입니다.

편두통의 병태생리는 CGRP, 삼차신경혈관 활성화, 피질 확산성 억제와 관련이 있고, rocuronium의 작용 기전과는 직접적인 연결고리가 없습니다. 이론적으로는 두개주위 근육 긴장을 줄일 가능성을 생각해 볼 수 있으나, 이는 추측일 뿐 데이터로 뒷받침되지 않습니다. 또한 치료 용량에서 혈액뇌장벽을 의미 있게 통과하지 못하므로 중추신경계 작용도 기대하기 어렵습니다.

따라서 0.9990에 가까운 높은 점수는 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성을 반영한 것일 수 있으며, 생물학적 근거는 아닙니다. 같은 편두통 계열의 다른 예측(뇌간 조짐 편두통 등)과 두통 질환도 같은 맥락으로 해석됩니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT01431326](https://clinicaltrials.gov/study/NCT01431326) | N/A | 완료 | 3,520 | 소아에서 표준 치료로 투여된 연구 미진 약물의 약동학 조사. 편두통 효능을 평가하는 설계가 아니며 관련성 낮음(C등급) |

## 문헌 근거

편두통에 대한 직접 문헌은 없습니다. 아래는 상위 예측 중 하나인 두통 질환(headache disorder)에서 확인된 간접 문헌입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [23812022](https://pubmed.ncbi.nlm.nih.gov/23812022/) | 2014 | 임상 연구(마취/ECT) | The journal of ECT | 전기경련요법 후 근육통·두통에 대해 succinylcholine과 rocuronium-sugammadex를 비교. 두통 치료제로서의 평가가 아님 |
| [24196089](https://pubmed.ncbi.nlm.nih.gov/24196089/) | 2013 | Case report | Pediatric emergency care | 두개내압 상승 소아의 신속 순차 삽관 사례. 두통 치료와 무관 |

<!-- review:begin kr-lt-20261225-rocuronium-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Rocuronium을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02642367](https://clinicaltrials.gov/study/NCT02642367) | Stylet Use for McGrath Videolaryngoscope | Phase 4 | Completed | 140 | Ajou University Hospital | 2016-01 – 2016-05 |
| [NCT02036827](https://clinicaltrials.gov/study/NCT02036827) | The Effect of Deep Neuromuscular Blockade on Postoperative Shoulder Tip Pain After Laparoscopic Cholecystectomy | Phase 4 | Completed | 108 | Gangnam severance hospital | 2013-12 – 2015-01 |
| [NCT03039543](https://clinicaltrials.gov/study/NCT03039543) | Neuromuscular Blockade During Transurethral Resection of Bladder Cancer | Phase 4 | Completed | 108 | Seoul National University Bundang Hospital | 2017-06-01 – 2017-11-10 |
| [NCT02724111](https://clinicaltrials.gov/study/NCT02724111) | Effect of Neuromuscular Blockade on Operating Conditions and Overall Satisfaction During Spinal Surgery | Phase 4 | Completed | 90 | Korea University Guro Hospital | 2016-05-15 – 2017-02-16 |
| [NCT03060707](https://clinicaltrials.gov/study/NCT03060707) | Continuous Infusion Versus Intermittent Bolus Injection of Rocuronium | Phase 4 | Unknown | 70 | SNUH | 2017-03-23 – 2018-03 |
| [NCT02185339](https://clinicaltrials.gov/study/NCT02185339) | Effects of Deep Neuromuscular Blockade on Intraoperative Respiratory Mechanics | Phase 4 | Completed | 61 | Seoul St. Mary's Hospital | 2014-07 – 2015-01 |
| [NCT02778945](https://clinicaltrials.gov/study/NCT02778945) | Neuromuscular Blockade for Optimising Surgical Conditions During Spinal Surgery | Phase 4 | Unknown | 60 | Yeouido St. Mary's Hospital | 2016-09-01 – 2019-05-01 |
| [NCT02790164](https://clinicaltrials.gov/study/NCT02790164) | Continuous NMB in PCAS | Phase 2 | Completed | 81 | Seoul St. Mary's Hospital | 2016-05 |
| [NCT02400931](https://clinicaltrials.gov/study/NCT02400931) | The Necessity of Routine Mask Ventilation in Adults | N/A | Completed | 288 | Department of Anesthesiology and Pain Medicine, Yonsei University College of Medicine | 2015-04-28 – 2015-11-23 |
| [NCT05453929](https://clinicaltrials.gov/study/NCT05453929) | Deep Neuromuscular Block on Postoperative Delirium in Lumbar Surgery | N/A | Completed | 230 | Seok Kyeong Oh | 2021-09-16 – 2025-01-02 |
| [NCT03391700](https://clinicaltrials.gov/study/NCT03391700) | Effect of Intraoperative Muscle Relaxation Depth on Postoperative Sore Throat and Hoarseness After General Anesthesia | N/A | Unknown | 206 | Jee-Eun Chang | 2017-08-01 – 2019-08-14 |
| [NCT01035021](https://clinicaltrials.gov/study/NCT01035021) | Neuromuscular Block in Laryngeal Mask Airway(LMA) Insertion | N/A | Completed | 160 | Seoul National University Bundang Hospital | 2009-06 – 2010-04 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 32건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-rocuronium-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201108958 | 로큐니움주사(로쿠로늄브롬화물) | 무색 내지 미색의 투명한 액이 들어있는 무색 투명한 바이알 | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201108958/EE) | 유효 |
| 202300447 | 로큐바주(로쿠로늄브롬화물수화물) | 무색 내지 미색의 투명한 액이 무색 투명한 바이알에 든 주사제 | (주)새한제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202300447/EE) | 유효 |
| 201205961 | 로카론주(로쿠로늄브롬화물) | 무색 내지 미색의 투명한 액이 들어있는 무색 투명한 바이알 | 이연제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201205961/EE) | 유효 |
| 201102622 | 로큐론주(로쿠로늄브롬화물) | 무색 내지 미색의 투명한 액이 들어있는 갈색 바이알 | 명문제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201102622/EE) | 유효 |
| 202008328 | 로니움주사(로쿠로늄브롬화물) | 무색 내지 미색의 투명한 액이 무색투명한 바이알에 든 주사제 | 동국제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202008328/EE) | 유효 |

위 표는 허가 11건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-rocuronium-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Rocuronium의 자료에는 허가 11건이 있고, 그중 11건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M255024]로쿠로늄브롬화물 | 10 |
| 주성분 (MFDS 원문) | [M246314]로쿠로니움브롬화물 | 1 |
| 업체 | 하나제약(주) | 1 |
| 업체 | (주)새한제약 | 1 |
| 업체 | 이연제약(주) | 1 |
| 업체 | 명문제약(주) | 1 |
| 업체 | 동국제약(주) | 1 |
| 업체 | 그 밖에 6종 | 6 |
| 제형 구성 | 단일제 | 11 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 11건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-rocuronium-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 73건이 확인되었습니다. 주요 항목은 다음과 같습니다.
  - **Major**: Paromomycin, Kanamycin, Neomycin (아미노글리코시드계 항생제, 신경근 차단 증강 가능)
  - **Moderate**: Doxycycline, Tetracycline, Minocycline, Vancomycin, Amphotericin B, Magnesium sulfate, Magnesium chloride, Mannitol, Metoclopramide, 코르티코스테로이드(Hydrocortisone, Dexamethasone, Betamethasone, Triamcinolone, Prednisone) 등
  - **Minor**: Ranitidine

경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
편두통 예측은 TxGNN 모델(딥러닝)의 점수만 있을 뿐 직접적인 임상시험이나 문헌이 없고, 기전상 연결고리도 없습니다. 이 점수는 모델이 관련 질환 사이에서 학습한 유사성을 반영한 것일 수 있으며, 생물학적 근거는 아닙니다. 전신 신경근 차단은 호흡 마비 위험이 있어 만성 질환 치료로 적합하지 않습니다.

**진행하려면 필요한 것:**
- 편두통에 대한 기전적 근거 또는 전임상 데이터
- 편두통 환자를 대상으로 한 직접적인 임상 근거
- 허가사항의 경고·금기 정보 확인
- 상세 작용 기전 데이터 보완

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 11건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

