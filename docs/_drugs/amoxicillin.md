---
layout: default
title: Amoxicillin
parent: 모델 예측만 (L5)
nav_order: 68
drugbank_id: DB01060
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-08
description: "Amoxicillin: 예측 신규 적응증 고아밀라아제혈증 (Hyperamylasemia) (근거 수준 L5). 기존 적응증: 1. 유효균종 황색포도구균, 표피포도구균, 부생포도구균, 화농성연쇄구균, 폐렴연쇄구균, 헤모필루스…"
monitor_inn: "AMOXICILLIN"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague"]
---

# Amoxicillin
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **8** 건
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

## Amoxicillin: 세균 감염에서 고아밀라아제혈증으로
{: .text-alpha }

## 한 문장 요약

Amoxicillin은 베타락탐계 항생제로, 세균의 세포벽 합성을 억제하여 감염 치료에 사용되어 왔습니다.
TxGNN 모델은 **고아밀라아제혈증(Hyperamylasemia)**에 효과가 있을 수 있다고 예측하지만, 이를 지지하는 **임상시험은 0건, 문헌도 0편**으로 모델 예측만 존재하는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 유효균종 황색포도구균, 표피포도구균, 부생포도구균, 화농성연쇄구균, 폐렴연쇄구균, 헤모필루스 인플루엔자, 대장균 *, 클레브시엘라속*, 프로테우스 미라빌리스*, 임균*, 박테로이드속(박테로이디즈 프라질리스 포함), 모락 셀라 카타라리스 (암피실린 및 아목시실린에 내성이 있는 :… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200801301/EE)) |
| 예측 신규 적응증 | 고아밀라아제혈증 (Hyperamylasemia) |
| TxGNN 예측 점수 | 0.9963 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 19건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Amoxicillin 처방 정보(Prescribing Information)의 “Mechanism of Action” 및 “Microbiology” 항목에 따르면(비공식 번역): “아목시실린은 항균제이다. […] 아목시실린은 활발한 증식 단계에 있는 감수성 세균에 대한 살균 작용이 페니실린과 유사하다. 아목시실린은 세포벽 생합성을 저해하여 세균을 사멸시킨다.” 영어 원문: "Amoxicillin is an antibacterial drug. […] Amoxicillin is similar to penicillin in its bactericidal action against susceptible bacteria during the stage of active multiplication. It acts through the inhibition of cell wall biosynthesis that leads to the death of the bacteria." ([DailyMed: amoxicillin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=98e9274c-c02e-44d9-8cc5-17536ef03a77), 버전 2026-11-13; 확인일 2026-11-19). 알려진 정보에 따르면, Amoxicillin은 세균 세포벽 합성을 억제하는 베타락탐계 항생제이며, 단독제 외에 클라불란산 또는 설박탐과의 복합 제형으로도 허가되어 있습니다.

그러나 고아밀라제혈증은 아밀라제 수치가 상승하는 상태로, 항균 작용과 직접적인 연관이 확인되지 않습니다. Amoxicillin이 아밀라제 조절에 작용한다는 알려진 기전은 없으며, 이 예측은 TxGNN 모델(딥러닝)의 점수로서 관련 질환 사이에서 모델이 학습한 유사성을 반영할 수 있을 뿐, 생물학적 근거는 아닙니다.

참고로 같은 모델이 제시한 상위 예측들(다클론성 과점도 증후군, 선천성 무알부민혈증, 혈액형 부적합, 전악성 혈액계 질환, 단클론 감마병증, 후천성 말초신경병증 동반 혈액질환, 패혈성 페스트)도 대부분 타당한 기전이나 임상 근거가 없습니다. 패혈성 페스트만 항균제 관점에서 생물학적으로 그럴듯하지만, 베타락탐은 세포 내 페스트균에 활성이 낮고 1차 치료제도 아닙니다.

<!-- review:begin kr-lt-20261225-amoxicillin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Amoxicillin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01792700](https://clinicaltrials.gov/study/NCT01792700) | Long-term Follow up Helicobacter Pylori Reinfection Rate After Second-Line Treatment: Bismuth-Containing Quadruple Therapy Versus Moxifloxacin-Based T… | Phase 4 | Completed | 648 | Seoul National University Bundang Hospital | 2003-01 – 2010-12 |
| [NCT01922765](https://clinicaltrials.gov/study/NCT01922765) | Concomitant Therapy of H. Pylori | Phase 4 | Unknown | 540 | Yeouido St. Mary's Hospital | 2013-08 – 2014-02 |
| [NCT03130452](https://clinicaltrials.gov/study/NCT03130452) | Helicobacter Pylori Eradication Study | Phase 4 | Completed | 423 | Inje University Busan Paik hosipital | 2016-12-17 – 2019-05-31 |
| [NCT00990405](https://clinicaltrials.gov/study/NCT00990405) | Clinical Study to Evaluate the Efficacy and the Safety of Eradication Therapy for Helicobacter Pylori in Functional Dyspepsia | Phase 4 | Unknown | 400 | Korean Society of Helicobacter and Upper GI Research | 2009-10 – 2010-12 |
| [NCT03220542](https://clinicaltrials.gov/study/NCT03220542) | The Effect of Broccoli Sprout Extract and Probiotics for Eradication of Helicobacter Pylori | Phase 4 | Unknown | 360 | Kyung Hee University Hospital | 2016-01 – 2019-12-31 |
| [NCT00926809](https://clinicaltrials.gov/study/NCT00926809) | H. Pylori Eradication on Healing of Iatrogenic Gastric Ulcer by Endoscopic Mucosal Resection | Phase 4 | Unknown | 232 | National Cancer Center Korea · Asan Medical Center · Korea University Hospital 외 3곳 | 2008-09 – 2010-12 |
| [NCT02401477](https://clinicaltrials.gov/study/NCT02401477) | Dual Therapy With High Doses of Ilaprazole and Amoxicillin for Helicobacter Pylori Infection | Phase 4 | Completed | 90 | Dongguk University Ilsan Hospital | 2014-12 – 2015-06 |
| [NCT02407119](https://clinicaltrials.gov/study/NCT02407119) | Effects of H. Pylori Eradication on the Gastric Preneoplastic Lesion and Neoplasm After ESD | Phase 3 | Active Not Recruiting | 470 | National Cancer Center, Korea | 2003-06 – 2030-06 |
| [NCT06751121](https://clinicaltrials.gov/study/NCT06751121) | Study to Evaluate the Efficacy and Safety of DWP14012-based Triple Therapy in Eradication of Helicobacter Pylori | Phase 3 | Completed | 461 | Asan Medical Center | 2024-02-06 – 2025-04-24 |
| [NCT03317223](https://clinicaltrials.gov/study/NCT03317223) | A Phase 3 Study to Evaluate the Efficacy and Safety of Triple Therapy With CJ-12420 in H. Pylori Positive Patients | Phase 3 | Completed | 350 | Yonsei University Severance Hospital | 2017-10-17 – 2019-01-24 |
| [NCT03498456](https://clinicaltrials.gov/study/NCT03498456) | Triple Therapy With Tegoprazan in H. Pylori Positive Patients | Phase 3 | Completed | 284 | Asan Medical Center | 2018-06-28 – 2019-12-31 |
| [NCT00797108](https://clinicaltrials.gov/study/NCT00797108) | A Study Of Intravenous Sulopenem And Oral PF-03709270 In Community Acquired Pneumonia That Requires Hospitalization | Phase 2 | Completed | 35 | Asan Medical Center, Division of Infectious Diseases | 2009-01 – 2009-06 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 21건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-amoxicillin-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200801301 | 아시박탐주1.5그램 | 무색투명한 바이알에 흰색~황백색 가루가 든 주사제 | (주)펜믹스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200801301/EE) | 유효 |
| 201109013 | 아목신캡슐250밀리그램(아목시실린)(수출용) | 백색의 가루가 들어있는 상부 청색, 하부 백색의 경질캡슐제 | 한국코러스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201109013/EE) | 유효 |
| 201109014 | 아목신캡슐500밀리그램(아목시실린)(수출용) | 백색의 가루가 들어있는 상부 적색, 하부 노랑색의 경질캡슐제 | 한국코러스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201109014/EE) | 유효 |
| 199200517 | 아모크라주1.2그램(아목시실린나트륨-클라불란산칼륨5:1) | 무색투명한 바이알에 흰색 또는 미백색의 가루가 든 주사제 | 건일제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199200517/EE) | 유효 |
| 200607737 | 유한아목시실린정250밀리그람(수출용) | 백색의 원형 제피정 | (주)유한양행 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200607737/EE) | 취하 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

이 외에도 유효 허가가 더 있으며, 아목시실린·클라불란산 복합 주사제(아모크라주, 아목크라주)와 아목시실린·설박탐 복합 주사제(썰타목스주) 등 복합제도 포함됩니다. 허가 건수와 상태는 빠른 개요와 위 표에 있습니다.

<!-- review:begin kr-lic-20261124b-amoxicillin-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “이 외에도 총 12건의 유효 허가가 있으며, 모두 단일 성분 허가로 분류되어 있습니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 이 약의 허가에는 다른 유효성분이 함께 들어 있는 복합제도 있으며, 허가 건수는 자료와 맞지 않아 빠른 개요와 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124b-amoxicillin-1 -->

<!-- review:begin kr-lf-20261225-amoxicillin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Amoxicillin의 자료에는 허가 20건이 있고, 그중 19건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M223098]아목시실린수화물 | 9 |
| 주성분 (MFDS 원문) | [M098790]클라불란산칼륨\|[M257302]아목시실린나트륨-클라불란산칼륨5:1\|[M020080]아목시실린나트륨 | 4 |
| 주성분 (MFDS 원문) | [M020079]아목시실린 | 2 |
| 주성분 (MFDS 원문) | [M020080]아목시실린나트륨\|[M020307]설박탐나트륨 | 2 |
| 주성분 (MFDS 원문) | [M020080]아목시실린나트륨\|[M257132]설박탐나트륨 | 1 |
| 주성분 (MFDS 원문) | [M020080]아목시실린나트륨 | 1 |
| 업체 | 한국코러스(주) | 2 |
| 업체 | 건일제약(주) | 2 |
| 업체 | 건일바이오팜주식회사 | 2 |
| 업체 | 알보젠코리아(주) | 2 |
| 업체 | (주)종근당 | 2 |
| 업체 | 그 밖에 7종 | 9 |
| 제형 구성 | 단일제 | 12 |
| 제형 구성 | 복합제 | 7 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 19건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-amoxicillin-1 -->

## 안전성 고려사항

- **약물 상호작용**: 수집된 데이터에서 100건의 상호작용이 확인되었습니다. 주요 항목은 다음과 같습니다.
  - **주의 필요(Major)**: Methotrexate, 콜레라 생백신(Vibrio cholerae CVD 103-HgR)
  - **중등도(Moderate)**: Doxycycline, Minocycline, Demeclocycline, Ethinylestradiol, Estradiol, Mycophenolate mofetil, Entecavir, Dicoumarol, Anisindione, Balsalazide 등
  - **경미(Minor)**: Allopurinol, Amiloride, Azithromycin, Clarithromycin, Erythromycin
- **지식 그래프상 금기 관련 질환**(허가 문서가 아닌 모델 지식 그래프 기준): 간부전·간질환, 신장질환, 담즙정체, 포르피린증, 긴 QT 증후군, 심실빈맥, 중증근무력증, *Clostridium difficile* 대장염, 골다공증, 골절, 전염성 단핵구증 등

허가사항의 경고 및 금기 항목은 허가 문서를 직접 확인해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
고아밀라아제혈증에 대한 임상시험과 문헌이 없고, 기전적 연결고리도 확인되지 않아 모델 점수(0.9963)만으로는 진행 근거가 부족합니다.

**진행하려면 필요한 것:**
- 허가 적응증 및 경고·금기 정보 확보 (허가사항 PDF 확인)
- 상세 작용 기전(MOA) 데이터 보완
- 고아밀라아제혈증과 Amoxicillin의 연관성을 뒷받침하는 전임상 또는 임상 근거
- 다른 후보(예: 패혈성 페스트)는 항균제로서의 타당성이 있어 별도 연구 질문으로 검토할 수 있으나, 베타락탐의 한계로 우선순위는 낮음

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: amoxicillin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=98e9274c-c02e-44d9-8cc5-17536ef03a77) |
| 2026-11-24 | 단일제·복합제 구분: “이 외에도 총 12건의 유효 허가가 있으며, 모두 단일 성분 허가로 분류되어 있습니다.” → 자료 기준으로 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 19건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

