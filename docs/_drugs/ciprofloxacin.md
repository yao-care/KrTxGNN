---
layout: default
title: Ciprofloxacin
parent: 모델 예측만 (L5)
nav_order: 216
drugbank_id: DB00537
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Ciprofloxacin: 예측 신규 적응증 미만성 피부경화증 (Diffuse Scleroderma) (근거 수준 L5). 기존 적응증: 세균 감염증 (항균제, 상세 허가 적응증은 허가사항 참조)"
monitor_inn: "CIPROFLOXACIN"
predicted_indications: ["diffuse scleroderma", "hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "punctate epithelial keratoconjunctivitis", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy"]
---

# Ciprofloxacin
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

## Ciprofloxacin: 세균 감염증에서 미만성 피부경화증으로
{: .text-alpha }

## 한 문장 요약

Ciprofloxacin(시프로플록사신)은 플루오로퀴놀론계 항균제로, 원래 세균 감염증 치료에 사용되었습니다.
TxGNN 모델은 **미만성 피부경화증(Diffuse Scleroderma)**에 효과가 있을 수 있다고 예측합니다.
다만 이 방향을 지지하는 근거는 **임상시험 0건**, **관련 문헌 2편**뿐이며, 그나마 효능을 직접 검증한 연구는 1편입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 세균 감염증 (항균제, 상세 허가 적응증은 허가사항 참조) |
| 예측 신규 적응증 | 미만성 피부경화증 (Diffuse Scleroderma) |
| TxGNN 예측 점수 | 0.9987 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Ciprofloxacin 처방 정보(Prescribing Information)의 “Mechanism of Action” 및 “Microbiology” 항목에 따르면(비공식 번역): “시프로플록사신은 플루오로퀴놀론계 항균제에 속한다. […] 시프로플록사신의 살균 작용은 세균의 DNA 복제, 전사, 복구 및 재조합에 필요한 효소인 토포이소머라제 II(DNA 자이라제) 및 토포이소머라제 IV(둘 다 제II형 토포이소머라제)의 억제로 인해 나타난다.” 영어 원문: "Ciprofloxacin is a member of the fluoroquinolone class of antibacterial agents. […] The bactericidal action of ciprofloxacin results from inhibition of the enzymes topoisomerase II (DNA gyrase) and topoisomerase IV (both Type II topoisomerases), which are required for bacterial DNA replication, transcription, repair, and recombination." ([DailyMed: Ciprofloxacin In Dextrose (ciprofloxacin) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cbbbf939-3219-4515-a48e-ca264daa4d07), 버전 2025-11-04; 확인일 2026-11-19). 알려진 정보에 따르면 시프로플록사신은 세균의 DNA gyrase와 topoisomerase IV를 억제하는 살균성 플루오로퀴놀론계 항균제입니다. 이 기전만으로는 자가면역성 결합조직질환인 피부경화증을 직접 설명하기 어렵습니다.

그래도 두 가지 간접적 연결고리가 있습니다.

- **항섬유화 가능성**: 2010년 연구가 피부경화증 환자의 피부에서 시프로플록사신의 항섬유화 효과를 평가했습니다. 피부경화증은 미세혈관 손상과 피부 및 장기의 과도한 섬유화가 특징이며, 현재 효과적인 약물 치료가 확립되어 있지 않습니다.
- **소장 세균 과증식(SIBO) 치료**: 전신 경화증(systemic sclerosis)에 흔한 위장관 합병증인 SIBO에 항균 작용이 도움이 될 수 있습니다. 이 경우는 질환 자체의 치료가 아니라 합병증 관리에 해당합니다.

TxGNN 점수(0.9987)는 매우 높지만, 이를 뒷받침할 임상 데이터는 아직 충분하지 않습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [20507401](https://pubmed.ncbi.nlm.nih.gov/20507401/) | 2010 | 대조 임상시험 (초록상 이중맹검 무작위, 설계 추가 확인 필요) | J Dermatol | 경구 시프로플록사신이 피부경화증 중증도를 낮추는지 평가한 연구입니다. 제공된 초록에는 결과가 포함되어 있지 않습니다. |
| [7728404](https://pubmed.ncbi.nlm.nih.gov/7728404/) | 1995 | 진단/관찰 연구 | Br J Rheumatol | 흡수장애 증상이 있는 전신 경화증 환자 24명에서 소장 세균 과증식을 검출한 연구입니다. 시프로플록사신의 효능을 직접 검증한 연구는 아닙니다. |

<!-- review:begin kr-lt-20261225-ciprofloxacin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Ciprofloxacin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT05199324](https://clinicaltrials.gov/study/NCT05199324) | Early Oral Switch for Uncomplicated Gram-negative Bacteraemia | Phase 4 | Completed | 720 | Seoul National University Bandang Hospital · Samsung Medical Center | 2022-06-03 – 2026-07-23 |
| [NCT01265173](https://clinicaltrials.gov/study/NCT01265173) | Comparison of Efficacy of Cefotaxime, Ceftriaxone, and Ciprofloxacin for the Treatment of SBP in Patients With LC | Phase 4 | Completed | 261 | Korea University Ansan Hospital · Korea University Anam Hospital | 2007-04 – 2018-06 |
| [NCT01542801](https://clinicaltrials.gov/study/NCT01542801) | Norfloxacin Versus Ciprofloxacin for Spontaneous Bacterial Peritonitis (SBP) Prevention | Phase 4 | Completed | 124 | Korea University Ansan Hospital · Soonchunhyang University College of Medicine, Bucheon Hospital · Soonchunhyang University College of Medicine, Cheonan Hospital 외 4곳 | 2011-08 – 2016-04 |
| [NCT01599806](https://clinicaltrials.gov/study/NCT01599806) | Ceftazidime-Avibactam Compared With Doripenem Followed by Oral Therapy for Hospitalized Adults With Complicated UTIs (Urinary Tract Infections) | Phase 3 | Completed | 641 | Research Site | 2012-10 – 2014-08 |
| [NCT01595438](https://clinicaltrials.gov/study/NCT01595438) | Ceftazidime-Avibactam Compared With Doripenem Followed by Oral Therapy for Hospitalized Adults With Complicated UTIs (Urinary Tract Infections) | Phase 3 | Completed | 598 | Research Site | 2012-10 – 2014-08 |
| [NCT02106832](https://clinicaltrials.gov/study/NCT02106832) | Ciprofloxacin Dry Powder for Inhalation (DPI) in Non-cystic Fibrosis Bronchiectasis (Non-CF BE) | Phase 3 | Completed | 521 | Daejeon · Bucheon-si · Incheon Gwangyeogsi, 외 3곳 | 2014-04-30 – 2016-10-19 |
| [NCT02104245](https://clinicaltrials.gov/study/NCT02104245) | Phase 3 Study With Ciprofloxacin Dispersion for Inhalation in Non-CF Bronchiectasis (ORBIT-4) | Phase 3 | Completed | 304 | Suwon · Daegu · Seoul | 2014-05-28 – 2016-10 |
| [NCT01515007](https://clinicaltrials.gov/study/NCT01515007) | Phase 3 Study With Ciprofloxacin Dispersion for Inhalation in Non-CF Bronchiectasis (ORBIT-3) | Phase 3 | Completed | 278 | Busan · Seoul | 2014-03-31 – 2016-10 |
| [NCT02011841](https://clinicaltrials.gov/study/NCT02011841) | Rifaximin for the Secondary Prevention of Spontaneous Bacterial Peritonitis Recurrence in Cirrhotic Patients | Phase 3 | Withdrawn | 0 | Seoul National University Hospital | 2014-01 – 2015-12 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 9건이 확인되었고 그중 9건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-ciprofloxacin-1 -->

## 한국 시판 정보

시프로플록사신 허가증 건수와 상태는 빠른 개요와 아래 표에 있습니다. 주요 허가 5건은 다음과 같습니다.

<!-- review:begin kr-lic-20261124c-ciprofloxacin-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “시프로플록사신 단일제 허가증이 총 20건이며, 모두 유효합니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 이 자료에는 허가의 일부만 수록되어 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-ciprofloxacin-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200701814 | 키노베스정500밀리그램(시프로플록사신염산염)(수출용) | 흰색의 타원형 필름코팅정제 | 삼진제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200701814/EE) | 유효 |
| 201802241 | 씨플로정(시프로플록사신염산염) | 흰색-미황색의 원형 필름코팅정 | (주)에이프로젠바이오로직스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201802241/EE) | 유효 |
| 199201561 | 씨록주사2mg/ml(시프로플록사신)(수출명:CyrocinInj.2mg/ml,CipicinInj.2mg/ml) | 무색-미황색의 투명한 액이 든 무색 바이알 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199201561/EE) | 유효 |
| 200100346 | 대한시프로플록사신주 | 폴리프로필렌, 다층필름플라스틱용기 또는 유리용기에 충진된 무색-미황색의… | 대한약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200100346/EE) | 유효 |
| 200103045 | 명문시프로플록사신주사 | 1법 : 무색-미황색의 투명한 액이 들어있는 무색 투명한 바이알 2법 :… | 명문제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200103045/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-ciprofloxacin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Ciprofloxacin의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M091139]시프로플록사신 | 10 |
| 주성분 (MFDS 원문) | [M242850]시프로플록사신염산염 | 4 |
| 주성분 (MFDS 원문) | [M259752]시프로플록사신 | 3 |
| 주성분 (MFDS 원문) | [M095543]염산시프로플록사신 | 3 |
| 업체 | (주)팜젠사이언스 | 2 |
| 업체 | 일동제약(주) | 2 |
| 업체 | 삼진제약(주) | 1 |
| 업체 | (주)에이프로젠바이오로직스 | 1 |
| 업체 | 한국유나이티드제약(주) | 1 |
| 업체 | 그 밖에 13종 | 13 |
| 제형 구성 | 단일제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-ciprofloxacin-1 -->

## 안전성 고려사항

- **지식그래프 기반 금기 관련 질환** (허가사항 문구가 아닌 TxGNN 지식그래프의 약물-질환 금기 연결 기준):
  - 심장·대사: QT 연장 증후군(가족성 포함), torsades de pointes, 칼륨 결핍
  - 신경·근육: 간질, 말초신경병증, 중증 근무력증, 신경근접합부 질환
  - 건·관절: 건염, 아킬레스건 점액낭염, 골극, 견관절 주위염, 종골 가시
  - 기타: 신장 질환, *Clostridium difficile* 대장염, 신생아 괴사성 장염 등
- **약물 상호작용**: 조회된 상호작용은 총 100건입니다. 주요(Major) 등급으로 확인된 약물은 다음과 같습니다.
  - 코르티코스테로이드: hydrocortisone, triamcinolone, dexamethasone, betamethasone
  - 기타: bupropion
  - 피부경화증 환자는 스테로이드를 병용할 가능성이 있어 병용 시 주의가 필요합니다.
- 중등도(Moderate) 등급에는 메트포르민, 피오글리타존 등 혈당강하제, 아스피린, 로페라마이드 등이 포함됩니다.
- 피부경화증은 말초신경 및 근골격계 증상이 흔하므로, 위의 신경·건 관련 금기 항목을 환자 선별 시 특히 고려해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
미만성 피부경화증에 대한 근거는 문헌 2편뿐이며, 효능을 직접 검토한 연구는 1편이고 그 결과도 확인되지 않았습니다. 등록된 임상시험이 없고 기전적 연결도 간접적이어서, 높은 TxGNN 점수(0.9987)만으로 진행을 권장하기 어렵습니다.

**진행하려면 필요한 것:**
- PMID 20507401 전문을 확인하여 시험 설계, 표본 크기, 평가변수, 결과 검증
- 상세한 약물 작용 기전(MOA) 데이터 확보 및 항섬유화 기전의 전임상 근거 보강
- 허가사항의 경고·금기 정보 확보 (현재 확인되지 않아 안전성 사전 검토를 진행할 수 없음)
- 건·신경 독성 위험을 고려한 피부경화증 환자 대상 안전성 평가 계획 수립

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Ciprofloxacin In Dextrose (ciprofloxacin) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cbbbf939-3219-4515-a48e-ca264daa4d07) |
| 2026-11-24 | 단일·복합 표기: “시프로플록사신 단일제 허가증이 총 20건이며, 모두 유효합니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 9건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

