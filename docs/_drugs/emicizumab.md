---
layout: default
title: Emicizumab
parent: 모델 예측만 (L5)
nav_order: 306
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Emicizumab: 예측 신규 적응증 가성 폰빌레브란트병 (pseudo-von Willebrand disease) — 1순위 예측 (근거 수준 L5). 기존 적응증: (성인 및 소아) 1. 혈액응고 제VIII인자에 대한 억제인자를 보유한 A형 혈우병(선천성 혈액응고…"
monitor_inn: "EMICIZUMAB"
predicted_indications: ["pseudo-von Willebrand disease", "primary release disorder of platelets", "Glanzmann thrombasthenia", "Scott syndrome", "acquired coagulation factor deficiency", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "thrombotic thrombocytopenic purpura", "fetal and neonatal alloimmune thrombocytopenia", "flood factor deficiency"]
---

# Emicizumab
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

## Emicizumab: 혈우병 A에서 가성 폰빌레브란트병으로
{: .text-alpha }

## 한 문장 요약

Emicizumab은 활성 제VIII인자(FVIIIa)의 보조인자 기능을 모방하는 이중특이성 항체로, 혈우병 A 치료제입니다(한국의 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조).
TxGNN 모델은 여러 출혈성 질환에 효과가 있을 것으로 예측했으며, 그중 근거가 가장 풍부한 **후천성 응고인자 결핍증(Acquired coagulation factor deficiency)**, 특히 **후천성 혈우병 A**에 대해 **20편의 문헌**(전향적 임상연구 3건 포함)이 이 방향을 지지합니다. 등록된 임상시험 데이터는 이번 자료에 포함되어 있지 않습니다.

<!-- review:begin kr-lic-20261201s-emicizumab-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Emicizumab은 활성 제VIII인자(FVIIIa)의 보조인자 기능을 모방하는 이중특이성 항체로, 국내에서 혈우병 A 치료제로 허가되어 시판 중입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-emicizumab-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | (성인 및 소아) 1. 혈액응고 제VIII인자에 대한 억제인자를 보유한 A형 혈우병(선천성 혈액응고 제VIII인자 결핍)환자에서의출혈 빈도 감소 또는 예방을 위한 일상적인 예방요법(routine prophylaxis) 2. 혈액응고 제VIII인자에 대한 억제인자를 보유하지 않은 중증… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201900224/EE)) |
| 예측 신규 적응증 | 가성 폰빌레브란트병 (pseudo-von Willebrand disease) — 1순위 예측 |
| TxGNN 예측 점수 | 0.9999 (1순위 기준) |
| 근거 수준 | 1순위: L5 / 근거가 가장 풍부한 후보(후천성 응고인자 결핍증): L2 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | 1순위 예측: Hold / 후천성 응고인자 결핍증(후천성 혈우병 A): Proceed with Guardrails |

> **참고:** TxGNN 점수 순위 1위인 가성 폰빌레브란트병은 임상시험과 문헌이 전혀 없습니다. 반면 5순위인 후천성 응고인자 결핍증은 점수(0.9990)는 낮지만 실질적 근거가 가장 풍부하므로, 이 보고서는 두 후보를 함께 평가합니다.

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Emicizumab 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “HEMLIBRA는 활성화 제IX인자와 제X인자를 연결하여 효과적인 지혈에 필요한, 결핍된 활성화 제VIII인자의 기능을 회복시킨다.” 영어 원문: "HEMLIBRA bridges activated factor IX and factor X to restore the function of missing activated factor VIII that is needed for effective hemostasis." ([DailyMed: Hemlibra (emicizumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2483adba-fab6-4d1b-96c5-c195577ed071), 버전 2025-07-11; 확인일 2026-11-19). 알려진 정보에 따르면 emicizumab은 활성 제IX인자(FIXa)와 제X인자(FX)를 연결하여 FVIIIa의 보조인자 기능을 대체하는 이중특이성 항체입니다. 이 구조는 FVIII와 다르기 때문에 항-FVIII 항체(억제인자)의 영향을 받지 않는 것으로 알려져 있습니다.

후천성 혈우병 A는 FVIII에 대한 자가항체가 내인성 FVIII를 중화하여 발생합니다. emicizumab은 FVIII를 우회하므로 기전상 직접적이고 강한 연관성이 있습니다. 이는 기존 적응증(FVIII 억제인자를 가진 혈우병 A에서의 예방요법)과 같은 병태생리적 논리를 공유합니다.

반면 상위 예측 질환 대부분(가성 폰빌레브란트병, 혈소판 분비 장애, Scott 증후군, 콜라겐 수용체 결손 등)은 혈소판 기능 또는 수치의 결함이 원인으로, emicizumab이 작용하는 tenase 단계와 무관하거나 연관성이 약합니다. 높은 TxGNN 점수는 TxGNN 모델(딥러닝)이 관련 질환 간에 학습한 유사성을 반영할 수 있을 뿐, 생물학적 근거나 기전적 지지가 아닙니다. 혈전성 혈소판감소성 자반증(TTP)은 오히려 응고 촉진이 해로울 수 있어 안전성 우려 대상입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다. 다만 아래 문헌에는 후천성 혈우병 A를 대상으로 한 Phase 2/3 전향적 연구(일본 Phase 3, GTH-AHA-EMI Phase 2, AGEHA 최종 분석)가 포함되어 있습니다.

## 문헌 근거

후천성 응고인자 결핍증(후천성 혈우병 A) 관련 주요 문헌입니다. 전향적 연구 > 합의 권고·코호트 > 리뷰 순으로 정렬했습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [36696195](https://pubmed.ncbi.nlm.nih.gov/36696195/) | 2023 | 전향적 다기관 공개 Phase 3 | J Thromb Haemost | 후천성 혈우병 A 환자에서 emicizumab 예방요법을 평가한 첫 전향적 연구 |
| [37858328](https://pubmed.ncbi.nlm.nih.gov/37858328/) | 2023 | 전향적 단일군 Phase 2 (GTH-AHA-EMI) | Lancet Haematol | 초기 12주간 출혈을 예방하고 면역억제 시작을 늦출 수 있는지 평가 |
| [39134043](https://pubmed.ncbi.nlm.nih.gov/39134043/) | 2025 | 전향적 연구 최종 분석 (AGEHA) | Thromb Haemost | 면역억제 병용/비병용 환자 모두 포함, 장기 예방요법 데이터 제시 |
| [40795229](https://pubmed.ncbi.nlm.nih.gov/40795229/) | 2025 | 코호트 | Blood Adv | GTH-AHA-EMI 2년 추적, 생존 이점 지속 및 면역억제 지연 |
| [38936699](https://pubmed.ncbi.nlm.nih.gov/38936699/) | 2024 | 비교 코호트 | J Thromb Haemost | emicizumab과 면역억제요법 비교 |
| [39361769](https://pubmed.ncbi.nlm.nih.gov/39361769/) | 2024 | 후향적 다기관 코호트 | Blood Adv | 미국 12개 혈우병 센터, 적응증 외 사용 62명의 실제 임상 결과 |
| [38049124](https://pubmed.ncbi.nlm.nih.gov/38049124/) | 2024 | 합의 권고 | Hamostaseologie | GTH-AHA 실무그룹의 emicizumab 사용 권고 |
| [39536818](https://pubmed.ncbi.nlm.nih.gov/39536818/) | 2025 | Review | J Thromb Haemost | emicizumab 시대의 후천성 혈우병 A 관리 방안 |
| [37276345](https://pubmed.ncbi.nlm.nih.gov/37276345/) | 2023 | 증례 시리즈 | Haemophilia | 후천성 혈우병 A에서의 emicizumab 사용 사례 |
| [36795341](https://pubmed.ncbi.nlm.nih.gov/36795341/) | 2023 | 리뷰 | Blood Transfus | 후천성 혈우병 A에서 emicizumab의 장단점 |

추가로 Glanzmann 혈소판무력증(3순위)에 대해서는 rFVIIa(NovoSeven)에 관한 리뷰 1편([37391649](https://pubmed.ncbi.nlm.nih.gov/37391649/), 2024, Ann Hematol)만 있으며, emicizumab 자체에 대한 근거가 아니므로 간접 근거에 불과합니다.

<!-- review:begin kr-lt-20261225-emicizumab-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Emicizumab을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT07416604](https://clinicaltrials.gov/study/NCT07416604) | A Clinical Study to Evaluate the Effects of NXT007 Compared to Emicizumab Prophylaxis in People With Hemophilia A | Phase 3 | Recruiting | 360 | Kyungpook National University Hospital | 2026-04-27 – 2032-01-29 |
| [NCT02847637](https://clinicaltrials.gov/study/NCT02847637) | A Clinical Trial to Evaluate Prophylactic Emicizumab Versus no Prophylaxis in Hemophilia A Participants Without Inhibitors | Phase 3 | Completed | 152 | Severance Hospital | 2016-09-27 – 2022-05-12 |
| [NCT02622321](https://clinicaltrials.gov/study/NCT02622321) | A Study to Evaluate the Efficacy, Safety, and Pharmacokinetics of Prophylactic Emicizumab Versus no Prophylaxis in Hemophilia A Participants With Inhi… | Phase 3 | Completed | 113 | Severance Hospital | 2015-11-18 – 2020-12-01 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 3건이 확인되었고 그중 3건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-emicizumab-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201900224 | 헴리브라피하주사(에미시주맙, 유전자재조합) | 무색 또는 연노란색의 액이 무색투명한 바이알에 든 주사제 | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201900224/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-emicizumab-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Emicizumab의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M268799]에미시주맙 | 1 |
| 업체 | 제이더블유중외제약(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-emicizumab-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 5건이 확인되었습니다.
  - **주요(Major)**: 항억제인자 응고복합체(aPCC, anti-inhibitor coagulant complex) — 병용 시 혈전 위험 증가 우려
  - **중등도(Moderate)**: 재조합 항혈우병인자(FVIII), 재조합 인간 응고인자 VIIa
  - 약리학적 표적: 응고인자 IX, 응고인자 X (작용 기전과 관련된 결합 표적)
- **후천성 혈우병 A 적용 시 주의점**: 우회제(aPCC) 병용 시 혈전 위험, 기저 원인 및 면역억제 필요성의 지속적 평가, 응고 검사 간섭, 혈우병 전문 진료 환경에서의 사용
- **TTP 관련 주의**: 혈전성 미세혈관병증 위험이 알려져 있어 TTP에는 기전상 부적절하며 잠재적으로 해로울 수 있습니다.

경고 및 금기 세부 사항은 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: 후보별로 구분**

| 후보 질환 | 근거 수준 | 결정 |
|-----------|----------|------|
| 후천성 응고인자 결핍증 (후천성 혈우병 A) | L5 | Proceed with Guardrails |
| Glanzmann 혈소판무력증 | L5 | 연구 과제 (Research Question) |
| 가성 폰빌레브란트병 등 나머지 대부분 | L5 | Hold |
| 혈전성 혈소판감소성 자반증 (TTP) | L5 | Hold (안전성 우려로 진행 부적합) |

**사유:**
- 후천성 혈우병 A는 emicizumab이 FVIII를 우회하는 기전과 직접 맞닿아 있고, 전향적 다기관 연구 3건이 뒷받침합니다. 다만 모두 단일군·공개 설계이며 무작위 대조시험이 아니므로 L1이 아닌 L2로 판정했습니다.
- TxGNN 점수 1위인 가성 폰빌레브란트병은 점수가 매우 높지만 기전 연관성이 약하고 임상시험·문헌이 전혀 없어 보류가 타당합니다. 근거 수준은 점수가 아니라 실제 연구로 판단해야 합니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기·적응증 원문) 확보 — 현재 안전성 선별을 진행할 수 없는 차단 수준의 자료 공백입니다.
- 작용 기전(MOA) 상세 데이터 보완 (DrugBank 조회)
- 후천성 혈우병 A에 대한 등록 임상시험 정보 확인 및 관련성 평가
- 혈전 위험 관리 계획(특히 aPCC 병용 금지·제한), 응고 검사 간섭 대응 및 혈우병 전문 진료 하의 사용 체계 수립
- 후천성 응고인자 결핍증이라는 넓은 질환명 중 근거는 후천성 혈우병 A에만 해당한다는 점을 명확히 하여 적응증 범위 설정
- Glanzmann 혈소판무력증은 emicizumab 자체에 대한 전임상·증례 근거 축적 필요

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Hemlibra (emicizumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2483adba-fab6-4d1b-96c5-c195577ed071) |
| 2026-12-01 | „허가되어 시판 중“ → 표 안내 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 3건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

