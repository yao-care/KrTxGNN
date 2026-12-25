---
layout: default
title: Iodixanol
parent: 모델 예측만 (L5)
nav_order: 430
evidence_level: L5
indication_count: 2
monitor_inn: "Iodixanol"
predicted_indications: ["osteoarthritis", "rheumatoid arthritis"]
last_modified_at: 2026-11-25
description: "Iodixanol: 예측 신규 적응증 골관절염 (근거 수준 L5). 기존 적응증: 1. 성인에 있어서 다음의 조영술에 X선 조영제로 투여한다. 심혈관조영, 뇌혈관조영(종래의 조영술)…"
---

# Iodixanol
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **2** 건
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

## Iodixanol: 조영 목적 사용에서 골관절염으로
{: .text-alpha }

## 한 문장 요약

Iodixanol은 요오드 기반의 비이온성 등삼투압 조영제로, 한국에서 영상 진단용 주사제로 허가되어 있습니다.
TxGNN 모델은 **골관절염(osteoarthritis)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 연구한 임상시험은 **0건**입니다. 문헌 5편은 모두 조영제를 영상 탐침으로 사용한 연구이며 치료 효과를 보여주지 않습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 성인에 있어서 다음의 조영술에 X선 조영제로 투여한다. 심혈관조영, 뇌혈관조영(종래의 조영술), 말초동맥조영(종래의 조영술), 복부혈관조영(동맥 DSA), 정맥요로 조영(IVP), 정맥조영, CT 조영증강, 척수조영(요추, 흉추, 경추), 관절조영, 자궁난관조영, 소화관조영 2… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199806675/EE)) |
| 예측 신규 적응증 | 골관절염 |
| TxGNN 예측 점수 | 0.9907 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 8건 / 전체 8건) |
| 허가증 수 | 8건 (유효 8건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Iodixanol 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “이오딕사놀의 혈관 내 주사는 조영제가 흐르는 경로에 있는 혈관을 불투명하게 하여 내부 구조를 시각화할 수 있게 한다. 신체 영상 촬영에서 요오드화 조영제는 혈관에서 혈관외 공간으로 확산된다.” 영어 원문: "Intravascular injection of iodixanol opacifies vessels in the path of flow of the contrast agent, permitting visualization of internal structures. In imaging of the body, iodinated contrast agents diffuse from the vascular into the extravascular space." ([DailyMed: Visipaque (iodixanol) prescribing information, GE Healthcare Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d964c13-88ad-43be-88d4-a3a7ea4d5b5e), 버전 2026-10-16; 확인일 2026-11-19). 알려진 정보에 따르면 Iodixanol은 요오드 기반의 비이온성 등삼투압 조영제이며, 질환을 변화시키는 약리 작용은 알려져 있지 않습니다.

검색된 문헌에서 Iodixanol은 치료제가 아니라 영상 탐침으로 쓰였습니다. 연골의 CT 조영, 연골-연골하골 경계의 용질 이동 모델링 등이 그 예입니다. 이는 연골 기능을 평가하는 진단적 유용성을 보여줄 뿐, 골관절염 치료 효과를 뒷받침하지 않습니다. 0.9907이라는 높은 점수는 TxGNN 모델(딥러닝)이 산출한 것으로, 관련 질환 사이에서 모델이 학습한 유사성을 반영할 수 있으며 생물학적 근거는 아닙니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [39012563](https://pubmed.ncbi.nlm.nih.gov/39012563/) | 2024 | 전임상 영상 연구 | Ann Biomed Eng | 나노입자 확산 CT 영상으로 연골 기능을 평가함 |
| [40155520](https://pubmed.ncbi.nlm.nih.gov/40155520/) | 2025 | 전임상 영상 연구 | Ann Biomed Eng | 광자계수 CT에서 이중 조영제로 연골 건강 상태를 평가함 |
| [28063646](https://pubmed.ncbi.nlm.nih.gov/28063646/) | 2017 | 계산/생체 외 연구 | J Biomech | Iodixanol을 확산 CT 조영제로 사용해 연골-연골하골 경계의 투과성을 연구함 |
| [27793406](https://pubmed.ncbi.nlm.nih.gov/27793406/) | 2016 | 유한요소 모델링 | J Biomech | 연골-연골하골 경계의 중성 용질 이동을 모델링함 |
| [30374787](https://pubmed.ncbi.nlm.nih.gov/30374787/) | 2018 | 시험관 내 연구 | J Exp Orthop | 요오드 조영제가 초기 시점에서 자가 PRP의 혈소판 기능에 영향을 주지 않음 (적합성 확인이며 효능 아님) |

<!-- review:begin kr-lt-20261225-iodixanol-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Iodixanol을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00823628](https://clinicaltrials.gov/study/NCT00823628) | Contrast-medium Induced Nephrotoxicity in Patients Undergoing Coronary Angiography - Iodixanol Versus Iopromide | Phase 4 | Completed | 420 | Cardiovascular Center, Seoul National University Bundang Hospital | 2009-02 – 2010-06 |
| [NCT00247325](https://clinicaltrials.gov/study/NCT00247325) | RECOVER:Comparison of Renal Toxicity Between Visipaque(Iodixanol)and Hexabrix(Ioxaglate)in Renal Insufficiency Undergoing Coronary Angiography | Phase 4 | Completed | – | Seoul National University Hospital , Cardiovascular Center | 2004-01 – 2004-12 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-iodixanol-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199806675 | 비지파크주270밀리그람(요오딕사놀) | 무색투명한 유리용기 또는 폴리프로필렌병에 든 무색 내지 미황색의 투명한… | 지이헬스케어에이에스한국지점 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199806675/EE) | 유효 |
| 199806676 | 비지파크주320밀리그람(요오딕사놀) | 무색투명한 유리용기 또는 폴리프로필렌병에 든 무색 내지 미황색의 투명한… | 지이헬스케어에이에스한국지점 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199806676/EE) | 유효 |
| 200810090 | 듀오레이주사270밀리그램(요오딕사놀) | 무색 내지 미황색의 청명한 액체가 든 바이알 주사제 | 동국생명과학(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200810090/EE) | 유효 |
| 200810089 | 듀오레이주사320밀리그램(요오딕사놀) | 무색 내지 미황색의 청명한 액체가 든 바이알 주사제 | 동국생명과학(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200810089/EE) | 유효 |
| 201204546 | 이오레이320주(요오딕사놀)(수출용) | 무색투명한 유리용기 또는 폴리프로필렌병에 든 무색 내지 미황색의 투명한… | 대한약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201204546/EE) | 유효 |

위 표는 허가 8건 중 5건입니다.

<!-- licenses:end -->

이 외에 수출용 이오레이270주(허가번호 201204545) 등도 허가되어 있습니다. 허가 건수와 상태는 빠른 개요와 위 표에 있습니다.

<!-- review:begin kr-lic-20261124c-iodixanol-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “6건 모두 단일 성분 제제입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-iodixanol-1 -->

<!-- review:begin kr-lic-20261125b-iodixanol-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “이 외에 수출용 이오레이270주(허가번호 201204545) 1건이 더 있습니다.” 식품의약품안전처 의약품안전나라(nedrug) 현행 허가 목록(2026-11-25 데이터) 기준으로 수정했습니다: 2026-03 이후 엑사놀주 제품이 새로 허가되어, 표 밖의 허가가 1건만이 아닙니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125b-iodixanol-1 -->

<!-- review:begin kr-lf-20261225-iodixanol-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Iodixanol의 자료에는 허가 8건이 있고, 그중 8건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M089870]요오딕사놀 | 6 |
| 주성분 (MFDS 원문) | 이오딕사놀 | 2 |
| 업체 | 지이헬스케어에이에스한국지점 | 2 |
| 업체 | 동국생명과학(주) | 2 |
| 업체 | 대한약품공업(주) | 2 |
| 업체 | (주)오스코리아제약 | 2 |
| 제형 구성 | 단일제 | 8 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 8건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-iodixanol-1 -->

## 안전성 고려사항

허가사항의 경고 및 금기는 이번 데이터에 포함되어 있지 않으므로 허가사항을 참조하세요.

**약물 상호작용** (총 100건 조회, 주요 항목):
- **Major**: Metformin, Amphotericin B 계열(일반, 지질 복합체, 콜레스테릴 황산염, 리포좀), Mesalazine, Balsalazide, Olsalazine, Sulfasalazine, Vancomycin, Kanamycin, Neomycin, Streptomycin, Polymyxin B
- **Moderate**: Mannitol

## 결론 및 다음 단계

**결정: Hold**

**사유:**
골관절염을 직접 연구한 임상시험이 없고, 문헌은 모두 조영제를 영상 탐침으로 사용한 연구입니다. 따라서 TxGNN 점수가 높아도 치료 근거로 삼기 어렵습니다.

**진행하려면 필요한 것:**
- 골관절염에서 Iodixanol의 치료 효과를 검증하는 전임상 또는 임상 연구
- 작용 기전 데이터 확보
- 허가 적응증 본문과 경고·금기 정보 확보 (허가사항 첨부문서 확인)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Visipaque (iodixanol) prescribing information, GE Healthcare Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d964c13-88ad-43be-88d4-a3a7ea4d5b5e) |
| 2026-11-24 | 단일·복합 표기: “6건 모두 단일 성분 제제입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-25 | 허가 정보: “이 외에 수출용 이오레이270주(허가번호 201204545) 1건이 더 …” → 자료 기준으로 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 8건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

