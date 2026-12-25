---
layout: default
title: Defibrotide
parent: 모델 예측만 (L5)
nav_order: 257
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Defibrotide: 예측 신규 적응증 가성 폰 빌레브란트병 (pseudo-von Willebrand disease) (근거 수준 L5). 기존 적응증: 조혈모세포 이식 후 중증 간정맥폐쇄병의 치료"
monitor_inn: "DEFIBROTIDE"
predicted_indications: ["pseudo-von Willebrand disease", "primary release disorder of platelets", "Glanzmann thrombasthenia", "thrombotic thrombocytopenic purpura", "Scott syndrome", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "congenital factor V deficiency", "fetal and neonatal alloimmune thrombocytopenia", "thrombocytopenic purpura"]
---

# Defibrotide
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

## Defibrotide: 허가 적응증에서 가성 폰 빌레브란트병으로
{: .text-alpha }

## 한 문장 요약

Defibrotide의 한국 허가 자료상 제품은 주사제 「데피텔리오주200밀리그램」입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). 다만 허가 적응증 본문은 문서 링크로만 제공되어 구체적인 내용을 확인할 수 없었습니다.
TxGNN 모델은 최상위 예측으로 **가성 폰 빌레브란트병(pseudo-von Willebrand disease)**을 제시했지만(예측 점수 0.9991), 이를 지지하는 임상시험과 문헌은 **0건**입니다. 기전상으로도 출혈 위험을 키울 수 있어 신중한 접근이 필요합니다.
참고로 예측 순위 4위의 **혈전성 혈소판감소성 자반증(TTP)**에는 소규모 증례 및 증례군, 종설, 시험관 연구 등 **문헌 8편**이 있어 가장 현실적인 연구 후보입니다.

<!-- review:begin kr-lic-20261201s-defibrotide-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Defibrotide는 한국에서 「데피텔리오주200밀리그램」으로 허가·시판 중인 주사제입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-defibrotide-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 조혈모세포 이식 후 중증 간정맥폐쇄병의 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201600952/EE)) |
| 예측 신규 적응증 | 가성 폰 빌레브란트병 (pseudo-von Willebrand disease) |
| TxGNN 예측 점수 | 0.9991 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Defibrotide 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “데피브로타이드나트륨의 작용기전은 완전히 밝혀지지 않았다. 시험관 내에서 데피브로타이드나트륨은 피브린 혈전을 가수분해하는 플라스민의 효소 활성을 증가시킨다. 내피세포(EC)에 대한 데피브로타이드나트륨의 약리학적 효과를 평가한 연구는 주로 인간 미세혈관 내피세포주에서 수행되었다.” 영어 원문: "The mechanism of action of defibrotide sodium has not been fully elucidated. In vitro, defibrotide sodium enhances the enzymatic activity of plasmin to hydrolyze fibrin clots. Studies evaluating the pharmacological effects of defibrotide sodium on endothelial cells (ECs) were conducted primarily in the human microvascular endothelial cell line." ([DailyMed: Defitelio (defibrotide sodium) prescribing information, Jazz Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2c3db989-d7ad-41ed-9ebf-698dcf6c24ec), 버전 2025-07-01; 확인일 2026-11-19). 알려진 정보에 따르면 Defibrotide는 항혈전·섬유소 용해 촉진 작용과 혈관내피 보호 작용을 가진 약물로 분류됩니다.

그러나 1순위 예측인 가성 폰 빌레브란트병은 GP1BA 기능획득 변이로 생기는 혈소판형 출혈성 질환이며, Defibrotide와의 기전적 연관성은 확인되지 않습니다. 오히려 항혈전·섬유소 용해 촉진 작용이 출혈 위험을 악화시킬 가능성이 있습니다.

상위 예측 대부분(원발성 혈소판 분비 장애, 글란츠만 혈소판무력증, Scott 증후군, 콜라겐 수용체 결함에 의한 출혈소인, 선천성 응고인자 V 결핍 등)도 출혈성 질환이어서 같은 우려가 적용됩니다. 높은 점수는 계산상의 예측일 뿐이며 임상적 타당성을 뜻하지 않습니다.

반면 TTP와 이식 관련 혈전성 미세혈관병증(TMA)은 내피 손상이 병태생리의 핵심이어서 내피 보호 작용으로 설명할 수 있는 생물학적 개연성이 있습니다. 다만 고전적 TTP는 ADAMTS13 결핍이 원인이며, 표준 치료(혈장 교환, caplacizumab, 면역억제)와는 기전이 다릅니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

1순위 예측(가성 폰 빌레브란트병)에는 관련 문헌이 없습니다. 아래는 4순위 예측인 TTP 항목의 문헌입니다. 10순위(혈소판감소성 자반증)도 거의 같은 문헌 세트를 공유하므로 중복해서 기재하지 않았습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [30305540](https://pubmed.ncbi.nlm.nih.gov/30305540/) | 2018 | Review | Rinsho Ketsueki | 이식 관련 혈전성 미세혈관병증(TA-TMA)의 관리 |
| [17603513](https://pubmed.ncbi.nlm.nih.gov/17603513/) | 2007 | Review | Bone Marrow Transplant | TA-TMA의 진단과 치료 현황, 합의된 정의 부재 |
| [19228075](https://pubmed.ncbi.nlm.nih.gov/19228075/) | 2009 | Review | Drugs | 조혈모세포이식 후 TMA의 진단과 치료 (사망률 60–90%) |
| [10775024](https://pubmed.ncbi.nlm.nih.gov/10775024/) | 2000 | Case report | Clin Appl Thromb Hemost | 재발성 TTP에서 Defibrotide 사용 |
| [11960280](https://pubmed.ncbi.nlm.nih.gov/11960280/) | 2002 | Case series | Bone Marrow Transplant | 골수이식 환자의 TTP에서 Defibrotide의 가능성 제시 |
| [3754836](https://pubmed.ncbi.nlm.nih.gov/3754836/) | 1986 | Clinical report | Haemostasis | TMA로 인한 급성 신부전에서 Defibrotide의 효과 |
| [37001283](https://pubmed.ncbi.nlm.nih.gov/37001283/) | 2023 | In vitro | Thrombosis Research | COVID-19 및 관련 혈관병증 환자 혈장에 의한 내피세포 손상을 완화 |
| [7896218](https://pubmed.ncbi.nlm.nih.gov/7896218/) | 1994 | Case report (이상반응) | Haematologica | **Defibrotide 치료 후 TTP가 발생**한 보고 (안전성 신호) |

<!-- review:begin kr-lt-20261225-defibrotide-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Defibrotide을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02851407](https://clinicaltrials.gov/study/NCT02851407) | Study Comparing Efficacy and Safety of Defibrotide vs Best Supportive Care in the Prevention of Hepatic Veno-Occlusive Disease in Adult and Pediatric… | Phase 3 | Completed | 372 | Seoul National University Hospital · Severance Hospital at Yonsei University Health System · Asan Medical Center 외 2곳 | 2016-09-01 – 2020-10-20 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-defibrotide-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201600952 | 데피텔리오주200밀리그램(데피브로타이드) | 투명한 미황색-갈색 용액이 무색투명한 바이알에 든 주사제 | (주)한독 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201600952/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

해당 없음(항종양약이 아님)으로 판단하여 생략합니다.

<!-- review:begin kr-lf-20261225-defibrotide-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Defibrotide의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M263579]데피브로타이드 | 1 |
| 업체 | (주)한독 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-defibrotide-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건이 조회되었으며, 이 중 20건의 상세 정보가 확인되었습니다. 출혈 위험과 관련된 항혈전·항혈소판·혈전용해 계열이 다수 포함됩니다.
  - **Major**: Acetylsalicylic acid, Deferasirox, Ibritumomab tiuxetan, Tositumomab 및 Tositumomab (I-131), Abciximab, Acalabrutinib, Fondaparinux, Alteplase, Anagrelide
  - **Moderate**: Dexfenfluramine, Fenfluramine, Sibutramine, Ketorolac(전신 및 점안), Ibuprofen, Fluvoxamine, Diclofenac(외용), Celecoxib, Omega-3 fatty acids
- **예측 적응증 관련 우려**: 상위 예측 대부분이 출혈성 질환이어서 출혈 위험이 악화될 수 있습니다. 또한 Defibrotide 투여 후 TTP가 발생한 증례 보고(PMID 7896218)가 있어 인과관계 해석에 주의가 필요합니다.

경고 및 금기 등 허가사항 기반 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
1순위 예측인 가성 폰 빌레브란트병은 임상시험과 문헌이 전무하고(L5), 기전상 연관성이 없으며 출혈 위험을 키울 수 있습니다. 상위 10개 예측 중 TTP 및 혈소판감소성 자반증만 L4 수준의 간접 근거가 있으나, 모두 소규모 증례, 종설, 시험관 연구에 그치며 이상반응 보고도 포함되어 있습니다. 이 두 항목은 독립된 근거가 아니라 같은 문헌을 공유하므로 하나의 연구 질문으로 함께 평가해야 합니다.

**진행하려면 필요한 것:**
- 허가 문서(PDF)에서 허가 적응증, 경고, 금기를 확인·정리 (현재 안전성 심사를 진행할 수 없는 차단 수준의 데이터 공백)
- DrugBank 등에서 작용 기전(MOA) 데이터 확보
- TTP/이식 관련 TMA 중심의 후속 평가: 체계적 문헌고찰, ADAMTS13 결핍형과 이식 관련 TMA를 구분한 분석, 전향적 연구 설계 검토
- 출혈성 질환 적응증에 대한 안전성 평가 (항혈전 작용에 따른 출혈 위험 분석)
- 항혈전·항혈소판제 병용 시 출혈 위험을 포함한 약물 상호작용 관리 계획

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Defitelio (defibrotide sodium) prescribing information, Jazz Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2c3db989-d7ad-41ed-9ebf-698dcf6c24ec) |
| 2026-12-01 | „허가·시판 중인 주사제“ → 허가 자료상 제품 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

