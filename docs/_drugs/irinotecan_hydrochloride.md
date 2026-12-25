---
layout: default
title: Irinotecan Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 525
evidence_level: L5
indication_count: 1
drugbank_id: DB00762
monitor_inn: "Irinotecan"
predicted_indications: ["female breast carcinoma"]
last_modified_at: 2026-12-19
description: "Irinotecan Hydrochloride: 예측 신규 적응증 여성 유방암 (female breast carcinoma) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Irinotecan Hydrochloride
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **1** 건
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

## Irinotecan Hydrochloride: 여성 유방암 (female breast carcinoma)
{: .text-alpha }

## 한 문장 요약

Irinotecan Hydrochloride는 활성 대사체 SN-38을 통해 토포이소머라제 I을 억제하는 세포독성 항암제입니다.
TxGNN 모델은 **여성 유방암(female breast carcinoma)**에 효과가 있을 수 있다고 예측하지만, 이 약 자체를 직접 검증한 근거는 초기 임상 위주의 소규모 자료에 그칩니다.
현재 **9건의 임상시험**과 **20편의 문헌**이 연결되어 있으나, 대부분 병용요법 또는 SN-38 항체-약물 접합체(sacituzumab govitecan)에 관한 것입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202400089/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201706868/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200600012/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200708745/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200600505/EE);  |
| 예측 신규 적응증 | 여성 유방암 (female breast carcinoma) |
| TxGNN 예측 점수 | 0.9908 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 9건 / 전체 10건) |
| 허가증 수 | 10건 (유효 9건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

Irinotecan은 SN-38의 전구약물입니다. SN-38은 토포이소머라제 I을 억제하여 빠르게 분열하는 세포에 DNA 손상을 일으킵니다. 현재 상세한 작용 기전 데이터는 별도로 수집되지 않았으며, 위 설명은 제공된 문헌 내용에 근거합니다.

유방암과 관련해 가장 두드러진 신호는 간접적입니다. SN-38은 항-Trop-2 항체-약물 접합체인 sacituzumab govitecan의 세포독성 탑재체입니다. 이 약은 HR+/HER2- 및 삼중음성 전이성 유방암에서 효능을 보였습니다(TROPiCS-02, 3상). 이는 유방암에서 토포이소머라제 I 억제가 생물학적으로 타당함을 뒷받침합니다.

다만 이것은 유리 약물(free drug)인 irinotecan의 직접 근거가 아닙니다. Irinotecan 자체는 유방암에서 capecitabine 또는 gemcitabine과의 1상 병용시험, 그리고 1998년 종설 정도의 초기·소규모 자료만 있습니다. 또한 mitomycin과의 순차 투여에 대한 전임상 근거를 다룬 문헌(2003)에서도 irinotecan의 유방암 단독 활성은 제한적(marginal)으로 서술됩니다. 높은 TxGNN 점수는 컴퓨터 예측일 뿐 임상 근거를 대체하지 않습니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT00083148](https://clinicaltrials.gov/study/NCT00083148) | Phase 1 | 완료 | 12 | 진행성 유방암에서 irinotecan 후 capecitabine 투여의 부작용과 적정 용량 평가. 유방암 특이적이나 표본이 매우 작음 |
| [NCT03678883](https://clinicaltrials.gov/study/NCT03678883) | Phase 1/2 | 활성(모집 종료) | 350 | GSK-3β 억제제 9-ING-41을 irinotecan 등 항암제와 병용, 유방암 코호트 포함. irinotecan은 병용 골격이라 효과 귀속이 어려움 |
| [NCT00031681](https://clinicaltrials.gov/study/NCT00031681) | Phase 1 | 완료 | 41 | UCN-01 + irinotecan, 삼중음성 유방암 포함 고형암. 용량·안전성 중심 |
| [NCT00004095](https://clinicaltrials.gov/study/NCT00004095) | Phase 1 | 완료 | 38 | 고형암에서 irinotecan + gemcitabine. 유방암 특이적 아님 |
| [NCT05453825](https://clinicaltrials.gov/study/NCT05453825) | Phase 2 | 불명 | 180 | navicixizumab 단독 또는 paclitaxel/irinotecan 병용 바스켓 시험(삼중음성 유방암 코호트 포함) |
| [NCT02419495](https://clinicaltrials.gov/study/NCT02419495) | Phase 1 | 조기 종료 | 221 | selinexor와 여러 표준 항암제(irinotecan 포함) 병용 안전성 시험 |
| [NCT06769425](https://clinicaltrials.gov/study/NCT06769425) | Phase 1 | 모집 중 | 157 | PARP1 억제제 HS-10502 병용요법 안전성·PK 시험 |
| [NCT06840886](https://clinicaltrials.gov/study/NCT06840886) | Phase 1 | 모집 중 | 426 | PHST001 용량 증량 시험. irinotecan의 역할 불명확 |
| [NCT05238831](https://clinicaltrials.gov/study/NCT05238831) | Early Phase 1 | 철회 | 0 | 정밀의학 기반 맞춤 치료 탐색 시험. 등록 0명으로 생성된 데이터 없음 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [32223649](https://pubmed.ncbi.nlm.nih.gov/32223649/) | 2020 | RCT(시험 설계) | Future Oncol | HR+/HER2- 전이성 유방암에서 sacituzumab govitecan(SN-38 탑재 ADC)을 평가하는 3상 TROPiCS-02. irinotecan 자체의 근거는 아님 |
| [41371050](https://pubmed.ncbi.nlm.nih.gov/41371050/) | 2026 | 2상 연구 | Eur J Cancer | HER2 음성 유방암 뇌전이 환자에서 리포좀 irinotecan(nal-IRI)을 평가한 PHENOMENAL 2상 연구 |
| [12800602](https://pubmed.ncbi.nlm.nih.gov/12800602/) | 2003 | 종설 | Oncology (Williston Park) | 진행성 유방암에서 mitomycin과 irinotecan 순차 투여의 근거. 각 약제의 단독 활성은 제한적이나 전임상에서 상승 효과 시사 |
| [9726101](https://pubmed.ncbi.nlm.nih.gov/9726101/) | 1998 | 종설 | Oncology (Williston Park) | 림프종, 백혈병, 유방암 등 다양한 종양에서 irinotecan의 항종양 활성 개관 |
| [25944802](https://pubmed.ncbi.nlm.nih.gov/25944802/) | 2015 | 1상 시험 | Clin Cancer Res | sacituzumab govitecan의 다양한 전이성 고형암 대상 최초 인체 시험 |
| [31398063](https://pubmed.ncbi.nlm.nih.gov/31398063/) | 2019 | 종설 | Expert Rev Anticancer Ther | 삼중음성 유방암에서 sacituzumab govitecan의 의의 |
| [28503956](https://pubmed.ncbi.nlm.nih.gov/28503956/) | 2017 | 종설 | Expert Opin Biol Ther | sacituzumab govitecan 항체-약물 접합체 개관 |
| [26101915](https://pubmed.ncbi.nlm.nih.gov/26101915/) | 2015 | 전임상 | Oncotarget | Trop-2 표적 SN-38 접합체의 시험관·생체 내 효능 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200101326 | 캄토프주(이리노테칸염산염) | 미황색의 맑은 액이 든 바이알 주사제 | 에이치케이이노엔(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200101326/EE) | 유효 |
| 200600012 | 크래칸주(이리노테칸염산염) | 미황색의 맑은 액이 든 바이알 주사제 | 신풍제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200600012/EE) | 유효 |
| 200600473 | 이노테칸주(이리노테칸염산염) | 연한 노란색의 투명한 액상제제가 들어있는 바이알 제제 | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200600473/EE) | 유효 |
| 200600505 | 이리테신주(이리노테칸염산염) | 미황색의 투명한 액상제제가 들어있는 바이알제제 | 광동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200600505/EE) | 유효 |
| 200607733 | 캠테칸주(이리노테칸염산염) | 미황색의 맑은 액이 든 바이알 제제 | (주)유한양행 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200607733/EE) | 유효 |

위 표는 허가 10건 중 5건입니다.

<!-- licenses:end -->

전체 10건 중 위 5건만 나열했으며, 나머지 허가 중 1건(일동이리노테칸주사, 수출용)은 취하·취소 상태입니다.

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 약물 (토포이소머라제 I 억제제, 캄프토테신 계열) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | CBC(분류 포함), 간·신기능 등. 상세 항목은 허가사항 참조 |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

<!-- review:begin kr-lf-20261225-irinotecan_hydrochloride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Irinotecan Hydrochloride의 자료에는 허가 10건이 있고, 그중 9건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M234818]이리노테칸염산염 | 9 |
| 업체 | 한국유나이티드제약(주) | 1 |
| 업체 | 한국세르비에(주) | 1 |
| 업체 | 신풍제약(주) | 1 |
| 업체 | 제일약품(주) | 1 |
| 업체 | 광동제약(주) | 1 |
| 업체 | 그 밖에 4종 | 4 |
| 제형 구성 | 단일제 | 9 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 9건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-irinotecan_hydrochloride-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
유방암을 직접 연구한 근거는 소규모 1상 시험과 오래된 종설에 한정되며, 가장 강한 신호(3상 TROPiCS-02)는 SN-38 접합체 약물의 것이어서 irinotecan 자체의 근거가 아닙니다. 따라서 근거 수준은 L5이며, 허가사항 안전성 정보도 확보되지 않았습니다.

**진행하려면 필요한 것:**
- 허가사항(첨부문서)의 경고·금기 정보 확보 및 분석
- 작용 기전(MOA) 데이터 보완(DrugBank 등)
- 유방암에서 irinotecan(또는 리포좀 제제)을 직접 평가한 2상 이상 임상 근거(예: PHENOMENAL 연구 결과 확인)
- 유방암 하위 유형별(HR+/HER2-, 삼중음성) 표적 환자군 정의

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 9건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

