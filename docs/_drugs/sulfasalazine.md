---
layout: default
title: Sulfasalazine
parent: 모델 예측만 (L5)
nav_order: 707
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
monitor_inn: "SULFASALAZINE"
predicted_indications: ["brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "congenital hypotrichosis with juvenile macular dystrophy", "osteoarthritis", "WHIM syndrome", "acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis"]
description: "Sulfasalazine: 예측 신규 적응증 Brachydactyly-syndactyly syndrome (근거 수준 L5). 기존 적응증: 1. 비스테로이드소염제로 반응하지 않는 류마티스관절염 2. 궤양성대장염"
---

# Sulfasalazine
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

## Sulfasalazine: Brachydactyly-syndactyly syndrome
{: .text-alpha }

## 한 문장 요약

Sulfasalazine은 한국에서 장용정 형태로 허가·시판 중인 단일 성분 약물입니다. TxGNN 모델은 상위 예측 10건을 제시했지만, 실제로 문헌 근거가 있는 것은 **골관절염(osteoarthritis)**과 **척추관절병증 감수성(spondyloarthropathy, susceptibility to)** 두 가지뿐입니다. 임상시험은 한 건도 없고, 골관절염 관련 문헌은 대부분 전임상 연구이거나 주제와 거리가 있습니다.

> 이 보고서는 예측 순위 1위(brachydactyly-syndactyly syndrome)가 아니라, 근거가 가장 풍부한 5위 예측인 **골관절염**을 중심으로 작성했습니다. 1위는 TxGNN 점수가 매우 높지만 기전적 연관성이 확인되지 않았고 근거도 전혀 없습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 비스테로이드소염제로 반응하지 않는 류마티스관절염 2. 궤양성대장염 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199803482/EE)) |
| 예측 신규 적응증 | Brachydactyly-syndactyly syndrome |
| TxGNN 예측 점수 | 0.9994 |
| 근거 수준 | L5 (전임상·기전 연구만 있음) |
| 한국 시판 현황 | 시판 중 (유효 허가 5건 / 전체 5건) |
| 허가증 수 | 5건 (유효 5건) |
| 권장 결정 | Hold (추가 연구 질문으로 분류) |

**참고: 상위 10개 예측 요약**

| 순위 | 예측 질환 | 점수 | 근거 수준 |
|-----|---------|------|---------|
| 1 | Brachydactyly-syndactyly syndrome | 0.9994 | L5 |
| 2 | Colobomatous microphthalmia-rhizomelic dysplasia syndrome | 0.9994 | L5 |
| 4 | Congenital hypotrichosis with juvenile macular dystrophy | 0.9966 | L5 |
| 5 | **Osteoarthritis** | 0.9964 | L4 |
| 6 | WHIM syndrome | 0.9962 | L5 |
| 7 | Acromesomelic dysplasia, Hunter-Thompson type | 0.9961 | L5 |
| 9 | Brachyolmia-amelogenesis imperfecta syndrome | 0.9949 | L5 |
| 10 | Myosclerosis | 0.9943 | L5 |

희귀 유전 질환 위주인 L5 항목(1, 2, 4, 6, 7, 9, 10위)은 기전적 연관성이 없고 연구도 없어 모두 Hold입니다.

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Sulfasalazine 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “설파살라진(SSZ) 또는 그 대사체인 5-아미노살리실산(5-ASA) 및 설파피리딘(SP)의 작용 방식은 동물 및 시험관 내 모델에서 관찰된 항염증 및/또는 면역조절 특성, 결합 조직에 대한 친화성, 및/또는 동물을 대상으로 한 자동방사선 촬영 연구에서 입증된 바와 같이 장액, 간 및 장벽에서 도달하는 비교적 높은 농도와 관련이 있을 수 있다. 궤양성 대장염에서 SSZ, SP 및 5-ASA의 직장 투여를 이용한 임상 연구 결과, 주된 치료 작용은 5-ASA 부분에 있을 수 있는 것으로 나타났다.” 영어 원문: "The mode of action of sulfasalazine (SSZ) or its metabolites, 5-aminosalicylic acid (5-ASA) and sulfapyridine (SP), may be related to the anti-inflammatory and/or immunomodulatory properties that have been observed in animal and in vitro models, to its affinity for connective tissue, and/or to the relatively high concentration it reaches in serous fluids, the liver and intestinal walls, as demonstrated in autoradiographic studies in animals. In ulcerative colitis, clinical studies utilizing rectal administration of SSZ, SP and 5-ASA have indicated that the major therapeutic action may reside in the 5-ASA moiety." ([DailyMed: Azulfidine En-Tabs (sulfasalazine) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b9ef541a-93c8-4428-ba45-398aa0b327d1), 버전 2026-10-27; 확인일 2026-11-19). 알려진 정보에 따르면 sulfasalazine은 항염증·면역조절 작용을 가진 약물로, NF-κB 억제와 xCT(SLC7A11) 시스템 억제가 제안되어 있습니다.

골관절염은 염증과 연골 분해가 병태에 관여하는 질환이어서 기전상 접근 가능성이 있습니다. 전임상 연구에서 sulfasalazine은 다음과 같은 효과를 보였습니다.
- 사이토카인으로 자극한 연골에서 프로테오글리칸·콜라겐 방출을 차단하고 금속단백분해효소를 하향 조절 (PMID 19690126)
- 쥐 골관절염 모델에서 염증과 연골 분해를 완화 (히알루론산 결합 제형, PMID 29548914)
- 전방십자인대 절단·반월상연골 절제 모델에서 cystine/glutamate 역수송체 억제를 통해 연골 파괴를 감소 (PMID 26466556)

다만 이는 모두 전임상 또는 간접 근거입니다. 사람 대상 임상시험 근거가 없어 효능을 확인할 수 없습니다.

한편 척추관절병증(8위)은 sulfasalazine이 말초 관절염과 IBD 연관 관절병증에 DMARD로 쓰여 온 질환군이어서 생물학적으로 타당한 연결이 있습니다. 다만 "감수성" 항목은 임상 질환이 아니므로 강직성 척추염, 반응성 관절염, 건선관절염 등 실제 임상 질환에 대응시켜 별도로 근거를 확인해야 합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

골관절염 예측과 관련된 문헌 중 sulfasalazine과 직접 관련된 주요 연구입니다. 나머지 문헌은 주제와 거리가 있어 제외했습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [29548914](https://pubmed.ncbi.nlm.nih.gov/29548914/) | 2018 | 전임상 (동물) | Int J Biol Macromol | Sulfasalazine 함유 히알루론산이 60일간 지속 방출되며 쥐 골관절염 모델에서 염증·연골 분해 완화 |
| [26466556](https://pubmed.ncbi.nlm.nih.gov/26466556/) | 2016 | 전임상 (동물) | J Orthop Res | Cystine/glutamate 역수송체 억제로 연골 파괴 감소 |
| [19690126](https://pubmed.ncbi.nlm.nih.gov/19690126/) | 2009 | 전임상 (in vitro) | Rheumatology (Oxford) | 사이토카인 자극 연골에서 프로테오글리칸·콜라겐 방출 차단, 금속단백분해효소 하향 조절 |
| [24329131](https://pubmed.ncbi.nlm.nih.gov/24329131/) | 2014 | 전임상 (in vitro) | Mod Rheumatol | Sulfasalazine과 tofacitinib이 관절 연골세포의 단백질 프로필에 미치는 영향 |
| [1673814](https://pubmed.ncbi.nlm.nih.gov/1673814/) | 1991 | 전임상 (in vitro) | Wien Klin Wochenschr | Sulfasalazine 및 대사체가 사람 활막 조직의 프로스타글란딘·류코트리엔 방출에 미치는 영향 |
| [35958605](https://pubmed.ncbi.nlm.nih.gov/35958605/) | 2022 | 리뷰 | Front Immunol | 염증성 관절염에서 ferroptosis의 역할 (일반 리뷰) |

**척추관절병증 관련 참고 문헌 (8위 예측)**

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [15922688](https://pubmed.ncbi.nlm.nih.gov/15922688/) | 2005 | 리뷰 | Am J Med | 척추관절염의 병인과 치료 최신 동향 |
| [18166219](https://pubmed.ncbi.nlm.nih.gov/18166219/) | 2008 | 리뷰 | Semin Arthritis Rheum | 척추관절염의 분류, 유전적 감수성, 병리, 치료 반응 |
| [19938189](https://pubmed.ncbi.nlm.nih.gov/19938189/) | 2009 | 리뷰 | World J Gastroenterol | 염증성 장질환의 류마티스 증상 |
| [25413361](https://pubmed.ncbi.nlm.nih.gov/25413361/) | 2014 | 유전적 연관성 연구 | BMC Pharmacol Toxicol | 중국 한족 강직성 척추염 환자의 NAT 다형성과 sulfasalazine 이상반응의 상관성 (효능 근거 아님) |

<!-- review:begin kr-lt-20261225-sulfasalazine-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Sulfasalazine을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00422227](https://clinicaltrials.gov/study/NCT00422227) | Study Comparing Etanercept With Usual DMARD Therapy in Subjects With Rheumatoid Arthritis in the Asia Pacific Region | Phase 4 | Completed | 300 | Incheon · Seoul | 2007-06 – 2009-03 |
| [NCT01709578](https://clinicaltrials.gov/study/NCT01709578) | To Evaluate The Effect Of SAR153191 (REGN88) Added To Other RA Drugs In Patients With RA Who Are Not Responding To Or Intolerant Of Anti-TNF Therapy (… | Phase 3 | Completed | 546 | Investigational Site Number 410017 · Investigational Site Number 410016 | 2012-10 – 2015-03 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-sulfasalazine-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199803482 | 조피린장용정(설파살라진) | 황색의 장용성 코팅정제 | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199803482/EE) | 유효 |
| 199806926 | 사피루진이엔정500(설파살라진)(수출용) | 백색의 타원형 장용성 필름코팅정제 | 초당약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199806926/EE) | 유효 |
| 200403301 | 아자설판장용정500밀리그램(설파살라진(살라조설파피리딘))(수출용) | 황색～황갈색 타원형의 장용성 필름코팅 정제 | (주)유영제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200403301/EE) | 유효 |
| 201209552 | 사조핀정 (설파살라진)(수출용) | 주황색타원형의장용성코팅정 | (주)비씨월드제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201209552/EE) | 유효 |
| 201110251 | 아자설판장용정250밀리그램(설파살라진)(수출용) | 황색~황갈색 원형의 장용성 필름코팅정 | (주)유영제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201110251/EE) | 유효 |

<!-- licenses:end -->

5건 중 4건은 수출용 허가입니다.

<!-- review:begin kr-lf-20261225-sulfasalazine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Sulfasalazine의 자료에는 허가 5건이 있고, 그중 5건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M083653]설파살라진 | 5 |
| 업체 | (주)유영제약 | 2 |
| 업체 | 한림제약(주) | 1 |
| 업체 | 초당약품공업(주) | 1 |
| 업체 | (주)비씨월드제약 | 1 |
| 제형 구성 | 단일제 | 5 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 5건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-sulfasalazine-1 -->

## 안전성 고려사항

허가사항의 경고·금기 정보는 이 보고서에 반영되지 않았으므로 허가사항을 참조하세요.

**지식 그래프 기반 금기 질환 (허가 문서가 아닌 TxGNN 지식 그래프 기준)**
- 혈액 질환: 호중구감소증, 무과립구증, 재생불량성 빈혈, G6PD 결핍
- 대사 질환: 포르피린증(유전성 포함), 글리코겐 저장병, 시스틴뇨증, 갈락토오스혈증
- 장기 질환: 신장 질환, 간 질환, 담낭 질환, 요로 폐쇄, 요관 농양
- 호흡기 질환: 천식(내인성·알레르기성 포함)
- 기타: 느린 아세틸화 대사 유형(slow acetylation)

**약물 상호작용** (총 100건 조회, 일부 표시)
- **주요(Major)**: Prilocaine(국소), 사람 면역글로불린 G(정맥), Methenamine
- **중등도(Moderate)**: Ketorolac, Ibuprofen, Celecoxib 등 NSAID, Acyclovir, Ethinylestradiol, Estradiol, Alpelisib, Amphotericin B, Amikacin, Apalutamide, Azathioprine, Asparaginase, Bacitracin 등
- **경미(Minor)**: Folic acid

골관절염 환자는 NSAID를 병용하는 경우가 많으므로 NSAID와의 상호작용에 유의해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
골관절염 예측은 TxGNN 점수(0.9964)가 높지만 근거는 전임상 연구뿐이며 임상시험이 없습니다(L4). 나머지 상위 예측은 대부분 희귀 유전 질환으로, 기전적 연결이나 근거가 전혀 없습니다. 안전성 데이터(허가사항 경고·금기)도 확보되지 않아 안전성 선별 단계로 진행할 수 없습니다.

**진행하려면 필요한 것:**
- MFDS 허가사항(경고·금기) 확보 및 분석: 안전성 선별의 필수 선행 조건
- DrugBank에서 작용 기전(MOA) 데이터 확보
- 골관절염에 대한 사람 대상 임상 근거 검색 및 평가(체계적 문헌고찰, 임상시험 등록 확인)
- 척추관절병증 "감수성" 항목을 강직성 척추염·반응성 관절염·건선관절염 등 임상 질환으로 매핑하고, 가이드라인 수준 근거를 별도 검증
- 제형(경구 장용정) 측면에서 골관절염 국소 치료 적합성 검토(히알루론산 결합 관절강 내 제형은 전임상 단계)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Azulfidine En-Tabs (sulfasalazine) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b9ef541a-93c8-4428-ba45-398aa0b327d1) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 5건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

