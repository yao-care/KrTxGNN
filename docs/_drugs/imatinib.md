---
layout: default
title: Imatinib
parent: 모델 예측만 (L5)
nav_order: 416
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-25
description: "Imatinib: 예측 신규 적응증 심장 섬유육종 (heart fibrosarcoma) (근거 수준 L5). 기존 적응증: 1. 만성골수성백혈병(Chronic Myeloid Leukemia; CML) - 필라델피아 염색체 양성인…"
monitor_inn: "Imatinib"
predicted_indications: ["heart fibrosarcoma", "fibroblastic neoplasm", "conventional fibrosarcoma", "kidney fibrosarcoma", "low grade fibromyxoid sarcoma", "liposarcoma", "liver fibrosarcoma", "autosomal recessive familial Mediterranean fever", "ovarian myxoid liposarcoma", "familial rhabdoid tumor"]
---

# Imatinib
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

## Imatinib: 만성 골수성 백혈병 등 기존 적응증에서 심장 섬유육종으로
{: .text-alpha }

## 한 문장 요약

Imatinib은 BCR-ABL, KIT, PDGFR 티로신 키나제를 억제하는 약물로, 한국에서 여러 허가증이 유효한 상태로 시판되고 있습니다(허가 건수와 상태는 빠른 개요 참조).
TxGNN 모델은 **심장 섬유육종(heart fibrosarcoma)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 임상시험은 없고 **문헌 1편**(일반 논평)만 확인되었습니다.
이 질환 자체의 근거는 모델 예측과 기전적 추정에 그치며, 같은 섬유모세포 종양 계열인 **섬유모세포성 신생물(피부섬유육종, DFSP)**에서 상대적으로 근거가 많습니다.

<!-- review:begin kr-lic-20261125c-imatinib-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “한국에서 20건의 허가증이 유효한 상태로 시판되고 있습니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-25 데이터) 기준으로 수정했습니다: 이 페이지의 자료는 허가의 일부만 수록하고 있어(빠른 개요에 「최소 …건」으로 표시), 본문에 쓴 건수가 전체 건수가 아닙니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125c-imatinib-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 만성골수성백혈병(Chronic Myeloid Leukemia; CML) - 필라델피아 염색체 양성인 만성기, 가속기, 급성기 만성 골수성백혈병 성인 및 소아 환자에서의 이 약의 효과는 만성골수성백혈병 성인 환자에서의 경우 전반적인 혈액학적, 세포유 전학적 반응, 무진행… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201307123/EE)) |
| 예측 신규 적응증 | 심장 섬유육종 (heart fibrosarcoma) |
| TxGNN 예측 점수 | 0.9994 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

> 참고: 이 보고서에 정리된 데이터에서 허가 적응증 본문은 확인되지 않았습니다. 기존 적응증은 허가사항(MFDS)에서 별도 확인이 필요합니다.

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Imatinib 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “이매티닙 메실산염은 단백질-티로신 키나아제 억제제로서, CML에서 필라델피아 염색체 이상에 의해 생성되는 구성적 비정상 티로신 키나아제인 BCR-ABL 티로신 키나아제를 억제한다. 이매티닙은 BCR-ABL 양성 세포주뿐만 아니라 필라델피아 염색체 양성 만성 골수성 백혈병 환자에게서 채취한 신선한 백혈병 세포에서도 증식을 억제하고 세포자멸사를 유도한다.” 영어 원문: "Imatinib mesylate is a protein-tyrosine kinase inhibitor that inhibits the BCR-ABL tyrosine kinase, the constitutive abnormal tyrosine kinase created by the Philadelphia chromosome abnormality in CML. Imatinib inhibits proliferation and induces apoptosis in BCR-ABL positive cell lines as well as fresh leukemic cells from Philadelphia chromosome positive chronic myeloid leukemia." ([DailyMed: Gleevec (imatinib mesylate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=211ef2da-2868-4a77-8055-1cb2cd78e24b), 버전 2026-07-13; 확인일 2026-11-19). 알려진 정보에 따르면, Imatinib은 PDGFR, KIT, ABL 키나제를 억제하는 단일제 티로신 키나제 억제제입니다. 이 기전은 해당 키나제에 의존하는 종양에서 효능을 기대하게 합니다.

섬유육종 계열 종양 중 COL1A1-PDGFB 융합을 가진 종양(DFSP 등)은 PDGFB/PDGFR 신호에 의존할 수 있어 기전상 그럴듯합니다. 다만 심장 특이적 데이터는 없으며, 확인된 문헌 1편은 imatinib의 새로운 적응증에 대한 일반 논평으로 "견고한 근거는 아니다"라는 취지입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [18623899](https://pubmed.ncbi.nlm.nih.gov/18623899/) | 2008 | Review | Prescrire International | Imatinib의 적응증 확대를 다룬 논평. Ph+ 급성 림프모구성 백혈병 등에서 혈액학적 반응은 높았으나, 근거는 견고하지 않다고 평가 |

<!-- review:begin kr-lt-20261225-imatinib-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Imatinib을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT04877522](https://clinicaltrials.gov/study/NCT04877522) | Asciminib Roll-over Study | Phase 4 | Recruiting | 347 | Novartis Investigative Site | 2022-08-30 – 2030-08-30 |
| [NCT02204722](https://clinicaltrials.gov/study/NCT02204722) | A Study to Evaluate Efficacy and Safety of Glinib in Newly Diagnosed CML Patients | Phase 4 | Terminated | 55 | Asan Medical Center | 2014-10-13 – 2018-01-09 |
| [NCT00471497](https://clinicaltrials.gov/study/NCT00471497) | A Study of Imatinib Versus Nilotinib in Adult Patients With Newly Diagnosed Philadelphia Chromosome Positive (Ph+) Chronic Myelogenous Leukemia in Chr… | Phase 3 | Completed | 846 | Novartis Investigative Site | 2007-07-31 – 2019-08-21 |
| [NCT07585266](https://clinicaltrials.gov/study/NCT07585266) | A Study to Investigate Velzatinib Compared With Imatinib in Adult Participants With Previously Untreated Metastatic and/or Unresectable Gastrointestin… | Phase 3 | Recruiting | 800 | GSK Investigational Site | 2026-07-27 – 2032-09-28 |
| [NCT00785785](https://clinicaltrials.gov/study/NCT00785785) | A Study of Nilotinib Versus Imatinib in GIST Patients | Phase 3 | Completed | 644 | Novartis Investigative Site | 2009-03 – 2014-10 |
| [NCT00481247](https://clinicaltrials.gov/study/NCT00481247) | A Phase III Study of Dasatinib vs Imatinib in Patients With Newly Diagnosed Chronic Phase Chronic Myeloid Leukemia | Phase 3 | Completed | 547 | Local Institution | 2007-09 – 2015-12 |
| [NCT02130557](https://clinicaltrials.gov/study/NCT02130557) | A Multicenter Phase 3, Open-Label Study of Bosutinib Versus Imatinib in Adult Patients With Newly Diagnosed Chronic Phase Chronic Myelogenous Leukemia | Phase 3 | Completed | 536 | Hallym University Sacred Heart Hospital · Dong A University Hospital · Keimyung University Dongsan Hospital 외 3곳 | 2014-07-15 – 2020-04-17 |
| [NCT00574873](https://clinicaltrials.gov/study/NCT00574873) | Compare Bosutinib To Imatinib In Subjects With Newly Diagnosed Chronic Phase Philadelphia Chromosome Positive CML | Phase 3 | Completed | 502 | The Catholic University of Korea, Seoul St. Mary's Hospital/Division of Hematology | 2008-02-05 – 2015-05-27 |
| [NCT04971226](https://clinicaltrials.gov/study/NCT04971226) | A Study of Oral Asciminib Versus Other TKIs in Adult Patients With Newly Diagnosed Ph+ CML-CP | Phase 3 | Active Not Recruiting | 405 | Novartis Investigative Site | 2021-10-06 – 2031-01-18 |
| [NCT03112603](https://clinicaltrials.gov/study/NCT03112603) | A Study of Ruxolitinib vs Best Available Therapy (BAT) in Patients With Steroid-refractory Chronic Graft vs. Host Disease (GvHD) After Bone Marrow Tra… | Phase 3 | Completed | 330 | Novartis Investigative Site | 2017-06-29 – 2022-12-15 |
| [NCT01650805](https://clinicaltrials.gov/study/NCT01650805) | Ponatinib in Newly Diagnosed Chronic Myeloid Leukemia (CML) (EPIC) | Phase 3 | Terminated | 307 | The Catholic University of Korea, Site #938 | 2012-06 – 2013-10 |
| [NCT00471328](https://clinicaltrials.gov/study/NCT00471328) | Efficacy and Safety of Nilotinib (AMN107) Compared With Current Treatment Options in Patients With GIST Who Have Failed Both Imatinib and Sunitinib | Phase 3 | Completed | 248 | Novartis Investigative Site | 2007-03 – 2011-06 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 46건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-imatinib-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200611516 | 글리벡필름코팅정100밀리그램(이매티닙메실산염) | 진한 황색-갈색의 원형 필름코팅정 | 한국노바티스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200611516/EE) | 유효 |
| 201307123 | 글리닙정200밀리그램(이매티닙메실산염) | 진한 황색-갈색의 타원형 필름코팅정 | 동아에스티(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201307123/EE) | 유효 |
| 201307122 | 글리마정400밀리그램(이매티닙메실산염) | 진한 황색~갈색의 타원형 필름코팅정 | (주)보령 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201307122/EE) | 유효 |
| 201306373 | 글리티브필름코팅정400밀리그램(이매티닙메실산염) | 진한 황색 내지 갈색의 장방형 필름코팅정 | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201306373/EE) | 유효 |
| 202500744 | 이마벡정400밀리그램(이매티닙메실산염) | 진한 황색~갈색의 타원형 필름코팅정 | (주)대웅제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202500744/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 표적치료제 (티로신 키나제 억제제) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요. 다만 약물-질환 금기 정보에 호중구감소증, 혈소판감소증, 빈혈, 무과립구증이 포함되어 있어 혈구 감소에 유의가 필요합니다. |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | CBC, 간기능, 신기능, 체액 저류·심기능 (금기 관련 질환 정보 기반) |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 |

<!-- review:begin kr-lf-20261225-imatinib-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Imatinib의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M253530]이매티닙메실산염 | 20 |
| 업체 | 동아에스티(주) | 3 |
| 업체 | (주)보령 | 3 |
| 업체 | 한미약품(주) | 3 |
| 업체 | 한국유나이티드제약(주) | 2 |
| 업체 | 제이더블유중외제약(주) | 2 |
| 업체 | 그 밖에 4종 | 7 |
| 제형 구성 | 단일제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-imatinib-1 -->

## 안전성 고려사항

- **금기 관련 질환 (지식그래프 기반, 허가 문구 아님)**: 간부전·간질환, 신장질환, 울혈성 심부전·심부전, 관상동맥질환, 심낭삼출, 폐부종, 뇌부종, 호중구감소증, 무과립구증, 혈소판감소증, 빈혈, 당뇨병·당뇨병성 케톤산증, 고혈압, 활동성 소화성 궤양, 길버트 증후군 등.
- **약물 상호작용**: 총 100건이 조회되었으며, 대표 항목은 다음과 같습니다.
  - 중대(Major): Eliglustat, Naloxegol
  - 중등도(Moderate): Hydrocortisone, Dexamethasone, Clarithromycin, Cimetidine, Pioglitazone, Glimepiride, Morphine 등
- 다른 순위 질환(예: 피부섬유육종)의 문헌에서 imatinib 유발 DRESS(호산구증가·전신증상을 동반한 약물 반응) 증례가 보고되었으므로 중증 피부·과민반응에 주의가 필요합니다.

허가사항상 경고·금기 문구는 별도로 확인해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
심장 섬유육종에 대해서는 직접적인 임상시험이 없고 문헌도 일반 논평 1편뿐이어서 모델 예측과 기전적 추정에 의존합니다. 심장 특이적 근거가 없으므로 현 단계에서 진행을 권하기 어렵습니다.

**진행하려면 필요한 것:**
- 심장 섬유육종 환자에서의 imatinib 사례 보고·코호트 등 직접 근거 확보
- 종양의 COL1A1-PDGFB 융합 여부 및 PDGFR/KIT 의존성 확인 (일반 섬유육종은 이 융합이 없어 기전이 적용되지 않을 수 있음)
- MFDS 허가사항의 적응증·경고·금기 확인 (안전성 선별 전 필수)
- 작용 기전(MOA) 데이터 보강
- 참고: 같은 모델 예측 중 **섬유모세포성 신생물(피부섬유육종 중심)**은 가이드라인과 다수 문헌이 있어 L3, "Proceed with Guardrails" 수준으로, 우선 검토 후보가 될 수 있습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Gleevec (imatinib mesylate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=211ef2da-2868-4a77-8055-1cb2cd78e24b) |
| 2026-11-25 | 허가 건수: “한국에서 20건의 허가증이 유효한 상태로 시판되고 있습니다.” → 건수를 쓰지 않도록 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

