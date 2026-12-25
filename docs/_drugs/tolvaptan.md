---
layout: default
title: Tolvaptan
parent: 모델 예측만 (L5)
nav_order: 746
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Tolvaptan"
predicted_indications: ["renal-hepatic-pancreatic dysplasia", "karyomegalic interstitial nephritis", "thoracic malformation", "Joubert syndrome with renal defect", "adult familial nephronophthisis-spastic quadriparesia syndrome", "Ambras type hypertrichosis universalis congenita", "hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature"]
description: "Tolvaptan: 예측 신규 적응증 Renal-hepatic-pancreatic dysplasia (근거 수준 L5). 기존 적응증: 1. 심부전, 항이뇨호르몬 분비 이상 증후군(SIADH) 환자 등에서 임상적으로 유의한…"
---

# Tolvaptan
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

## Tolvaptan: Renal-hepatic-pancreatic dysplasia
{: .text-alpha }

## 한 문장 요약

Tolvaptan은 선택적 바소프레신 V2 수용체 길항제로, 한국에서 허가를 받아 시판 중입니다(허가 건수와 상태는 빠른 개요 참조). TxGNN 모델은 **다낭신질환 3형(다낭간질환 동반 또는 비동반)**에 효과가 있을 수 있다고 예측하며, 현재 등록된 임상시험은 없지만 **19편의 문헌**(핵심 Phase 3 RCT 2건 포함)이 이 방향을 지지합니다.

<!-- review:begin kr-lic-20261124c-tolvaptan-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “Tolvaptan은 선택적 바소프레신 V2 수용체 길항제로, 한국에서 4건의 단일제 허가를 받아 시판 중입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-tolvaptan-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 심부전, 항이뇨호르몬 분비 이상 증후군(SIADH) 환자 등에서 임상적으로 유의한 고혈량성(hypervolemic) 또는 정상혈량성(euvolemic)인 저나트륨혈증 [혈청 중 나트륨 농도가 125mEq/L 미만의 저나트륨혈증, 또는증상이 있으며 수분제한에 의한 보정을 할 수… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202203115/EE)) |
| 예측 신규 적응증 | Renal-hepatic-pancreatic dysplasia |
| TxGNN 예측 점수 | 0.9998 |
| 근거 수준 | L5 (ADPKD 전체 계열 기준의 직접 근거이며, PKD3에는 외삽) |
| 한국 시판 현황 | 시판 중 (유효 허가 4건 / 전체 4건) |
| 허가증 수 | 4건 (유효 4건) |
| 권장 결정 | Proceed with Guardrails |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Tolvaptan 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “톨밥탄은 선택적 바소프레신 V 2 -수용체 길항제로, V 2 -수용체에 대한 친화도가 천연 아르기닌 바소프레신(AVP)의 1.8배이다. V 2 -수용체에 대한 톨밥탄의 친화도는 V 1a -수용체에 대한 친화도의 29배이다.” 영어 원문: "Tolvaptan is a selective vasopressin V 2 -receptor antagonist with an affinity for the V 2 -receptor that is 1.8 times that of native arginine vasopressin (AVP). Tolvaptan affinity for the V 2 -receptor is 29 times that for the V 1a -receptor." ([DailyMed: Jynarque (tolvaptan) prescribing information, Otsuka America Pharmaceutical, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3febc0a1-9e5a-4ce0-843d-210f21d862c4), 버전 2026-09-30; 확인일 2026-11-19). 다만 문헌에 따르면 Tolvaptan은 선택적 바소프레신 V2 수용체 길항제입니다. 다낭신질환에서는 cAMP 신호가 높아져 낭종액 분비와 낭종 세포 증식이 촉진되는데, V2 수용체를 차단하면 신장 집합관 세포의 cAMP가 감소하여 낭종 성장과 eGFR 저하가 늦춰집니다.

PKD3(GANAB 관련 형태)는 ADPKD와 동일한 낭종 형성 경로를 공유합니다. 따라서 기전상 적용 가능성이 있습니다.

다만 주의할 점이 있습니다. 이번 데이터에는 임상시험 등록 정보가 없고, 핵심 Phase 3 시험(TEMPO 3:4, REPRISE)은 PKD1/PKD2 기반 ADPKD 대상입니다. 즉, 근거는 ADPKD 계열에는 직접적이지만 PKD3에는 외삽된 것입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [23121377](https://pubmed.ncbi.nlm.nih.gov/23121377/) | 2012 | RCT | N Engl J Med | ADPKD 환자 대상 Tolvaptan 시험(TEMPO 3:4). V2 수용체 길항제가 신장 용적 증가와 신기능 저하를 늦춤 |
| [29105594](https://pubmed.ncbi.nlm.nih.gov/29105594/) | 2017 | RCT | N Engl J Med | 후기 ADPKD에서의 Tolvaptan 효능·안전성(REPRISE). 이전 시험에서 간효소·빌리루빈 상승 보고 |
| [39356039](https://pubmed.ncbi.nlm.nih.gov/39356039/) | 2024 | 체계적 문헌고찰 | Cochrane Database Syst Rev | ADPKD 진행 예방 중재법 평가 |
| [40126492](https://pubmed.ncbi.nlm.nih.gov/40126492/) | 2025 | Review | JAMA | ADPKD 종설. 가장 흔한 유전성 신질환 |
| [41771281](https://pubmed.ncbi.nlm.nih.gov/41771281/) | 2026 | Review | Lancet | Tolvaptan이 질병 조절 치료제로서 근거가 탄탄하며, 신부전 고위험군에서 조기 사용 지지 |
| [40844441](https://pubmed.ncbi.nlm.nih.gov/40844441/) | 2025 | Review | Am J Kidney Dis | ADPKD 핵심 커리큘럼. 위험도 예측으로 질병 조절 치료 대상 선별 |
| [40726372](https://pubmed.ncbi.nlm.nih.gov/40726372/) | 2025 | Review | Curr Opin Nephrol Hypertens | Tolvaptan이 유일한 FDA 승인 질병 진행 억제제이며 신규 치료제 파이프라인 증가 |
| [35487607](https://pubmed.ncbi.nlm.nih.gov/35487607/) | 2022 | Review | Clin Liver Dis | 다낭신/간질환. ADPKD에서 Tolvaptan이 신기능 저하와 낭종 성장을 늦출 수 있음 |
| [40268755](https://pubmed.ncbi.nlm.nih.gov/40268755/) | 2025 | Review | Ren Fail | ADPKD의 최근 유전학적·임상적 발전 개관 |
| [32392574](https://pubmed.ncbi.nlm.nih.gov/32392574/) | 2021 | 문헌 | Pediatr Res | 빠르게 진행하는 청소년·젊은 성인 ADPKD에서의 Tolvaptan 사용 |

<!-- review:begin kr-lt-20261225-tolvaptan-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Tolvaptan을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT03949894](https://clinicaltrials.gov/study/NCT03949894) | Evaluating the Safety and effectivenesS in Adult KorEaN Patients Treated With Tolvaptan for Management of Autosomal domInAnt poLycystic Kidney Disease | Phase 4 | Completed | 118 | Inje University Busan Paik Hospital · Kosin University Gospel Hospital · Hallym University Chuncheon Sacred Heart Hospital 외 15곳 | 2019-07-01 – 2022-05-25 |
| [NCT01716611](https://clinicaltrials.gov/study/NCT01716611) | Tolvaptan for Hyponatremia in Cirrhotic Patients With Ascites | Phase 4 | Unknown | 105 | Konkuk University Medical Center | 2012-11 – 2014-02 |
| [NCT01552590](https://clinicaltrials.gov/study/NCT01552590) | Effect of Samsca on Control of Hyponatremia and Extracellular Fluid in Cirrhotic Patients With Ascites | Phase 4 | Terminated | 74 | Hallym Univ. Chuncheon Sacred Heart Hospital · Soonchunhyang Univ. Bucheon Hospital · Wonju Christian Hospital | 2012-04 – 2012-04 |
| [NCT02352285](https://clinicaltrials.gov/study/NCT02352285) | Outcome and Treatment Quality Study of Tolvaptan to Treat Hyponatremia in Patients With Heart Failure | Phase 4 | Terminated | 58 | Seoul National University Bundang Hospital | 2012-12 – 2017-01 |
| [NCT01014416](https://clinicaltrials.gov/study/NCT01014416) | Pharmacokinetics/Pharmacodynamics (PK/PD) Characteristics of Tolvaptan Tablet in Korean Healthy Male | Phase 1 | Completed | 46 | Seoul National University Hospital | 2010-01 – 2010-03 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 5건이 확인되었고 그중 5건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-tolvaptan-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202203115 | 톨비스정15밀리그램(톨밥탄) | 파란색의 원형 정제 | 대원제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202203115/EE) | 유효 |
| 202203114 | 톨비스정30밀리그램(톨밥탄) | 파란색의 원형 정제 | 대원제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202203114/EE) | 유효 |
| 202004774 | 명인톨밥탄정15밀리그램 | 파란색의 원형정제 | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202004774/EE) | 유효 |
| 202202617 | 명인톨밥탄정30밀리그램 | 파란색의 원형 정제 | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202202617/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-tolvaptan-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Tolvaptan의 자료에는 허가 4건이 있고, 그중 4건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M277635]톨밥탄 | 3 |
| 주성분 (MFDS 원문) | [M252933]톨밥탄 | 1 |
| 업체 | 대원제약(주) | 2 |
| 업체 | 명인제약(주) | 2 |
| 제형 구성 | 단일제 | 4 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 4건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-tolvaptan-1 -->

## 안전성 고려사항

- **지식그래프 기반 금기 질환** (허가사항 문구가 아닌 TxGNN 지식그래프 기준): 간부전, 간경변, 물질 남용/의존, 활동성 소화성 궤양, 탈수초성 질환
- **약물 상호작용**: 총 100건이 확인되었으며, 주요 항목은 다음과 같습니다.
  - Major: Clarithromycin
  - Moderate: Aprepitant, Dexamethasone, Eliglustat, Empagliflozin, Loperamide, Miconazole, Naltrexone, Rifaximin, Rolapitant, 칼륨 제제(구연산칼륨, 중탄산칼륨, 염화칼륨, 글루콘산칼륨) 등
  - Minor: Fidaxomicin, Naloxegol, Prucalopride
- **문헌에서 확인된 주의점**: 간효소 및 빌리루빈 상승(간독성), 아쿠아레시스 관련 이상반응, 다낭간질환 환자에서의 주의

허가사항의 경고 및 금기 정보는 이번 데이터에 포함되지 않았으므로 허가사항을 직접 참조하세요.

## 결론 및 다음 단계

**결정: Proceed with Guardrails**

**사유:**
ADPKD에서 Tolvaptan의 효능을 입증한 Phase 3 RCT 2건(TEMPO 3:4, REPRISE)과 다수의 종설이 있고, PKD3는 동일한 cAMP 매개 낭종 형성 경로를 공유합니다. 다만 PKD3 특이적 임상 근거는 없어 외삽에 해당하며, 간독성 관리가 필수입니다.

**진행하려면 필요한 것:**
- 한국 허가증의 적응증 및 경고·금기 문구 확인 (허가사항 PDF 분석)
- 상세한 약물 작용 기전(MOA) 데이터 보강
- PKD3(GANAB 관련) 환자에서의 효능 및 안전성 근거 확보
- 간효소 모니터링 체계(간독성 감시) 및 다낭간질환 환자 주의 계획
- Clarithromycin 등 주요 상호작용 약물 관리 방안

**참고: 기타 예측 적응증**
- 신장-간-췌장 이형성증, 핵거대 간질성 신염, 흉곽 기형 등 나머지 예측은 근거 수준이 L4~L5로, 임상시험이 없거나 간접 근거뿐이어서 현재 보류(Hold) 권고입니다.
- 주베르 증후군(신장 결손 동반)은 섬모병증으로서 cAMP 신호 이상이 PKD와 공통되나, 직접 근거가 없어 전임상 연구가 우선 필요한 연구 과제 수준입니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Jynarque (tolvaptan) prescribing information, Otsuka America Pharmaceutical, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3febc0a1-9e5a-4ce0-843d-210f21d862c4) |
| 2026-11-24 | 단일·복합 표기: “Tolvaptan은 선택적 바소프레신 V2 수용체 길항제로, 한국에서 4…” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 4건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 5건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

