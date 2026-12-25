---
layout: default
title: Clarithromycin
parent: 모델 예측만 (L5)
nav_order: 219
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-25
description: "Clarithromycin: 예측 신규 적응증 다클론성 과점도 증후군 (Polyclonal Hyperviscosity Syndrome) (근거 수준 L5). 기존 적응증: ○ 유효균종 황색포도구균, 폐렴연쇄구균, 스트렙토콕쿠스 피오게네스(그룹 A-베타용혈성), 리스테리아…"
monitor_inn: "CLARITHROMYCIN"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "punctate epithelial keratoconjunctivitis", "blood group incompatibility"]
---

# Clarithromycin
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **5** 건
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

## Clarithromycin: 세균 감염증에서 다클론성 과점도 증후군으로
{: .text-alpha }

## 한 문장 요약

Clarithromycin은 마크로라이드 계열 항생제로, 한국에서 허가되어 시판되고 있습니다(허가 건수와 상태는 빠른 개요 참조).
TxGNN 모델은 **다클론성 과점도 증후군(Polyclonal Hyperviscosity Syndrome)**에 효과가 있을 수 있다고 예측하지만, 이를 지지하는 **임상시험은 0건, 문헌도 0편**으로 모델 예측만 존재합니다.

<!-- review:begin kr-lic-20261124c-clarithromycin-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “Clarithromycin은 마크로라이드 계열 항생제로, 한국에서 단일제로 20건의 허가증이 유효하게 시판되고 있습니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 이 자료에는 허가의 일부만 수록되어 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-clarithromycin-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | ○ 유효균종 황색포도구균, 폐렴연쇄구균, 스트렙토콕쿠스 피오게네스(그룹 A-베타용혈성), 리스테리아 모노사이토제니 스, 스트렙토콕쿠스 아갈락티에(그룹 B), 스트렙토콕쿠스 비리단스, 인플루엔자균, 파라인플루엔자균, 모락 셀라 카타랄리스, 레기오넬라 뉴모필라, 보르데텔라 백일해… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201906074/EE)) |
| 예측 신규 적응증 | 다클론성 과점도 증후군 (Polyclonal Hyperviscosity Syndrome) |
| TxGNN 예측 점수 | 0.9935 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Clarithromycin 처방 정보(Prescribing Information)의 “Mechanism of Action” 및 “Microbiology” 항목에 따르면(비공식 번역): “클라리스로마이신은 마크로라이드계 항균제이다. […] 클라리스로마이신은 감수성 세균의 50S 리보솜 소단위에 결합하여 단백질 합성을 억제함으로써 항균 작용을 나타낸다.” 영어 원문: "Clarithromycin is a macrolide antimicrobial drug. […] Clarithromycin exerts its antibacterial action by binding to the 50S ribosomal subunit of susceptible bacteria resulting in inhibition of protein synthesis." ([DailyMed: clarithromycin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ba216276-b0bd-420a-9e0d-090bdfcc2460), 버전 2026-11-12; 확인일 2026-11-19). 알려진 정보에 따르면 Clarithromycin은 마크로라이드계 항생제이며, 항균 작용 외에 면역조절 및 항염증 작용이 보고되어 있습니다.

다만 다클론성 과점도 증후군은 다클론성 면역글로불린 증가로 혈액 점도가 높아지는 상태입니다. Clarithromycin과의 기전적 연결은 이번 데이터에서 확인되지 않으며, 추정 수준에 머뭅니다. 높은 TxGNN 점수 외에 이를 뒷받침하는 근거가 없습니다.

참고로 같은 약물에 대해 예측된 다른 후보는 다음과 같습니다.

| 순위 | 예측 질환 | 점수 | 근거 수준 | 비고 |
|------|----------|------|----------|------|
| 2 | 고아밀라아제혈증 (Hyperamylasemia) | 0.9935 | L5 | 증례 보고 1편, 간접적 연관 |
| 3 | 선천성 무알부민혈증 | 0.9921 | L5 | 근거 없음, 생물학적 개연성 매우 낮음 |
| 4 | 점상 상피성 각결막염 | 0.9911 | L5 | 관찰 연구 1편, 마크로라이드의 안구 표면 염증 적용 가능성 |
| 5 | 혈액형 부적합 | 0.9907 | L5 | 근거 없음 |

<!-- review:begin kr-lt-20261225-clarithromycin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Clarithromycin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01922765](https://clinicaltrials.gov/study/NCT01922765) | Concomitant Therapy of H. Pylori | Phase 4 | Unknown | 540 | Yeouido St. Mary's Hospital | 2013-08 – 2014-02 |
| [NCT03130452](https://clinicaltrials.gov/study/NCT03130452) | Helicobacter Pylori Eradication Study | Phase 4 | Completed | 423 | Inje University Busan Paik hosipital | 2016-12-17 – 2019-05-31 |
| [NCT00990405](https://clinicaltrials.gov/study/NCT00990405) | Clinical Study to Evaluate the Efficacy and the Safety of Eradication Therapy for Helicobacter Pylori in Functional Dyspepsia | Phase 4 | Unknown | 400 | Korean Society of Helicobacter and Upper GI Research | 2009-10 – 2010-12 |
| [NCT03220542](https://clinicaltrials.gov/study/NCT03220542) | The Effect of Broccoli Sprout Extract and Probiotics for Eradication of Helicobacter Pylori | Phase 4 | Unknown | 360 | Kyung Hee University Hospital | 2016-01 – 2019-12-31 |
| [NCT01887249](https://clinicaltrials.gov/study/NCT01887249) | 15-day Sequential Therapy for Helicobacter Pylori Infection in Korea | Phase 4 | Completed | 287 | Seoul National University Bundang Hospital | 2010-05 – 2013-07 |
| [NCT03065868](https://clinicaltrials.gov/study/NCT03065868) | Effect of H. Pylori Eradication on the Fate of H. Pylori-associated Gastric Polyp | Phase 4 | Completed | 32 | Su Youn Nam | 2015-12-09 – 2019-04-30 |
| [NCT02407119](https://clinicaltrials.gov/study/NCT02407119) | Effects of H. Pylori Eradication on the Gastric Preneoplastic Lesion and Neoplasm After ESD | Phase 3 | Active Not Recruiting | 470 | National Cancer Center, Korea | 2003-06 – 2030-06 |
| [NCT06751121](https://clinicaltrials.gov/study/NCT06751121) | Study to Evaluate the Efficacy and Safety of DWP14012-based Triple Therapy in Eradication of Helicobacter Pylori | Phase 3 | Completed | 461 | Asan Medical Center | 2024-02-06 – 2025-04-24 |
| [NCT03317223](https://clinicaltrials.gov/study/NCT03317223) | A Phase 3 Study to Evaluate the Efficacy and Safety of Triple Therapy With CJ-12420 in H. Pylori Positive Patients | Phase 3 | Completed | 350 | Yonsei University Severance Hospital | 2017-10-17 – 2019-01-24 |
| [NCT03498456](https://clinicaltrials.gov/study/NCT03498456) | Triple Therapy With Tegoprazan in H. Pylori Positive Patients | Phase 3 | Completed | 284 | Asan Medical Center | 2018-06-28 – 2019-12-31 |
| [NCT01503606](https://clinicaltrials.gov/study/NCT01503606) | Duration of Antibiotics Treatment With Cefazolin and Clarithromycin in Women With Preterm Premature Rupture of Membrane | Phase 3 | Completed | 151 | Samsung Medical center, Sungkyunkwan University School of Medicine | 2011-10 – 2021-12 |
| [NCT04630145](https://clinicaltrials.gov/study/NCT04630145) | A Study of Bedaquiline Administered as Part of a Treatment Regimen With Clarithromycin and Ethambutol in Adult Patients With Treatment-refractory Myco… | Phase 2/3 | Completed | 129 | Chonnam National University Hospital · The Catholic University of Korea, Incheon St. Mary's Hospital · Asan Medical Center 외 1곳 | 2021-01-08 – 2025-11-14 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 25건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-clarithromycin-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201906074 | 클래리마신정500mg(클래리트로마이신) | 노란색의 타원형 필름코팅정 | (주)마더스제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201906074/EE) | 유효 |
| 201507840 | 클라이신정500mg(클래리트로마이신) | 황색의 장방형 필름코팅정 | (주)씨티씨바이오 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201507840/EE) | 유효 |
| 201902148 | 클래정250mg(클래리트로마이신) | 노란색의 타원형 필름코팅정 | (주)보령바이오파마 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201902148/EE) | 유효 |
| 200707458 | 크래리신정500밀리그램(클래리트로마이신) | 바닐라향이 나는 노란색의 장방형 필름코팅정 | 명문제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200707458/EE) | 유효 |
| 201604097 | 클래니즈정250mg(클래리트로마이신) | 바닐라향이 나는 노란색의 타원형 필름코팅정 | (주)휴온스메디텍 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201604097/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

이 외에도 건조시럽(수출용)을 포함한 유효 허가가 더 있습니다(허가 건수와 상태는 빠른 개요 참조).

<!-- review:begin kr-lic-20261125c-clarithromycin-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “이 외에도 건조시럽(수출용)을 포함해 총 20건이 유효합니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-25 데이터) 기준으로 수정했습니다: 이 페이지의 자료는 허가의 일부만 수록하고 있어(빠른 개요에 「최소 …건」으로 표시), 본문에 쓴 건수가 전체 건수가 아닙니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125c-clarithromycin-1 -->

<!-- review:begin kr-lf-20261225-clarithromycin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Clarithromycin의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M223198]클래리트로마이신 | 18 |
| 주성분 (MFDS 원문) | [M222887]클래리트로마이신 | 2 |
| 업체 | (주)마더스제약 | 1 |
| 업체 | (주)씨티씨바이오 | 1 |
| 업체 | (주)보령바이오파마 | 1 |
| 업체 | 명문제약(주) | 1 |
| 업체 | (주)휴온스메디텍 | 1 |
| 업체 | 그 밖에 15종 | 15 |
| 제형 구성 | 단일제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-clarithromycin-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건이 조회되었으며, 그중 일부는 다음과 같습니다.
  - 주요(Major): Abemaciclib, Fentanyl, Acalabrutinib
  - 중등도(Moderate): Paclitaxel, Tramadol, Nifedipine, Ethinylestradiol, Hydrocortisone 등
  - 경미(Minor): Dolutegravir, Zidovudine, Loratadine
- **지식 그래프상 금기 관련 질환**(허가사항이 아닌 모델 지식 그래프 기준): QT 연장 증후군, 심실 빈맥, 토르사드 드 푸앵트, 간부전·간질환, 신장 질환, 포르피린증, 중증 근무력증, 담즙정체, 골다공증, *Clostridium difficile* 대장염 등.

허가사항상의 경고 및 금기는 이번 데이터에 없으므로, 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
다클론성 과점도 증후군에 대해서는 임상시험과 문헌이 전혀 없고 TxGNN 점수만 있어 근거 수준이 L5입니다. 기전 데이터도 없어 개연성을 평가할 수 없습니다. 허가사항의 경고·금기 정보도 확보되지 않아 안전성 검토를 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 허가사항(첨부문서) 확보: 적응증, 경고, 금기 (현재 차단 수준의 누락)
- 작용 기전(MOA) 데이터 보완 (DrugBank 조회)
- 다클론성 과점도 증후군 관련 문헌 및 임상시험 탐색
- 근거가 상대적으로 나은 후보(점상 상피성 각결막염, L4)에 대한 전문 검토로 우선순위 재평가
- QT 연장 및 CYP3A4 관련 상호작용 등 심장·약물 상호작용 위험 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: clarithromycin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ba216276-b0bd-420a-9e0d-090bdfcc2460) |
| 2026-11-24 | 단일·복합 표기: “Clarithromycin은 마크로라이드 계열 항생제로, 한국에서 단일제…” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-25 | 허가 건수: “이 외에도 건조시럽(수출용)을 포함해 총 20건이 유효합니다.” → 건수를 쓰지 않도록 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

