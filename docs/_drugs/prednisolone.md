---
layout: default
title: Prednisolone
parent: 높은 근거 (L1-L2)
nav_order: 624
evidence_level: L2
indication_count: 9
last_modified_at: 2026-11-24
description: "Prednisolone: 예측 신규 적응증 원형탈모증 (Alopecia Areata) (근거 수준 L2). 기존 적응증: 염증성 피부질환, 지루성 피부염"
monitor_inn: "Prednisolone"
predicted_indications: ["alopecia areata", "alopecia mucinosa", "telogen effluvium", "Quinquaud's folliculitis decalvans", "hereditary hypotrichosis with recurrent skin vesicles", "alopecia antibody deficiency", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome", "atrichia with papular lesions", "prolapse of lacrimal gland"]
---

# Prednisolone
{: .fs-9 }

근거 수준: **L2** | 예측 적응증: **9** 건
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

## Prednisolone: 염증성 피부질환에서 원형탈모증으로
{: .text-alpha }

## 한 문장 요약

Prednisolone은 글루코코르티코이드 계열 약물로, 한국에서 염증성 피부질환 등에 사용되도록 허가되어 있습니다.
TxGNN 모델은 **원형탈모증(Alopecia Areata)**에 효과가 있을 수 있다고 예측하며, 이 방향을 지지하는 **문헌 20편**이 확인되었습니다. 다만 등록된 임상시험은 없습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 염증성 피부질환, 지루성 피부염 |
| 예측 신규 적응증 | 원형탈모증 (Alopecia Areata) |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L2 (잠정) |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Proceed with Guardrails |

> 참고: 근거 수준 L2는 잠정적입니다. 가장 강력한 문헌(PMID 15692475, 위약 대조 경구 pulse prednisolone 시험)의 시험 단계, 규모, 결과를 직접 확인하지 못했습니다. 또한 이 보고서의 판정 규칙(완료된 Phase 2/3 RCT 1건)을 엄격히 적용하면 등록된 임상시험이 없어 더 낮은 수준이 될 수 있습니다.

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Prednisolone 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “프레드니솔론은 주로 글루코코르티코이드 특성을 갖는 합성 부신피질 스테로이드 약물이다. 이러한 특성 중 일부는 내인성 글루코코르티코스테로이드의 생리적 작용을 재현하지만, 다른 일부는 부신 호르몬의 정상적인 기능을 반드시 반영하지는 않으며, 이 약물을 대량의 치료 용량으로 투여한 후에만 나타난다.” 영어 원문: "Prednisolone is a synthetic adrenocortical steroid drug with predominantly glucocorticoid properties. Some of these properties reproduce the physiological actions of endogenous glucocorticosteroids, but others do not necessarily reflect any of the adrenal hormones' normal functions; they are seen only after administration of large therapeutic doses of the drug." ([DailyMed: Orapred Odt (prednisolone sodium phosphate) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e379543-c4cf-4e72-953b-db15b7f0c2a1), 버전 2025-06-03; 확인일 2026-11-19). 알려진 정보에 따르면 Prednisolone은 광범위한 항염 및 면역억제 작용을 가진 글루코코르티코이드이며, 염증성 피부질환에서의 사용이 허가되어 있어 기전상 원형탈모증에도 적용 가능할 수 있습니다.

원형탈모증은 T세포가 매개하는 자가면역 질환으로, 모낭의 면역 특권이 붕괴되어 발생합니다. Prednisolone은 T세포 활성화와 염증성 사이토카인을 억제하므로 이 병리 기전을 직접 겨냥합니다. 문헌에서도 경구 pulse 스테로이드가 TNF-α 수치를 변화시켜 작용할 가능성이 제시되었습니다(PMID 30294905).

다만 전신 스테로이드는 중단 후 재발이 흔하고 누적 부작용이 있으므로, 중증이거나 빠르게 진행하는 경우에 pulse 또는 단기 요법으로 제한하고 모니터링하는 것이 바람직합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [15692475](https://pubmed.ncbi.nlm.nih.gov/15692475/) | 2005 | RCT | J Am Acad Dermatol | 원형탈모증에서 위약 대조 경구 pulse prednisolone 요법 (초록상 기존 연구에 무작위·위약 대조 시험이 없었다고 언급) |
| [37870096](https://pubmed.ncbi.nlm.nih.gov/37870096/) | 2023 | 네트워크 메타분석 | Cochrane Database Syst Rev | 면역억제제 등 원형탈모증 치료법 비교 |
| [30191561](https://pubmed.ncbi.nlm.nih.gov/30191561/) | 2019 | 체계적 문헌고찰 | Australas J Dermatol | 원형탈모증 전신 치료의 근거 수준이 제각각임을 평가 |
| [37992355](https://pubmed.ncbi.nlm.nih.gov/37992355/) | 2023 | Review | Dermatol Pract Concept | 코르티코스teroid pulse 요법의 효능, 재발률, 부작용 |
| [36461625](https://pubmed.ncbi.nlm.nih.gov/36461625/) | 2023 | Review | Pediatr Dermatol | 소아 원형탈모증의 pulse 스테로이드 용량과 투여 방식 |
| [21572877](https://pubmed.ncbi.nlm.nih.gov/21572877/) | 2009 | 코호트/임상연구 | Dermato-endocrinology | 중등도 용량 prednisolone pulse 요법; 초기 효과가 있으나 부작용으로 중단 사례 발생 |
| [28140540](https://pubmed.ncbi.nlm.nih.gov/28140540/) | 2017 | 코호트/증례 시리즈 | J Dtsch Dermatol Ges | 중증 소아 원형탈모증에서 고용량 후 저용량 순차 요법 |
| [26179196](https://pubmed.ncbi.nlm.nih.gov/26179196/) | 2015 | 장기 추적 연구 | Dermatol Ther | 소아 65명에서 경구 pulse와 국소 스테로이드 병용 요법 |
| [32779249](https://pubmed.ncbi.nlm.nih.gov/32779249/) | 2020 | 후향 연구 | J Eur Acad Dermatol Venereol | 만성 원형탈모증 138명에서 스테로이드 절감제의 지속률 |
| [41243342](https://pubmed.ncbi.nlm.nih.gov/41243342/) | 2025 | 증례 및 고찰 | J Dermatolog Treat | JAK 억제제를 쓸 수 없을 때 dexamethasone 경구 mini-pulse로 지속적 관해 |

<!-- review:begin kr-lt-20261225-prednisolone-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Prednisolone을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT03794492](https://clinicaltrials.gov/study/NCT03794492) | Impact of Lymphocyte Anti-metabolite Immunosuppressions on Donor-Specific Anti-HLA Antibody and Kidney Graft Outcome | Phase 4 | Completed | 169 | Ajou University Hospital | 2018-03-31 – 2023-04-27 |
| [NCT01941589](https://clinicaltrials.gov/study/NCT01941589) | Corticosteroids+5-aminosalicylic Acid Compared to Corticosteroids in the Treatment of Moderate-severe Ulcerative Colitis | Phase 4 | Completed | 149 | nstitute of Gastroenterology and Department of Internal Medicine, Yonsei University College of Medicine | 2013-09 – 2021-04 |
| [NCT01763580](https://clinicaltrials.gov/study/NCT01763580) | A Study to Evaluate the Effect of Tacrolimus and Corticosteroid Combination Therapy in Patients With Minimal Change Nephrotic Syndrome | Phase 4 | Completed | 144 | Seoul | 2012-07-16 – 2017-08-21 |
| [NCT01437982](https://clinicaltrials.gov/study/NCT01437982) | A Study to Evaluate the Safety and Efficacy of Lotemax Ophthalmic Suspension 0.5% | Phase 4 | Completed | 140 | Bausch & Lomb Korea Ltd | 2010-08-05 – 2015-10-19 |
| [NCT02618057](https://clinicaltrials.gov/study/NCT02618057) | Effects of Oral Steroid in Mycoplasma Pneumoniae Pneumonia | Phase 4 | Unknown | 80 | Seoul National University Children's Hospital | 2016-06 – 2020-12 |
| [NCT02695797](https://clinicaltrials.gov/study/NCT02695797) | Immunotherapy in Intractable Cryptogenic Epilepsy Patients With Autoimmune Antibody | Phase 4 | Unknown | 40 | Seoul National University Hospital | 2015-09 – 2016-12 |
| [NCT01908972](https://clinicaltrials.gov/study/NCT01908972) | The Safety and Efficiency of Propranolol as an Initial Treatment for Pediatric Hemangioma | Phase 4 | Completed | 34 | Seould National University Hospital | 2013-06 – 2015-05 |
| [NCT01550445](https://clinicaltrials.gov/study/NCT01550445) | Steroid Withdrawal Immunosuppression After Renal Transplantation | Phase 4 | Unknown | 30 | Ajou University Hospital | 2008-05 – 2012-07 |
| [NCT00519285](https://clinicaltrials.gov/study/NCT00519285) | Aflibercept in Combination With Docetaxel in Metastatic Androgen Independent Prostate Cancer | Phase 3 | Completed | 1224 | Sanofi-Aventis Administrative Office | 2007-08 – 2012-04 |
| [NCT01308580](https://clinicaltrials.gov/study/NCT01308580) | Cabazitaxel at 20 mg/m² Compared to 25 mg/m² With Prednisone for the Treatment of Metastatic Castration Resistant Prostate Cancer | Phase 3 | Completed | 1200 | Investigational Site Number 410003 · Investigational Site Number 410002 · Investigational Site Number 410004 외 2곳 | 2011-04 – 2015-08 |
| [NCT03072238](https://clinicaltrials.gov/study/NCT03072238) | Ipatasertib Plus Abiraterone Plus Prednisone/Prednisolone, Relative to Placebo Plus Abiraterone Plus Prednisone/Prednisolone in Adult Male Patients Wi… | Phase 3 | Completed | 1101 | National Cancer Center · Seoul National University Bundang Hospital · Severance Hospital, Yonsei University Health System 외 3곳 | 2017-06-30 – 2024-04-24 |
| [NCT06717347](https://clinicaltrials.gov/study/NCT06717347) | A Study to Evaluate Zilovertamab Vedotin (MK-2140) Combination With Rituximab Plus Cyclophosphamide, Doxorubicin, and Prednisone (R-CHP) Versus Rituxi… | Phase 3 | Recruiting | 1046 | National Cancer Center- Center for Hemotologic malignancy ( Site 3806) · Pusan National University Hospital ( Site 3804) · Chungnam National University Hospital ( Site 3801) 외 4곳 | 2025-01-27 – 2032-03-29 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 54건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-prednisolone-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199602982 | 소론도정(프레드니솔론) | 흰색의 원형정제 | (주)유한양행 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199602982/EE) | 유효 |
| 200202872 | 피알디현탁시럽0.1%(프레드니솔론) | 오렌지 향이 있는 주황색의 시럽제 | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200202872/EE) | 유효 |
| 202100035 | 덴탈필크림 | 백색 내지 미황색의 크림제 | (주)퍼슨 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202100035/EE) | 유효 |
| 200200773 | 캄비손소프트크림 | 흰색 내지 미황색의 크림제 | (주)한독 | — | 유효 |
| 200901008 | 태극프레드니솔론정5밀리그램(수출용) | 오렌지색 장방형의 정제 | 태극제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200901008/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-prednisolone-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Prednisolone의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040717]프레드니솔론 | 7 |
| 주성분 (MFDS 원문) | [M223298]프레드니솔론아세테이트 | 5 |
| 주성분 (MFDS 원문) | [M241764]리도카인염산염\|[M279284]L-멘톨\|[M070611]살리실산글리콜\|[M051499]크로타미톤\|[M223298]프레드니솔론아세테이트\|[M223051]벤제토늄염화물\|[M223211]클로르페니라민말레산염 | 3 |
| 주성분 (MFDS 원문) | [M040717]프레드니솔론\|[M278021]염화세틸피리디늄수화물 | 1 |
| 주성분 (MFDS 원문) | [M040717]프레드니솔론\|[M202893]네오마이신황산염 | 1 |
| 주성분 (MFDS 원문) | [M279284]L-멘톨\|[M241764]리도카인염산염\|[M070611]살리실산글리콜\|[M051499]크로타미톤\|[M223298]프레드니솔론아세테이트\|[M223051]벤제토늄염화물\|[M223211]클로르페니라민말레산염 | 1 |
| 주성분 (MFDS 원문) | 그 밖에 2종 | 2 |
| 업체 | (주)퍼슨 | 3 |
| 업체 | 대우제약(주) | 2 |
| 업체 | 태극제약(주) | 1 |
| 업체 | (주)유한양행 | 1 |
| 업체 | 한국유니온제약(주) | 1 |
| 업체 | 그 밖에 12종 | 12 |
| 제형 구성 | 단일제 | 12 |
| 제형 구성 | 복합제 | 8 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-prednisolone-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건의 상호작용이 확인되었으며, 이 중 주요 항목은 다음과 같습니다.
  - **Major**: Adalimumab
  - **Moderate**: Zidovudine, Isotretinoin, Acarbose, Acetazolamide, Ketorolac, Ibuprofen, Nifedipine, Ethinylestradiol, Aldesleukin, Alemtuzumab 등
  - **Minor**: Formoterol, Salbutamol
- **지식 그래프상 금기 질환** (허가 문서가 아닌 모델 지식 그래프 기반): 고혈압, 간질, 고혈당, 울혈성 심부전, 헤르페스 각막염, 홍역, 포르피린증, 뇌하수체 기능저하증 등

그 밖의 경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Proceed with Guardrails**

**사유:**
원형탈모증에서 prednisolone의 기전적 타당성이 높고 위약 대조 RCT를 포함한 문헌이 있으나, 등록된 임상시험이 없고 핵심 RCT의 내용을 직접 검증하지 못했습니다. 재발과 전신 부작용 위험도 있어 조건부 진행이 적절합니다.

**진행하려면 필요한 것:**
- PMID 15692475 RCT의 설계, 규모, 결과 확인을 통한 근거 수준 확정
- 허가증 원문(MFDS)에서 경고, 금기, 적응증 정보 확보
- 상세한 작용 기전(MOA) 데이터 확보
- 중증 또는 급속 진행 환자로 제한한 pulse/단기 요법 프로토콜 및 부작용(감염, 고혈압, 혈당, 골 영향) 모니터링 계획
- 재발 관리 방안(스테로이드 절감제 등)

## 참고: 다른 예측 적응증

| 순위 | 예측 질환 | 근거 수준 | 권장 결정 | 비고 |
|------|---------|---------|---------|------|
| 2 | 알로페시아 뮤시노사 (모낭 점액증) | L5 | Hold | prednisolone이 아닌 cyclosporine 증례만 있음 |
| 3 | 휴지기 탈모 | L5 | Hold | 비염증성, 자연 회복성 질환으로 면역억제 근거 부족 |
| 4 | 탈모성 모낭염 (Quinquaud) | L4 | Hold | 병합요법 보고만 있어 prednisolone 단독 효과 불명 |
| 10 | 특발성 스테로이드 감수성 신증후군 | L1 | Proceed with Guardrails | 이미 표준 치료인 적응증으로, 대부분의 검색 문헌은 스테로이드 저항성 질환 대상 |

그 외 순위 5~9의 예측 질환은 근거가 없어 Hold로 판단되었습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Orapred Odt (prednisolone sodium phosphate) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e379543-c4cf-4e72-953b-db15b7f0c2a1) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

