---
layout: default
title: Fluorouracil
parent: 모델 예측만 (L5)
nav_order: 359
evidence_level: L5
indication_count: 9
monitor_inn: "Fluorouracil"
predicted_indications: ["botryoid-type embryonal rhabdomyosarcoma of the vagina", "rhabdomyosarcoma (disease)", "parameningeal embryonal rhabdomyosarcoma", "embryonal extrahepatic bile duct rhabdomyosarcoma", "prostate embryonal rhabdomyosarcoma", "extrahepatic bile duct rhabdomyosarcoma", "sickle cell-hemoglobin E disease syndrome", "sickle cell-hemoglobin c disease syndrome", "sickle cell-hemoglobin d disease syndrome"]
last_modified_at: 2026-11-24
description: "Fluorouracil: 예측 신규 적응증 질의 포도상 배아형 횡문근육종 (근거 수준 L5). 기존 적응증: 다음과 같은 질환의 자각적 및 타각적 증상의 완화 1. 암종: 결장암, 직장암, 유방암, 위암, 간암…"
---

# Fluorouracil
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

## Fluorouracil: 허가 적응증에서 질의 포도상 배아형 횡문근육종으로
{: .text-alpha }

## 한 문장 요약

Fluorouracil은 항대사 계열 세포독성 항암제로, 한국에서 주사제 등의 허가증이 등록되어 있습니다(허가 건수와 상태는 빠른 개요 참조). TxGNN 모델은 **횡문근육종(Rhabdomyosarcoma)**에 효과가 있을 수 있다고 예측하지만, 해당 질환을 직접 다룬 임상시험은 없고 문헌도 오래된 리뷰와 증례 보고에 그칩니다. 따라서 근거는 사실상 모델 예측 수준(L5)입니다.

<!-- review:begin kr-lic-20261124c-fluorouracil-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “Fluorouracil은 항대사 계열 세포독성 항암제로, 한국에서 단일제 주사제 등 7건의 허가증이 등록되어 있습니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목에는 단일 성분 제제와 복합 성분 제제가 함께 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-fluorouracil-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 다음과 같은 질환의 자각적 및 타각적 증상의 완화 1. 암종: 결장암, 직장암, 유방암, 위암, 간암, 췌장암, 난소암, 자궁암 2. 다음 질환에 대해서는 다른 항종양제 또는 방사선요법과 병용: 식도암, 폐암, 악암, 설암 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202402958/EE)) |
| 예측 신규 적응증 | 질확 배아형(botryoid) 횡문근육종 (최상위 예측), 횡문근육종 등 |
| TxGNN 예측 점수 | 0.9975 (최상위 예측 기준) |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 7건 / 전체 8건) |
| 허가증 수 | 8건 (유효 7건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Fluorouracil 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “플루오로우라실은 데옥시리보핵산(DNA)의 합성을 방해하고 그보다 적은 정도로 리보핵산(RNA)의 형성을 억제하는 뉴클레오시드 대사 억제제이며, 이러한 작용은 빠르게 증식하는 세포에 영향을 미쳐 세포 사멸을 초래할 수 있다. 플루오로우라실은 세 가지 주요 활성 대사체인 5-플루오로-2′-데옥시우리딘-5′-일인산(FdUMP), 5-플루오로우리딘-5′삼인산(FUTP) 및 5-플루오로-2′-데옥시우리딘-5′-삼인산(FdUTP)으로 전환된다.” 영어 원문: "Fluorouracil is a nucleoside metabolic inhibitor that interferes with the synthesis of deoxyribonucleic acid (DNA) and to a lesser extent inhibits the formation of ribonucleic acid (RNA); these affect rapidly growing cells and may lead to cell death. Fluorouracil is converted to three main active metabolites: 5-fluoro-2′-deoxyuridine-5′-monophosphate (FdUMP), 5-fluorouridine-5′triphosphate (FUTP) and 5-fluoro-2′-deoxyuridine-5′-triphosphate (FdUTP)." ([DailyMed: Favlyxa (fluorouracil) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1daf714b-704c-4bcc-b6e0-6f0eb2bfe66b), 버전 2026-10-23; 확인일 2026-11-19). 알려진 정보에 따르면 Fluorouracil은 티미딜산 합성효소를 억제하는 피리미딘 항대사제로, 빠르게 분열하는 세포의 DNA/RNA 합성을 방해합니다. 이런 세포독성 기전은 빠르게 증식하는 소아 육종에서도 이론상 가능합니다.

다만 표준 횡문근육종 요법(예: VAC)은 fluorouracil에 의존하지 않습니다. 높은 예측 점수는 임상 활성보다는 TxGNN 모델(딥러닝)이 관련 질환 간에 학습한 유사성을 반영했을 가능성이 있으며, 생물학적 근거는 아닙니다. 담도 암 등 소화기 암에서의 사용 이력이 담도 횡문근육종 예측에 영향을 주었을 수도 있습니다.

상위 예측 9건 중 3건은 겸상적혈구 증후군(sickle cell-hemoglobin E, C, D)입니다. 태아 헤모글로빈 유도라는 이론적 연결고리는 있으나, 근거가 없고 골수억제 등 독성이 커서 만성 비악성 질환에는 부적합해 보입니다. 세 질환의 점수(0.9962)가 동일한 것은 질환별 근거가 아니라 TxGNN 모델(딥러닝)이 관련 질환 간에 학습한 유사성을 반영했기 때문일 수 있으며, 생물학적 근거는 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

횡문근육종 예측에 대해 검색된 문헌은 다음과 같으며, 어느 것도 횡문근육종에서 fluorouracil을 직접 평가한 대조 연구가 아닙니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [3884137](https://pubmed.ncbi.nlm.nih.gov/3884137/) | 1985 | Review | Cancer | 소아 육종(횡문근육종 포함)에서 보조 항암화학요법의 가치 검토 |
| [6277228](https://pubmed.ncbi.nlm.nih.gov/6277228/) | 1981 | Review | Ann Acad Med Singapore | 항암화학요법으로 치료 가능한 암 종류 개관(횡문근육종 등 소아암 포함) |
| [42483493](https://pubmed.ncbi.nlm.nih.gov/42483493/) | 2026 | Case report | Case Rep Oncol Med | 젊은 성인 설(舌) 횡문근육종 증례. 시스플라틴+5-FU 요법에서 질병 진행, 이후 다단계 병합요법 시행 |
| [3951398](https://pubmed.ncbi.nlm.nih.gov/3951398/) | 1986 | Cohort | Med Pediatr Oncol | 소아 비인두 미분화 암종 치료 경험(횡문근육종과 직접 관련 없음) |

담도 횡문근육종 예측과 관련해서는 담도 암종 관리에 관한 1978년 문헌 1편([83901](https://pubmed.ncbi.nlm.nih.gov/83901/), Can J Surg)만 있으며, 이는 횡문근육종이 아닌 담도 암종을 다룬 간접 근거입니다.

<!-- review:begin kr-lt-20261225-fluorouracil-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Fluorouracil을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT05203172](https://clinicaltrials.gov/study/NCT05203172) | The FLOTILLA Study: Providing Continued Access to The Study Medicines Encorafenib and Binimetinib for Participants in Prior Clinical Trials | Phase 4 | Recruiting | 210 | Seoul National University Hospital · Severance Hospital, Yonsei University Health System · Samsung Medical Center | 2022-07-05 – 2032-06-30 |
| [NCT01358877](https://clinicaltrials.gov/study/NCT01358877) | A Study of Pertuzumab in Addition to Chemotherapy and Trastuzumab as Adjuvant Therapy in Participants With Human Epidermal Growth Receptor 2 (HER2)-Po… | Phase 3 | Completed | 4804 | Seoul National University Bundang Hospital · Seoul National Uni Hospital · Yonsei University Severance Hospital 외 3곳 | 2011-11-08 – 2024-11-28 |
| [NCT00625898](https://clinicaltrials.gov/study/NCT00625898) | BETH Study: Treatment of HER2 Positive Breast Cancer With Chemotherapy Plus Trastuzumab vs Chemotherapy Plus Trastuzumab Plus Bevacizumab | Phase 3 | Terminated | 3509 | Seoul National University Bundang Hospital · Seoul National University Hospital · Severance Hospital 외 2곳 | 2008-04 – 2014-07 |
| [NCT07431281](https://clinicaltrials.gov/study/NCT07431281) | Sonesitatug Vedotin in Combination With Capecitabine With or Without Rilvegostomig in Participants With Advanced or Metastatic Gastric, Gastroesophage… | Phase 3 | Recruiting | 2130 | Research Site | 2026-02-03 – 2031-10-27 |
| [NCT00069095](https://clinicaltrials.gov/study/NCT00069095) | A Study of Capecitabine (Xeloda) and Bevacizumab as a First-line Therapy in Patients With Metastatic Colorectal Cancer | Phase 3 | Completed | 2035 | Seoul | 2003-07 – 2009-04 |
| [NCT02872116](https://clinicaltrials.gov/study/NCT02872116) | Efficacy Study of Nivolumab Plus Ipilimumab or Nivolumab Plus Chemotherapy Against Chemotherapy in Stomach Cancer or Stomach/Esophagus Junction Cancer | Phase 3 | Completed | 2031 | Local Institution - 0132 · Local Institution - 0131 | 2016-10-12 – 2024-06-06 |
| [NCT00069121](https://clinicaltrials.gov/study/NCT00069121) | A Study of Xeloda (Capecitabine) Plus Oxaliplatin in Patients With Colon Cancer | Phase 3 | Completed | 1886 | Seoul National Uni Hospital; Dept. of Internal Medicine/Hematology/Oncology · Yonsei Medical Center; Dept. of Medicine , Division of Hemato-Oncology · Hanyang Uni Hospital; Dept. of Internal Medicine , Section of Hemato-Oncology 외 2곳 | 2003-04-18 – 2011-04-21 |
| [NCT01966471](https://clinicaltrials.gov/study/NCT01966471) | A Study of Trastuzumab Emtansine (Kadcyla) Plus Pertuzumab (Perjeta) Following Anthracyclines in Comparison With Trastuzumab (Herceptin) Plus Pertuzum… | Phase 3 | Completed | 1846 | National Cancer Center; Medical Oncology · Ajou Uni Hospital; Medical Oncology · Seoul National Uni Hospital; Dept. of Internal Medicine/Hematology/Oncology 외 2곳 | 2014-01-31 – 2021-06-04 |
| [NCT03675737](https://clinicaltrials.gov/study/NCT03675737) | Pembrolizumab (MK-3475) Plus Chemotherapy Versus Placebo Plus Chemotherapy in Participants Gastric or Gastroesophageal Junction (GEJ) Adenocarcinoma (… | Phase 3 | Completed | 1579 | Seoul National University Hospital ( Site 2803) · Severance Hospital Yonsei University Health System ( Site 2800) · Asan Medical Center ( Site 2802) 외 1곳 | 2018-11-08 – 2025-03-03 |
| [NCT00399035](https://clinicaltrials.gov/study/NCT00399035) | Cediranib (AZD2171, RECENTIN™) in Addition to Chemotherapy in Patients With Untreated Metastatic Colorectal Cancer | Phase 3 | Completed | 1254 | Research Site | 2006-11 – 2016-08 |
| [NCT02753127](https://clinicaltrials.gov/study/NCT02753127) | A Study of Napabucasin (BBI-608) in Combination With FOLFIRI in Adult Patients With Previously Treated Metastatic Colorectal Cancer | Phase 3 | Completed | 1253 | Yeungnam University Medical Center · National Cancer Centre · Ajou University Hospital 외 5곳 | 2016-06 – 2021-05-12 |
| [NCT00561470](https://clinicaltrials.gov/study/NCT00561470) | Aflibercept Versus Placebo in Combination With Irinotecan and 5-FU in the Treatment of Patients With Metastatic Colorectal Cancer After Failure of an… | Phase 3 | Completed | 1226 | Sanofi-Aventis Investigational Site Number 410001 · Sanofi-Aventis Investigational Site Number 410003 · Sanofi-Aventis Investigational Site Number 410005 외 2곳 | 2007-11 – 2012-06 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 114건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-fluorouracil-1 -->

## 한국 시판 정보

허가 적응증은 문서 링크로만 제공되어 구체적인 내용을 확인할 수 없습니다.

<!-- review:begin kr-lic-20261105-fluorouracil-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “허가증 7건은 모두 단일제이며 유효 상태입니다. 허가 적응증은 문서 링크로만 제공되어 구체적인 내용을 확인할 수 없습니다.” 삭제: 허가 건수나 상태가 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 현재 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-fluorouracil-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202402958 | 케이메디에프유주 500 mg | 무색투명한 액이 갈색 바이알에 든 주사제 | 대구경북첨단의료산업진흥재단 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202402958/EE) | 유효 |
| 197600064 | 중외5-에프유주(플루오로우라실) | 갈색 앰플 또는 바이알에 든 무색 내지 미황색의 투명한 주사액 | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197600064/EE) | 유효 |
| 201401391 | 일동플루오로우라실주사(수출용) | 갈색 앰플 또는 바이알에 든 무색 내지 미황색의 투명한 주사액 | 일동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201401391/EE) | 유효 |
| 201206389 | 한국바이오켐플루오로우라실주사500밀리그램(수출용) | 무색투명한 액이 든 갈색 바이알 | 한국바이오켐제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201206389/EE) | 유효 |
| 199101467 | 유토랄주250밀리그람(플루오로우라실) | 무색투명한 액이 든 갈색앰플제 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199101467/EE) | 유효 |

위 표는 허가 8건 중 5건입니다.

<!-- licenses:end -->

그 밖에 유토랄주(199101483), 베루말액(199203404)이 등록되어 있습니다.

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 약물 (Fluoropyrimidine 계열 항대사제) |
| 골수억제 위험 | 중등도 이상 (지식 그래프상 호중구감소증, 혈소판감소증, 백혈구감소증, 무과립구증 관련 금기 관계 기록) |
| 구토 유발성 등급 | 저~중등도 |
| 모니터링 항목 | CBC(분류 포함), 간·신기능 |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

<!-- review:begin kr-lf-20261225-fluorouracil-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Fluorouracil의 자료에는 허가 8건이 있고, 그중 7건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040740]플루오로우라실 | 6 |
| 주성분 (MFDS 원문) | [M040740]플루오로우라실\|[M040264]살리실산 | 1 |
| 업체 | 한국유나이티드제약(주) | 2 |
| 업체 | 대구경북첨단의료산업진흥재단 | 1 |
| 업체 | 제이더블유중외제약(주) | 1 |
| 업체 | 일동제약(주) | 1 |
| 업체 | 한국바이오켐제약(주) | 1 |
| 업체 | 그 밖에 1종 | 1 |
| 제형 구성 | 단일제 | 6 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 7건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-fluorouracil-1 -->

## 안전성 고려사항

- **지식 그래프상 금기 관계 (허가사항 문구가 아님)**: 신장 질환, 간 질환, 담낭 질환, 혈소판감소증, 호중구감소증, 무과립구증, 백혈구감소증, 설사 질환, 활동성 소화성 궤양, 인두염, 구내염, 화농성 요관, 디히드로피리미딘 탈수소효소(DPD) 결핍
- **약물 상호작용**: 조회된 상호작용은 100건이며, 주요 항목은 다음과 같습니다.
  - 중등도: Metronidazole, Tinidazole
  - 경미: Cimetidine, Levofloxacin
  - 그 외 다수는 등급 미상

허가사항상 경고 및 금기는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
횡문근육종 예측은 TxGNN 점수만 높을 뿐 직접 연구가 없고, 문헌도 오래된 리뷰와 증례 보고에 그칩니다. 표준 횡문근육종 요법에도 fluorouracil은 포함되지 않습니다. 겸상적혈구 증후군 예측 역시 근거가 없고 독성이 불리합니다.

**진행하려면 필요한 것:**
- 횡문근육종에서 fluorouracil을 직접 평가한 임상시험 또는 전임상 연구
- 허가사항(경고·금기·적응증) 원문 확보
- 작용 기전(MOA) 데이터 보완
- 소아 환자 대상 용량 및 안전성 검토
- 증례 보고(PMID 42483493)의 요법 세부 내용 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 삭제: “허가증 7건은 모두 단일제이며 유효 상태입니다” | 정정 (2026-11-24 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Favlyxa (fluorouracil) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1daf714b-704c-4bcc-b6e0-6f0eb2bfe66b) |
| 2026-11-24 | 단일·복합 표기: “Fluorouracil은 항대사 계열 세포독성 항암제로, 한국에서 단일제…” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 7건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

