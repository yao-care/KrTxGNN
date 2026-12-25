---
layout: default
title: Tamoxifen
parent: 모델 예측만 (L5)
nav_order: 717
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "Tamoxifen"
predicted_indications: ["mammary Paget disease", "Ehrlich tumor carcinoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
description: "Tamoxifen: 예측 신규 적응증 유방 파제트병 (mammary Paget disease) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Tamoxifen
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

## Tamoxifen: 유방 파제트병 (mammary Paget disease)
{: .text-alpha }

## 한 문장 요약

Tamoxifen은 에스트로겐 수용체(ER)를 차단하는 항에스트로겐제로, 원래 호르몬 수용체 양성 유방암 치료에 사용되었습니다. TxGNN 모델은 **유방 파제트병(Mammary Paget Disease)**에 효과가 있을 수 있다고 예측합니다. 다만 이를 직접 뒷받침하는 임상시험은 없고(등록된 1건은 간접 관련), **증례 보고와 외과·재발 분석 위주의 문헌 10편**만 확인되어 근거는 약합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199403106/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199302443/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200402432/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199904114/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199203344/EE);  |
| 예측 신규 적응증 | 유방 파제트병 (mammary Paget disease) |
| TxGNN 예측 점수 | 0.9969 |
| 근거 수준 | L5 (기전적 타당성과 증례 수준의 간접 근거) |
| 한국 시판 현황 | 시판 중 (유효 허가 11건 / 전체 12건) |
| 허가증 수 | 12건 (유효 11건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Tamoxifen 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “Tamoxifen은 에스트로겐 작용제/길항제이다. Tamoxifen은 에스트로겐 수용체 결합에 대해 에스트로겐과 경쟁하며, 이로 인해 유방 조직에서 에스트로겐 수용체 신호전달 의존성 성장이 감소할 수 있다. Tamoxifen은 마우스에 이종이식된 사람 유방암 세포주에 대해 항종양 활성을 나타내었다.” 영어 원문: "Tamoxifen is an estrogen agonist/antagonist. Tamoxifen competes with estrogen for binding to the estrogen receptor, which can result in a decrease in estrogen receptor signaling-dependent growth in breast tissue. Tamoxifen has demonstrated antitumor activity against human breast cancer cell lines xenografted in mice." ([DailyMed: Soltamox (tamoxifen citrate) prescribing information, Mayne Pharma](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6ff055-590c-41e6-9530-1fdf04cdbd02), 버전 2021-11-29; 확인일 2026-11-19). 알려진 정보에 따르면 Tamoxifen은 선택적 에스트로겐 수용체 조절제(SERM)로, 유방 조직에서 ER 신호를 경쟁적으로 차단합니다. ER 양성 유방암에서 효능이 확립되어 있어, ER 양성 병변에는 기전상 적용 가능할 수 있습니다.

유방 파제트병은 대개 기저의 상피내암(DCIS)이나 침윤성 유방암과 동반되며, 이 종양 중 상당수가 호르몬 수용체 양성입니다. 따라서 ER 차단이라는 기전이 타당할 수 있습니다. 문헌에는 Tamoxifen에 반응한 증례도 있습니다. 광범위한 유두 파제트병에서 Tamoxifen 반응이 보고되었고, 호르몬 수용체 양성 전이성 유방외 파제트병 1례에서도 효과가 보고되었습니다.

다만 근거는 간접적입니다. 유방외 파제트병은 별개의 질환이며, 파제트병의 표준 치료는 여전히 수술(유방절제술 등)입니다. 유방 파제트병에서 Tamoxifen의 효능을 검증한 시험은 현재 없습니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT00002920](https://clinicaltrials.gov/study/NCT00002920) | Phase 3 | 완료 | 313 | Tamoxifen을 복용하는 폐경 후 유방암 환자(유두 파제트병 포함)에서 Medroxyprogesterone과 관찰군을 비교해 자궁내막 병변 예방 효과를 평가했습니다. Tamoxifen의 부작용 관리 연구이며, Tamoxifen의 파제트병 치료 효과를 평가한 시험은 아닙니다. |

## 문헌 근거

문헌 중 RCT는 없고, 증례 보고, 코호트·증례집, 리뷰뿐입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [34463889](https://pubmed.ncbi.nlm.nih.gov/34463889/) | 2022 | 증례 보고 | Investigational New Drugs | 호르몬 수용체 양성 전이성 유방외 파제트병에서 Tamoxifen 치료 성공 사례 (유방 파제트병과는 다른 질환) |
| [14965622](https://pubmed.ncbi.nlm.nih.gov/14965622/) | 2001 | 증례 보고 | Breast | 10년 이상 방치된 광범위한 유두 파제트병에서 Tamoxifen 반응이 있었고, 방사선 치료로 초기 완전 반응을 얻음 |
| [1648987](https://pubmed.ncbi.nlm.nih.gov/1648987/) | 1991 | 리뷰(증례 분석) | British Journal of Surgery | 유두 파제트병 48명 분석. 대부분 단순 유방절제술 등 수술을 받았고, Tamoxifen 치료는 1례 |
| [25759627](https://pubmed.ncbi.nlm.nih.gov/25759627/) | 2014 | 메타분석(코호트) | Breast Care | 파제트병에서 유방절제술 대비 유방보존술 후 국소 재발 비교. 전체 재발률은 20~40% |
| [16277886](https://pubmed.ncbi.nlm.nih.gov/16277886/) | 2005 | 코호트 | Clinical Breast Cancer | 유방보존치료 후 국소 재발로 나타난 유두 파제트병 보고 |
| [8955252](https://pubmed.ncbi.nlm.nih.gov/8955252/) | 1996 | 증례 보고 | The American Surgeon | 남성 유방 파제트병 1례와 문헌 32례 고찰 |
| [17319355](https://pubmed.ncbi.nlm.nih.gov/17319355/) | 2006 | 증례집 | Nigerian Journal of Clinical Practice | 유방암 환자 240명 중 8명(3.3%)이 유두-유륜 파제트병 |
| [19112575](https://pubmed.ncbi.nlm.nih.gov/19112575/) | 2009 | 코호트(증례) | Archives of Gynecology and Obstetrics | 외음부와 유방 파제트병이 동반된 드문 사례 |
| [12924421](https://pubmed.ncbi.nlm.nih.gov/12924421/) | 2003 | 증례 보고 | Surgery Today | 파제트병과 침윤성 유관암이 동시에 있는 양측성 유방암 1례 |
| [18288984](https://pubmed.ncbi.nlm.nih.gov/18288984/) | 2008 | 리뷰 | Current Medicinal Chemistry | 골소실 질환의 약물치료 리뷰 (파제트병과의 직접 관련성은 낮음) |

<!-- review:begin kr-lt-20261225-tamoxifen-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Tamoxifen을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT05161195](https://clinicaltrials.gov/study/NCT05161195) | Roll-over Study to Allow Continued Access to Ribociclib | Phase 4 | Active Not Recruiting | 134 | Novartis Investigative Site | 2022-07-07 – 2030-08-14 |
| [NCT05514054](https://clinicaltrials.gov/study/NCT05514054) | A Study of Imlunestrant Versus Standard Endocrine Therapy in Participants With Early Breast Cancer | Phase 3 | Active Not Recruiting | 8000 | Dongnam Institute of Radiological and Medical Sciences · Soon Chun Hyang University Cheonan Hospital · Chungbuk National University Hospital 외 18곳 | 2022-10-04 – 2032-03 |
| [NCT05952557](https://clinicaltrials.gov/study/NCT05952557) | An Adjuvant Endocrine-based Therapy Study of Camizestrant (AZD9833) in ER+/HER2- Early Breast Cancer (CAMBRIA-2) | Phase 3 | Active Not Recruiting | 5511 | Research Site | 2023-10-05 – 2037-05-06 |
| [NCT01272037](https://clinicaltrials.gov/study/NCT01272037) | Tamoxifen Citrate, Letrozole, Anastrozole, or Exemestane With or Without Chemotherapy in Treating Patients With Invasive RxPONDER Breast Cancer | Phase 3 | Active Not Recruiting | 5018 | National Cancer Center-Korea · Seoul National University Bundang Hospital · Asan Medical Center | 2011-02-28 – 2027-01-08 |
| [NCT06492616](https://clinicaltrials.gov/study/NCT06492616) | A Study of Elacestrant Versus Standard Endocrine Therapy in Women and Men With ER+,HER2-, Early Breast Cancer With High Risk of Recurrence | Phase 3 | Active Not Recruiting | 4556 | Chungbuk National University Hospital · CHA Bundang Medical Center, CHA University · Gachon University Gil Medical Center 외 13곳 | 2024-09-27 – 2032-10 |
| [NCT05774951](https://clinicaltrials.gov/study/NCT05774951) | A Study of Camizestrant in ER+/HER2- Early Breast Cancer After at Least 2 Years of Standard Adjuvant Endocrine Therapy | Phase 3 | Recruiting | 4300 | Research Site | 2023-03-31 – 2036-05-29 |
| [NCT00912548](https://clinicaltrials.gov/study/NCT00912548) | Evaluating the Role of the Addition of Ovarian Function Suppression (OFS) to Tamoxifen in Young Women | Phase 3 | Unknown | 1234 | Department of Surgery, Korea Cancer Center Hospital | 2009-05 – 2015-12 |
| [NCT02278120](https://clinicaltrials.gov/study/NCT02278120) | Study of Efficacy and Safety in Premenopausal Women With Hormone Receptor Positive, HER2-negative Advanced Breast Cancer | Phase 3 | Completed | 672 | Novartis Investigative Site | 2014-11-20 – 2023-04-20 |
| [NCT05306340](https://clinicaltrials.gov/study/NCT05306340) | A Study Evaluating the Efficacy and Safety of Giredestrant Plus Everolimus Compared With the Physician's Choice of Endocrine Therapy Plus Everolimus i… | Phase 3 | Active Not Recruiting | 373 | Chungbuk National University Hospital · Soon Chun Hyang University Cheonan Hospital · National Cancer Center 외 4곳 | 2022-08-03 – 2027-06-15 |
| [NCT01622361](https://clinicaltrials.gov/study/NCT01622361) | Premenopausal Patient With Hormone Responsive, HER2 Negative, Lymph Node Positive Breast Cancer | Phase 3 | Unknown | 290 | Asan Medical Center | 2012-06 – 2016-02 |
| [NCT03423199](https://clinicaltrials.gov/study/NCT03423199) | PAlbociclib Plus Tamoxifen for the Treatment of Hormone Receptor-positive, HER2-negative Advanced Breast Cancer Women - Asian studY | Phase 3 | Unknown | 180 | National Cancer Center · Ajou University Hospital · Seoul National University Bundang Hospital 외 3곳 | 2018-02-09 – 2025-09 |
| [NCT04059484](https://clinicaltrials.gov/study/NCT04059484) | Phase 2 Study of Amcenestrant (SAR439859) Versus Physician's Choice in Locally Advanced or Metastatic ER-positive Breast Cancer | Phase 2 | Terminated | 367 | Investigational Site Number : 4100001 · Investigational Site Number : 4100004 · Investigational Site Number : 4100003 외 1곳 | 2019-10-22 – 2025-01-02 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 15건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-tamoxifen-1 -->

## 한국 시판 정보

한국에는 유효한 허가증이 있으며 일부는 수출용입니다(허가 건수와 상태는 빠른 개요 참조). 허가 적응증은 본문이 아니라 허가 문서 링크로만 제공되어, 아래 표에는 내수용 주요 허가 5건과 문서 링크를 기재했습니다.

<!-- review:begin kr-lic-20261124c-tamoxifen-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “한국에는 총 11건의 단일제 허가증이 유효하며, 이 중 4건은 수출용입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-tamoxifen-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199403106 | 타모프렉스정20밀리그램(타목시펜시트르산염) | 백색의 정제 | (주)한독테바 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199403106/EE) | 유효 |
| 199302443 | 광동타목시펜정10밀리그램(타목시펜시트르산염) | 백색의 원형필름코팅정제 | 광동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199302443/EE) | 유효 |
| 199907055 | 놀바덱스정(타목시펜시트르산염) | 백색의 원형필름코팅정 | 한국아스트라제네카(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199907055/EE) | 유효 |
| 198801218 | 타목센정20밀리그램(타목시펜시트르산염)(수출명:Tamooex Tabs.20mg,XifenTabs.20mg,GyraxenTabs.20mg) | 백색의 원형 필림코팅제이다 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198801218/EE) | 유효 |
| 199203344 | 타모프렉스정10밀리그램(타목시펜시트르산염) | 백색의 정제 | (주)한독테바 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199203344/EE) | 유효 |

위 표는 허가 12건 중 5건입니다.

<!-- licenses:end -->

## 세포독성

Tamoxifen은 일반적인 세포독성 화학요법제가 아니라 내분비 치료제입니다. 이 약의 세포독성 관련 상세 데이터는 이 보고서용으로 수집된 자료에 없으며, 아래는 약물 분류에 근거한 일반 정보입니다. 구체적인 경고와 주의사항은 허가사항을 참조하세요.

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 내분비 치료제 (SERM, 비세포독성) |
| 구토 유발성 등급 | 저 |
| 모니터링 항목 | CBC, 간기능, 자궁내막 이상 증상, 혈전 증상 |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 |

<!-- review:begin kr-lf-20261225-tamoxifen-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Tamoxifen의 자료에는 허가 12건이 있고, 그중 11건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M222891]타목시펜시트르산염 | 7 |
| 주성분 (MFDS 원문) | [M081968]구연산타목시펜 | 4 |
| 업체 | (주)한독테바 | 2 |
| 업체 | 광동제약(주) | 2 |
| 업체 | (주)테라젠이텍스 | 2 |
| 업체 | 대한뉴팜(주) | 2 |
| 업체 | 한국아스트라제네카(주) | 2 |
| 업체 | 그 밖에 1종 | 1 |
| 제형 구성 | 단일제 | 11 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 11건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-tamoxifen-1 -->

## 안전성 고려사항

- **금기 관련 질환(지식그래프 기반, 허가 본문이 아님)**: 혈소판감소증, 고칼슘혈증, 신석회화증, 인 대사 질환, 뇌졸중 및 뇌혈관 질환, 허혈성 뇌졸중 감수성, 뇌경색, 폐색전증, 백혈구감소증, 시각 장애, 실명
- **약물 상호작용**: 총 100건이 확인되었고, 아래는 그중 일부입니다.
  - **Major**: Bupropion, Cimetidine, Lorcaserin, Dolasetron, Eliglustat, Cisapride, Dexfenfluramine, Fenfluramine
  - **Moderate**: Famotidine, Loperamide, Aprepitant, Dexamethasone, Clarithromycin, Granisetron, Levofloxacin 등
  - **Minor**: Fidaxomicin

허가사항상의 주요 경고와 금기는 이 보고서용 자료에서 확인되지 않아, 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
유방 파제트병에 대한 직접적인 임상시험이 없고, 근거는 증례 보고와 외과·재발 분석뿐입니다. 등록된 Phase 3 시험도 Tamoxifen 부작용(자궁내막 병변) 예방을 다룰 뿐 효능을 검증하지 않았습니다. ER 차단이라는 기전은 타당하지만, 표준 치료가 수술이므로 근거가 더 쌓일 때까지 보류합니다.

참고로 같은 예측 목록의 유방 상피내암(DCIS)과 ER 양성 유방암은 Phase 3 RCT 근거가 있는 기존 확립 적응증이라 신규 재창출 후보로 보기 어렵습니다.

**진행하려면 필요한 것:**
- 파제트병 환자(특히 기저 DCIS·유방암이 ER 양성인 경우)에서 Tamoxifen의 보조요법 효과를 평가한 코호트 연구나 임상시험
- 수술 후 보조 내분비 치료로서의 재발 감소 효과 분석
- ER/HER2 상태별 반응성 데이터
- 허가사항의 경고·금기(혈전, 자궁내막암 위험 등)와 약물 상호작용(CYP2D6 관련 포함) 확인
- 작용 기전 상세 데이터

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Soltamox (tamoxifen citrate) prescribing information, Mayne Pharma](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6ff055-590c-41e6-9530-1fdf04cdbd02) |
| 2026-11-24 | 단일·복합 표기: “한국에는 총 11건의 단일제 허가증이 유효하며, 이 중 4건은 수출용입니…” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 11건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

