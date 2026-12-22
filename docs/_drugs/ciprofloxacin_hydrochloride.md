---
layout: default
title: Ciprofloxacin Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 256
evidence_level: L5
indication_count: 9
drugbank_id: DB00537
monitor_inn: "Ciprofloxacin"
predicted_indications: ["diffuse scleroderma", "hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "punctate epithelial keratoconjunctivitis", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy"]
last_modified_at: 2026-12-20
description: "Ciprofloxacin Hydrochloride: 예측 신규 적응증 미만성 피부경화증 (diffuse scleroderma) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Ciprofloxacin Hydrochloride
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

## Ciprofloxacin Hydrochloride: 미만성 피부경화증 (diffuse scleroderma)
{: .text-alpha }

## 한 문장 요약

Ciprofloxacin hydrochloride는 DNA 복제를 억제하는 플루오로퀴놀론계 항생제로 알려진 약물입니다.
TxGNN 모델은 **미만성 피부경화증(diffuse scleroderma)**에 효과가 있을 수 있다고 예측합니다.
이 질환을 직접 다룬 문헌은 **2편**이며, 등록된 임상시험은 없습니다. 이 중 직접 근거는 피부 섬유화에 대한 소규모 임상연구 1편 정도로 제한적입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200701814/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201802241/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199201561/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200100346/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200103045/EE);  |
| 예측 신규 적응증 | 미만성 피부경화증 (diffuse scleroderma) |
| TxGNN 예측 점수 | 0.9987 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Ciprofloxacin Hydrochloride 처방 정보(Prescribing Information)의 “Mechanism of Action” 및 “Microbiology” 항목에 따르면(비공식 번역): “시프로플록사신은 플루오로퀴놀론계 항균제에 속한다. […] 시프로플록사신의 살균 작용은 세균의 DNA 복제, 전사, 복구 및 재조합에 필요한 효소인 토포이소머라제 II(DNA 자이라제) 및 토포이소머라제 IV(둘 다 제II형 토포이소머라제)의 억제로 인해 나타난다.” 영어 원문: "Ciprofloxacin is a member of the fluoroquinolone class of antibacterial agents. […] The bactericidal action of ciprofloxacin results from inhibition of the enzymes topoisomerase II (DNA gyrase) and topoisomerase IV (both Type II topoisomerases), which are required for bacterial DNA replication, transcription, repair, and recombination." ([DailyMed: Ciprofloxacin In Dextrose (ciprofloxacin) prescribing information, ProPharma Distribution](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=42c758be-4d44-018a-e063-6294a90ae041), 버전 2025-11-04; 확인일 2026-12-20). 작용 기전은 출처와 함께 위에 인용되어 있습니다 ([DailyMed](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=42c758be-4d44-018a-e063-6294a90ae041)).

신규 적응증과의 연결고리는 간접적인 두 가지입니다. 첫째, 경구 ciprofloxacin이 피부경화증 환자의 피부에서 항섬유화 효과를 보일 수 있다는 연구(PMID 20507401)가 있습니다. 해당 연구는 이중맹검 무작위 임상시험으로 소개되지만, 제공된 초록이 일부만 수록되어 결과는 확인되지 않습니다. 둘째, 전신 경화증에서는 소장 세균 과증식이 흔하며 항생제가 이를 관리하는 데 쓰입니다(PMID 7728404). 이는 질병 자체를 변화시키는 치료가 아니라 위장관 증상 관리입니다.

높은 TxGNN 점수는 계산에 의한 예측이며 그 자체로 임상 근거가 아닙니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [20507401](https://pubmed.ncbi.nlm.nih.gov/20507401/) | 2010 | 무작위 이중맹검 임상시험(초록 기준) | The Journal of Dermatology | 경구 ciprofloxacin이 피부경화증의 중증도를 줄이는지 평가. 항섬유화 효과 가능성을 탐색했으며, 제공된 초록에는 결과가 수록되지 않음 |
| [7728404](https://pubmed.ncbi.nlm.nih.gov/7728404/) | 1995 | 관찰/진단 연구 | British Journal of Rheumatology | 전신 경화증 환자 24명에서 소장 세균 과증식을 검사하고 치료 결과를 평가. 증상 관리 목적 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198801052 | 사이톱신정(시프로플록사신염산염) | 흰색의 원형 필름코팅정제 | 에이치케이이노엔(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198801052/EE) | 유효 |
| 199000351 | 싸이신주사100밀리그램,200밀리그램,400밀리그램(시프로플록사신) | (수출용)[유리용기]무색의 액체가 든 무색 바이알의 주사제, (내수용)[… | 일동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199000351/EE) | 유효 |
| 199000363 | 싸이신정500밀리그램(시프로플록사신염산염) | 백색의 타원형 필름제피정 | 일동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199000363/EE) | 유효 |
| 199201561 | 씨록주사2mg/ml(시프로플록사신)(수출명:CyrocinInj.2mg/ml,CipicinInj.2mg/ml) | 무색-미황색의 투명한 액이 든 무색 바이알 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199201561/EE) | 유효 |
| 199202254 | 프로딘정500밀리그람(염산시프로플록사신)(수출용)(수출명:프로플록스정,씨피케이시프로플록사신500,유플록스정) | 내수용:미황백색의 원형정제 수출용:백색의 장방형 필름코팅정제 | (주)씨엠지제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199202254/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

확인된 허가증은 최소 20건이며, 목록이 일부일 수 있습니다. 현재 확인된 허가는 모두 단일 성분 제제입니다.

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
미만성 피부경화증에 대해 등록된 임상시험이 없고, 직접 관련된 문헌은 소규모 연구 1편뿐이며 결과가 확인되지 않습니다. 또한 허가사항의 경고·금기 정보와 작용 기전 데이터가 없어 안전성 검토를 시작할 수 없습니다.

**진행하려면 필요한 것:**
- 식약처 허가사항(경고, 금기) 확보 및 안전성 검토
- 작용 기전(MOA) 데이터 확보
- PMID 20507401 연구의 전문을 확인해 설계, 결과, 효과 크기 평가
- 피부경화증 환자를 대상으로 한 추가 임상시험 또는 근거 검색

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Ciprofloxacin In Dextrose (ciprofloxacin) prescribing information, ProPharma Distribution](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=42c758be-4d44-018a-e063-6294a90ae041) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Ciprofloxacin In Dextrose (ciprofloxacin) prescribing information, ProPharma Distribution](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=42c758be-4d44-018a-e063-6294a90ae041) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Ciprofloxacin In Dextrose (ciprofloxacin) prescribing information, ProPharma Distribution](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=42c758be-4d44-018a-e063-6294a90ae041) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Ciprofloxacin In Dextrose (ciprofloxacin) prescribing information, ProPharma Distribution](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=42c758be-4d44-018a-e063-6294a90ae041) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

