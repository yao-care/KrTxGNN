---
layout: default
title: Mercaptopurine
parent: 중등도 근거 (L3-L4)
nav_order: 503
evidence_level: L3
indication_count: 8
monitor_inn: "Mercaptopurine"
predicted_indications: ["myeloid leukemia", "pregerminal center chronic lymphocytic leukemia/small lymphocytic lymphoma", "chronic lymphocytic leukemia/small lymphocytic lymphoma with immunoglobulin heavy chain variable-region gene somatic hypermutation", "pulmonary blastoma", "Hodgkins lymphoma", "primary pulmonary lymphoma", "small cell lung carcinoma", "well-differentiated fetal adenocarcinoma of the lung"]
last_modified_at: 2026-11-24
description: "Mercaptopurine: 예측 신규 적응증 골수성 백혈병 (근거 수준 L3). 기존 적응증: 급성 임파구성 백혈병 이나 급성 골수성 백혈병의 유지치료, 만성 과립구성 백혈병, 급성 백혈병"
---

# Mercaptopurine
{: .fs-9 }

근거 수준: **L3** | 예측 적응증: **8** 건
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

## Mercaptopurine: 기존 적응증 정보 미확인에서 골수성 백혈병으로
{: .text-alpha }

## 한 문장 요약

Mercaptopurine은 퓨린 계열 항대사제입니다. 한국 허가증에는 적응증 본문이 아닌 링크만 기재되어 있어, 허가 적응증은 이번 자료에서 확인되지 않았습니다.
TxGNN 모델은 **골수성 백혈병(myeloid leukemia)**에 효과가 있을 수 있다고 예측합니다. 이 질환을 직접 다룬 소규모 초기 임상시험 2건과 관찰 연구 문헌이 있으나, 대부분의 대규모 시험은 다제 병용요법이어서 단독 효과를 분리하기 어렵습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 급성 임파구성 백혈병 이나 급성 골수성 백혈병의 유지치료, 만성 과립구성 백혈병, 급성 백혈병 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200607040/EE)) |
| 예측 신규 적응증 | 골수성 백혈병 |
| TxGNN 예측 점수 | 0.9994 |
| 근거 수준 | L3 (골수성 백혈병을 직접 다룬 관찰 연구 수준) |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Mercaptopurine 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “머캅토퓨린은 세포 내 수송 및 활성화를 거쳐 티오구아닌 뉴클레오티드(TGN)를 포함한 대사체를 형성하는 퓨린 유사체이다. TGN이 DNA 또는 RNA에 혼입되면 세포 주기 정지 및 세포 사멸이 초래된다.” 영어 원문: "Mercaptopurine is a purine analog that undergoes intracellular transport and activation to form metabolites including thioguanine nucleotides (TGNs). Incorporation of TGNs into DNA or RNA results in cell-cycle arrest and cell death." ([DailyMed: mercaptopurine prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a366cf3-91f0-4aa4-8f34-a7a27cad8f15), 버전 2026-07-22; 확인일 2026-11-19). 알려진 정보에 따르면 Mercaptopurine은 퓨린 항대사제입니다. 대사체인 티오구아닌 뉴클레오타이드가 DNA와 RNA에 삽입되고 퓨린 신생합성을 억제하므로, 빠르게 분열하는 골수성 아세포에 세포독성을 보일 수 있습니다.

문헌상 Mercaptopurine은 급성 림프모구성 백혈병(ALL) 유지요법에 쓰입니다. 경구 6-MP와 메토트렉세이트 유지요법은 이식이 어려운 급성 골수성 백혈병(AML) 환자에서도 탐색되었습니다. 이 때문에 백혈병 계열 질환으로의 확장은 기전상 설명 가능합니다.

다만 이 약의 기존 적응증이 이번 자료에서 확인되지 않아, 기존 적응증과 신규 적응증의 연관성은 직접 비교할 수 없습니다. 또한 목록의 3상 시험 상당수는 급성 전골수성 백혈병(APL), 다운증후군 AML 등의 다제 병용 프로토콜입니다. 이 경우 Mercaptopurine 자체의 기여는 분리할 수 없습니다.

## 임상시험 근거

Mercaptopurine이 명시된 시험을 우선 나열했으며, 나머지는 약물의 역할이 제목만으로 확인되지 않습니다.

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT06199557](https://clinicaltrials.gov/study/NCT06199557) | Phase 1/2 | 모집 중 | 48 | 표준 유도요법이 어려운 AML 또는 고위험 MDS에서 6-MP + 발프로산(또는 하이드록시우레아 + 발프로산) 안전성·예비 효능 평가 |
| [NCT05506332](https://clinicaltrials.gov/study/NCT05506332) | Phase 1 | 모집 중 | 10 | 재발/불응성 AML에서 베네토클락스 + 6-MP 병용 평가 (매우 소규모) |
| [NCT00003934](https://clinicaltrials.gov/study/NCT00003934) | Phase 3 | 완료 | 420 | 미치료 APL에서 트레티노인 간헐 투여 vs 트레티노인 + Mercaptopurine·메토트렉세이트 유지요법 비교 |
| [NCT00492856](https://clinicaltrials.gov/study/NCT00492856) | Phase 3 | 완료 | 105 | 저·중등도 위험 APL에서 유지요법 vs 관찰 (SWOG S0521), 약물 역할 미확인 |
| [NCT00002701](https://clinicaltrials.gov/study/NCT00002701) | Phase 3 | 불명 | 750 | APL에서 ATRA + 이다루비신 유도 후 미세잔존질환에 따른 유지요법 무작위 배정 |
| [NCT00136084](https://clinicaltrials.gov/study/NCT00136084) | Phase 3 | 완료 | 238 | 신규 진단 AML/골수이형성증에서 시타라빈 용량이 다른 두 다제 화학요법 비교 |
| [NCT02521493](https://clinicaltrials.gov/study/NCT02521493) | Phase 3 | 활성, 모집 종료 | 280 | 다운증후군 AML에서 반응 기반 위험 층화 요법 (다제 프로토콜) |
| [NCT02688140](https://clinicaltrials.gov/study/NCT02688140) | Phase 3 | 완료 | 133 | 고위험 APL에서 ATO + ATRA + 이다루비신 vs AIDA 요법 |
| [NCT00482833](https://clinicaltrials.gov/study/NCT00482833) | Phase 3 | 완료 | 276 | 비고위험 APL에서 ATO + ATRA vs AIDA 요법 |
| [NCT00866918](https://clinicaltrials.gov/study/NCT00866918) | Phase 3 | 완료 | 106 | 소아 APL에서 ATO를 공고요법에 사용하는 위험 적응 치료 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [26425037](https://pubmed.ncbi.nlm.nih.gov/26425037/) | 2015 | 코호트 | J Korean Med Sci | 이식이 어려운 AML 환자에서 관해 후 6-MP(매일) + 메토트렉세이트(주 1회) 경구 유지요법 2년 적용, 무백혈병 생존기간과 전체 생존기간 평가 |
| [27275453](https://pubmed.ncbi.nlm.nih.gov/27275453/) | 2016 | 전향적 예비연구 | South Asian J Cancer | 고령 AML에서 경구 6-MP 메트로노믹(저용량 지속) 요법의 완화적 치료 가능성 탐색 |
| [38828002](https://pubmed.ncbi.nlm.nih.gov/38828002/) | 2024 | 코호트 | Ther Adv Hematol | 중국 다기관 소아 AML에서 이중 유도 및 ALL형 공고요법을 포함한 강화 화학요법 보고 |
| [32459546](https://pubmed.ncbi.nlm.nih.gov/32459546/) | 2020 | 후향 분석 | Pediatr Hematol Oncol | 소아 연소성 골수단핵구성 백혈병(JMML)에서 시타라빈 → 6-MP 순차 요법의 결과 분석 |
| [3513537](https://pubmed.ncbi.nlm.nih.gov/3513537/) | 1986 | 임상 연구 | Am J Clin Oncol | 만성 과립구성 백혈병 92명에서 하이드록시우레아 단독 vs 하이드록시우레아 + 6-MP 병용 비교 |
| [33183436](https://pubmed.ncbi.nlm.nih.gov/33183436/) | 2021 | 리뷰 | J Nanosci Nanotechnol | 6-MP는 백혈병 치료의 1차 약물이나 낮은 수용성과 독성이 한계이며, 나노 약물전달체로 이를 개선하려는 연구 정리 |
| [2676034](https://pubmed.ncbi.nlm.nih.gov/2676034/) | 1989 | 리뷰 | Blood Rev | 6-MP, 6-티오구아닌 등 퓨린 대사를 표적으로 하는 백혈병 화학요법 개관 |
| [12057059](https://pubmed.ncbi.nlm.nih.gov/12057059/) | 2000 | 리뷰 | Curr Treat Options Oncol | APL 치료에서 ATRA와 화학요법 병용의 역할 개관 |
| [34442422](https://pubmed.ncbi.nlm.nih.gov/34442422/) | 2021 | 리뷰 | J Pers Med | 티오퓨린의 골수억제 등 중증 이상반응과 NUDT15 유전자 다형성의 중요성 |
| [28152123](https://pubmed.ncbi.nlm.nih.gov/28152123/) | 2017 | 관찰 연구 | JAMA Oncol | 자가면역질환 치료와 골수이형성증후군/AML 발생의 연관성 (치료 관련 골수성 종양 안전성 맥락) |

<!-- review:begin kr-lt-20261225-mercaptopurine-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Mercaptopurine을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT06099366](https://clinicaltrials.gov/study/NCT06099366) | Treatment of Newly Diagnosed Standard Risk Acute Lymphoblastic Leukemia in Children | Phase 2 | Recruiting | 116 | Asan Medical Center · Samsung Medical Center · Pusan National University Yangsan Hospital 외 10곳 | 2024-03-05 – 2033-12-31 |
| [NCT02303821](https://clinicaltrials.gov/study/NCT02303821) | Study of Carfilzomib in Combination With Induction Chemotherapy in Children With Relapsed or Refractory Acute Lymphoblastic Leukemia | Phase 1 | Completed | 141 | Seoul National University Hospital · Asan Medical Center · Samsung Medical Center 외 1곳 | 2015-02-16 – 2024-06-28 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-mercaptopurine-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200607040 | 멜캅토정(메르캅토푸린)(수출용) | 미황색의 원형정제 | 대한뉴팜(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200607040/EE) | 유효 |

위 표는 허가 2건 중 1건입니다.

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 약물 (퓨린 항대사제) |
| 골수억제 위험 | 문헌상 티오퓨린 계열의 주요 이상반응으로 보고됨. 정확한 빈도 등급은 허가사항 참조 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 혈구 검사(CBC) 등 혈액학적 지표. NUDT15 및 TPMT 유전자 다형성이 이상반응 예측에 활용됨(문헌) |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

<!-- review:begin kr-lf-20261225-mercaptopurine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Mercaptopurine의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040148]메르캅토푸린 | 1 |
| 주성분 (MFDS 원문) | [M223006]메르캅토푸린수화물 | 1 |
| 업체 | 대한뉴팜(주) | 1 |
| 업체 | 한국유나이티드제약(주) | 1 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-mercaptopurine-1 -->

## 안전성 고려사항

- **약물 상호작용**: 상호작용 조회 결과 총 100건이 확인되었으며, 이 중 상위 20건을 검토했습니다.
  - 중등도: Mesalazine, Balsalazide, Olsalazine, Sulfasalazine (모두 5-ASA 계열), Naltrexone
  - 경미: Levofloxacin
  - 등급 미상: Calcitriol, Pantoprazole, Omeprazole, Lansoprazole, Doxycycline, Morphine, Metformin, Prednisone, Hydrocortisone 등 14건
- 허가사항상 경고·금기는 이번 자료에 포함되지 않았으므로 허가사항을 직접 확인해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
골수성 백혈병을 직접 다룬 근거는 소규모 초기 임상시험 2건과 관찰 연구 수준에 그칩니다. 대규모 3상 시험은 다제 병용 프로토콜이어서 Mercaptopurine의 단독 기여를 확인할 수 없습니다. 또한 허가 적응증과 경고·금기 정보가 확인되지 않아 안전성 검토를 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- MFDS 허가사항(적응증, 경고, 금기) 문서를 내려받아 확인
- 작용 기전(MOA) 데이터 보완
- NCT06199557, NCT05506332 결과 확인 및 Mercaptopurine 단독 기여를 분리할 수 있는 비교 시험 근거 확보
- 이식 비적격 AML 유지요법 관찰 연구의 효능 결과 정밀 검토
- 골수억제 및 NUDT15/TPMT 검사를 포함한 안전성 모니터링 계획 수립

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: mercaptopurine prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a366cf3-91f0-4aa4-8f34-a7a27cad8f15) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

