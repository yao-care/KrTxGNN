---
layout: default
title: Rilpivirine Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 821
evidence_level: L5
indication_count: 3
drugbank_id: DB08864
monitor_inn: "Rilpivirine"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-12-19
description: "Rilpivirine Hydrochloride: 예측 신규 적응증 고양이 후천성 면역결핍 증후군 (feline acquired immunodeficiency syndrome) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Rilpivirine Hydrochloride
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

## Rilpivirine Hydrochloride: 고양이 후천성 면역결핍 증후군 (feline acquired immunodeficiency syndrome)
{: .text-alpha }

## 한 문장 요약

Rilpivirine Hydrochloride는 HIV-1 역전사효소를 억제하는 비핵산 역전사효소 억제제(NNRTI) 계열 항바이러스제입니다.
TxGNN 모델은 **고양이 후천성 면역결핍 증후군(feline acquired immunodeficiency syndrome)**에 효과가 있을 수 있다고 예측하지만, 현재 임상시험은 **0건**이며 직접 관련된 문헌은 **1편**(시험관 내 생화학·구조 비교 연구)뿐입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201200677/EE) |
| 예측 신규 적응증 | 고양이 후천성 면역결핍 증후군 (feline acquired immunodeficiency syndrome) |
| TxGNN 예측 점수 | 0.9997 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Rilpivirine Hydrochloride 처방 정보(Prescribing Information)의 “Mechanism of Action” 및 “Microbiology” 항목에 따르면(비공식 번역): “릴피비린은 항바이러스제이다. […] 릴피비린은 제1형 인간 면역결핍 바이러스(HIV-1)의 디아릴피리미딘계 비뉴클레오시드 역전사효소 억제제(NNRTI)로서, HIV-1 역전사효소(RT)를 비경쟁적으로 저해함으로써 HIV-1 복제를 억제한다. 릴피비린은 인간 세포의 DNA 중합효소 α, β 및 γ를 억제하지 않는다.” 영어 원문: "Rilpivirine is an antiviral drug. […] Rilpivirine is a diarylpyrimidine non-nucleoside reverse transcriptase inhibitor (NNRTI) of human immunodeficiency virus type 1 (HIV-1) and inhibits HIV-1 replication by non-competitive inhibition of HIV-1 reverse transcriptase (RT). Rilpivirine does not inhibit the human cellular DNA polymerases α, β and γ." ([DailyMed: Edurant (rilpivirine hydrochloride) prescribing information, Janssen Products, LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=03880372-2c68-45c6-a53a-f420c49541d6), 버전 2025-08-28; 확인일 2026-12-19). 알려진 정보에 따르면 Rilpivirine은 HIV-1 역전사효소에 비경쟁적(allosteric)으로 결합해 효소 활성을 억제하는 NNRTI입니다. 고양이 면역결핍 바이러스(FIV)도 증식에 역전사효소를 사용하므로, 기전상 같은 표적 계열이라는 점에서 예측의 근거를 찾을 수 있습니다.

다만 FIV 역전사효소는 HIV-1 역전사효소와 구조가 달라, NNRTI 계열이 일반적으로 FIV에는 효과가 약하거나 거의 없는 것으로 알려져 있습니다. 확인된 문헌 1편(2023년)은 HIV와 FIV의 역전사효소에 대한 NNRTI의 결합을 생화학적·구조적으로 비교한 연구로, 감염된 고양이에서의 효능을 입증한 것이 아닙니다. 따라서 이 근거는 간접적인 기전 근거에 해당합니다.

또한 TxGNN 점수(0.9997)는 모델 내 HIV 관련 항목과의 근접성을 반영한 예측값일 뿐입니다. 이 적응증은 수의학 영역이어서 사람 대상 약물 재창출의 범위에서도 벗어납니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [38031646](https://pubmed.ncbi.nlm.nih.gov/38031646/) | 2023 | 생화학·구조 시험관 내 연구 | Journal of Veterinary Science | Nevirapine, efavirenz, rilpivirine을 대상으로 FIV와 HIV 역전사효소에 대한 NNRTI의 효과를 비교하여 FIV 감염 치료 가능성을 탐색 |

<!-- review:begin kr-lt-20261225-rilpivirine_hydrochloride-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Rilpivirine Hydrochloride을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT03299049](https://clinicaltrials.gov/study/NCT03299049) | Efficacy, Safety and Tolerability Study of Long-acting Cabotegravir Plus Long-acting Rilpivirine (CAB LA + RPV LA) in Human-immunodeficiency Virus-1 (… | Phase 3 | Active Not Recruiting | 1049 | GSK Investigational Site | 2017-10-27 – 2029-12-31 |
| [NCT07682961](https://clinicaltrials.gov/study/NCT07682961) | Study of Lenacapavir, Teropavimab, and Zinlirvimab Versus Cabotegravir and Rilpivirine in Virologically Suppressed Adults With HIV-1 on Oral Daily Ant… | Phase 3 | Recruiting | 850 | Pusan National University Hospital · Kyungpook National University Hospital · Severance Hospital Yonsei University Health system 외 1곳 | 2026-07-14 – 2033-03 |
| [NCT02951052](https://clinicaltrials.gov/study/NCT02951052) | Study Evaluating the Efficacy, Safety, and Tolerability of Switching to Long-acting Cabotegravir Plus Long-acting Rilpivirine From Current Antiretrovi… | Phase 3 | Active Not Recruiting | 618 | GSK Investigational Site | 2016-10-28 – 2029-12-31 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 3건이 확인되었고 그중 3건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-rilpivirine_hydrochloride-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201200677 | 에듀란트정25밀리그램(릴피비린염산염) | 백색 내지 미백색의 볼록한 원형정제 | (주)한국얀센 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201200677/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-rilpivirine_hydrochloride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Rilpivirine Hydrochloride의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M253921]릴피비린염산염 | 1 |
| 업체 | (주)한국얀센 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-rilpivirine_hydrochloride-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
고양이 후천성 면역결핍 증후군에 대한 근거는 시험관 내 생화학·구조 비교 연구 1편뿐이며, 실제 감염 고양이에서의 효능을 보여주는 자료가 없습니다. 이 연구가 FIV 자체를 다루고 있어 근거 수준은 L4이지만, FIV 역전사효소에 대한 NNRTI의 활성이 일반적으로 약하다는 점과 수의학 영역이라는 점 때문에 보류를 권장합니다.

**진행하려면 필요한 것:**
- FIV 역전사효소에 대한 rilpivirine의 억제 활성을 확인하는 추가 시험관 내 결과 및 논문 전문 검토
- 감염 고양이를 대상으로 한 전임상 효능·안전성 자료
- 상세한 약물 작용 기전(MOA) 데이터
- 허가사항(경고, 금기)을 포함한 안전성 정보 확보
- 수의학 적용 여부에 대한 범위 결정

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Edurant (rilpivirine hydrochloride) prescribing information, Janssen Products, LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=03880372-2c68-45c6-a53a-f420c49541d6) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 3건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

