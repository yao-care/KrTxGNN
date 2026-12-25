---
layout: default
title: Levofloxacin
parent: 모델 예측만 (L5)
nav_order: 473
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-25
monitor_inn: "Levofloxacin"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "congenital hematological disorder"]
description: "Levofloxacin: 예측 신규 적응증 점상 상피성 각결막염 (punctate epithelial keratoconjunctivitis) (근거 수준 L5). 기존 적응증: ○ 유효균종 황색포도구균, 표피포도구균, 화농연쇄구균, 폐렴연쇄구균, 헤모필루스 인플루엔자, 헤모필루스…"
---

# Levofloxacin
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

## Levofloxacin: 점상 상피성 각결막염 (punctate epithelial keratoconjunctivitis)
{: .text-alpha }

## 한 문장 요약

Levofloxacin은 광범위 플루오로퀴놀론계 항균제입니다. TxGNN 모델은 **점상 상피성 각결막염(punctate epithelial keratoconjunctivitis)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 연구한 임상시험은 없고 관련 문헌은 **1편**(미포자충 각결막염 집단 발생 보고)뿐이며 Levofloxacin의 효과를 보여주지 못합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | ○ 유효균종 황색포도구균, 표피포도구균, 화농연쇄구균, 폐렴연쇄구균, 헤모필루스 인플루엔자, 헤모필루스 파라인플루엔자, 폐렴 막대균, 모락셀라 카타랄리스, 클라미디아 뉴모니아, 레지오넬라 뉴모니아, 엔테로콕쿠스 피칼리스, 엔테로박터 클로아카이, 대장균, 프로테우스 미라빌리스, 녹농균… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200705151/EE)) |
| 예측 신규 적응증 | 점상 상피성 각결막염 (punctate epithelial keratoconjunctivitis) |
| TxGNN 예측 점수 | 0.9992 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Levofloxacin 처방 정보(Prescribing Information)의 “Mechanism of Action” 및 “Microbiology” 항목에 따르면(비공식 번역): “레보플록사신은 플루오로퀴놀론계 항균제에 속한다. […] 레보플록사신은 퀴놀론계 항균제인 라세미체 오플록사신의 L-이성질체이다. 오플록사신의 항균 활성은 주로 L-이성질체에 있다. 레보플록사신 및 기타 플루오로퀴놀론계 항균제의 작용 기전은 DNA 복제, 전사, 복구 및 재조합에 필요한 효소인 세균의 토포이소머라제 IV 및 DNA 자이라제(둘 다 제II형 토포이소머라제임)의 억제를 포함한다.” 영어 원문: "Levofloxacin is a member of the fluoroquinolone class of antibacterial agents. […] Levofloxacin is the L-isomer of the racemate, ofloxacin, a quinolone antimicrobial agent. The antibacterial activity of ofloxacin resides primarily in the L-isomer. The mechanism of action of levofloxacin and other fluoroquinolone antimicrobials involves inhibition of bacterial topoisomerase IV and DNA gyrase (both of which are type II topoisomerases), enzymes required for DNA replication, transcription, repair and recombination." ([DailyMed: levofloxacin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=814450ae-439e-4a5d-8c60-9b21b6f14be5), 버전 2026-11-05; 확인일 2026-11-19). 알려진 정보로 Levofloxacin은 광범위 항균 활성을 가진 플루오로퀴놀론계 약물이며, 안과용 플루오로퀴놀론은 세균성 결막염에 사용됩니다. 한국에는 점안액 제형의 허가도 있습니다.

그러나 점상 상피성 각결막염은 바이러스(아데노바이러스) 또는 미포자충에 의한 경우가 많고, 플루오로퀴놀론은 이들 병원체에 대한 확립된 활성이 없습니다. 연결된 유일한 문헌도 미포자충 각결막염 집단 발생 보고로, Levofloxacin의 이득을 보여주지 않습니다. 높은 예측 점수는 모델의 예측일 뿐 임상적 근거가 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [30055152](https://pubmed.ncbi.nlm.nih.gov/30055152/) | 2018 | 집단 발생 보고 | American Journal of Ophthalmology | 대만 수영장 물 오염과 관련된 미포자충 각결막염 집단 발생 보고. Levofloxacin의 효과에 대한 자료는 없음 |

<!-- review:begin kr-lt-20261225-levofloxacin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Levofloxacin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02618057](https://clinicaltrials.gov/study/NCT02618057) | Effects of Oral Steroid in Mycoplasma Pneumoniae Pneumonia | Phase 4 | Unknown | 80 | Seoul National University Children's Hospital | 2016-06 – 2020-12 |
| [NCT00840580](https://clinicaltrials.gov/study/NCT00840580) | Effect on Wound Healing of Vigamox Versus Cravit | Phase 4 | Completed | 79 | Seoul | 2009-01 |
| [NCT02573610](https://clinicaltrials.gov/study/NCT02573610) | Study of DE-108 Ophthalmic Solution in Patients Who Are Scheduled for Cataract Surgery | Phase 3 | Completed | 576 | Kyungpook National University Hospital · Asan Medical Center · Kim's eye Hospital 외 3곳 | 2015-09-21 – 2017-03-31 |
| [NCT02166476](https://clinicaltrials.gov/study/NCT02166476) | Efficacy/Safety of Meropenem-Vaborbactam Compared to Piperacillin-Tazobactam in Adults With cUTI and AP | Phase 3 | Completed | 550 | Gyeonggi-do | 2014-11-20 – 2016-04-28 |
| [NCT00453349](https://clinicaltrials.gov/study/NCT00453349) | A Trial Comparing Moxifloxacin Versus Levofloxacin Plus Metronidazole In Uncomplicated Pelvic Inflammatory Disease | Phase 3 | Completed | 460 | Seoul | 2007-01 – 2008-05 |
| [NCT01055145](https://clinicaltrials.gov/study/NCT01055145) | Comparison of the Effect Between Levofloxacin and Moxifloxacin Among MDR-TB Patients | Phase 3 | Terminated | 182 | Korea University Ansan Hospital · Catholic University of Korea Bucheon St. Mary's Hospital · Bundang CHA Hospital 외 26곳 | 2010-03 – 2012-10 |
| [NCT02619994](https://clinicaltrials.gov/study/NCT02619994) | Treatment Shortening of MDR-TB Using Existing and New Drugs | Phase 2 | Completed | 214 | Division of Pulmonology and Critical Care Medicine, Department of Internal Medicine and Lung Institute of Medical Research Center, Seoul National University College of Medicine | 2016-01 – 2021-06 |
| [NCT06977347](https://clinicaltrials.gov/study/NCT06977347) | Appropriateness of Antibiotic Combination Therapy for Severe Community-acquired Pneumonia in South Korea | N/A | Not Yet Recruiting | 100 | Hanyang University Seoul Hospital | 2025-06-15 – 2027-02-01 |
| [NCT02212795](https://clinicaltrials.gov/study/NCT02212795) | Evaluation of Pharmacokinetics Profiles and Bactericidal Activity of Zabofloxacin | Phase 1 | Completed | 18 | Chonbuk National University Hospital | 2014-05 – 2014-09 |
| [NCT02128308](https://clinicaltrials.gov/study/NCT02128308) | Clinical Trial to Investigate the Pharmacokinetics of Second-Line Anti-Tuberculosis Agents | Phase 1 | Completed | 16 | Seoul National University Bundang Hospital | 2013-11 – 2014-01 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 10건이 확인되었고 그중 10건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-levofloxacin-1 -->

## 한국 시판 정보

일부 허가만 발췌한 목록입니다(허가 건수와 상태는 빠른 개요 참조). 허가 적응증은 허가사항 문서 링크로만 제공되어 요약할 수 없으며, 상세 내용은 해당 허가사항을 참조하세요.

<!-- review:begin kr-lic-20261125c-levofloxacin-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “일부 허가만 발췌한 목록입니다(총 20건).” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-25 데이터) 기준으로 수정했습니다: 이 페이지의 자료는 허가의 일부만 수록하고 있어(빠른 개요에 「최소 …건」으로 표시), 본문에 쓴 건수가 전체 건수가 아닙니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125c-levofloxacin-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199400461 | 제일크라비트정(레보플록사신) | 이 약은 백색-미황백색의 필름코팅정이다. | 제일약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199400461/EE) | 유효 |
| 199800676 | 크라비트주(레보플록사신) | 녹색을 띤 황색의 투명한 액이 들어있는 주사용 바이알 | 제일약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199800676/EE) | 유효 |
| 200600109 | 크라비트정500밀리그람(레보플록사신) | 이 약은 복숭아색의 장방형 필름코팅정이다. | 제일약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200600109/EE) | 유효 |
| 200400034 | 레포신주(레보플록사신) | 엷은 녹색을 띤 황색의 투명한 액이 든 바이알 | 신풍제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200400034/EE) | 유효 |
| 201308471 | 카바스타점안액(레보플록사신수화물) | 차광 플라스틱 용기에 든 미황색 - 담황색의 투명한 용액 | 대화제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201308471/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-levofloxacin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Levofloxacin의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M085584]레보플록사신 | 19 |
| 주성분 (MFDS 원문) | [M251128]레보플록사신수화물\|[M085584]레보플록사신 | 1 |
| 업체 | 제일약품(주) | 4 |
| 업체 | (주)동구바이오제약 | 3 |
| 업체 | 안국약품(주) | 2 |
| 업체 | 한국코러스(주) | 2 |
| 업체 | 신풍제약(주) | 2 |
| 업체 | 그 밖에 7종 | 7 |
| 제형 구성 | 단일제 | 19 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-levofloxacin-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건이 조회되었으며, 주요 등급(Major)으로는 Tramadol, Hydrocortisone이 있습니다. 중등도(Moderate) 상호작용으로는 Abiraterone, Acarbose, Famotidine, Formoterol, Ketorolac, Ibuprofen, Metformin, Pioglitazone 등이 있습니다. 경미(Minor) 등급으로는 Paclitaxel, Aldesleukin, Altretamine 등이 있습니다.

그 외 경고·금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
이 질환을 직접 다룬 임상시험이 없고 문헌도 Levofloxacin의 효과를 뒷받침하지 않아 근거 수준이 L5입니다. 원인이 바이러스 또는 미포자충인 경우가 많아 항균제의 기전상 근거도 약합니다.

**진행하려면 필요한 것:**
- 점상 상피성 각결막염에서 Levofloxacin의 효과를 직접 평가한 임상 또는 전임상 연구
- 허가사항 기반의 경고·금기 정보 확보
- 상세 작용 기전(MOA) 자료
- 원인 병원체(세균, 바이러스, 미포자충)별 적용 가능성 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: levofloxacin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=814450ae-439e-4a5d-8c60-9b21b6f14be5) |
| 2026-11-25 | 허가 건수: “일부 허가만 발췌한 목록입니다(총 20건).” → 건수를 쓰지 않도록 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 10건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

