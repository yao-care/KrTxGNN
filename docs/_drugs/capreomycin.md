---
layout: default
title: Capreomycin
parent: 모델 예측만 (L5)
nav_order: 178
drugbank_id: DB00314
evidence_level: L5
indication_count: 9
monitor_inn: "Capreomycin"
predicted_indications: ["gout", "rheumatoid arthritis", "osteoarthritis", "sclerosing cholangitis", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "meningococcal infection", "pseudoachondroplasia", "acromesomelic dysplasia, Hunter-Thompson type"]
last_modified_at: 2026-11-24
description: "Capreomycin: 예측 신규 적응증 통풍 (gout) (근거 수준 L5). 기존 적응증: ○ 유효균종 결핵균 ○ 적응증 1차 선택약(이소니아지드, 리팜피신, 에탐부톨, 아미노살리실산 및…"
---

# Capreomycin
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

## Capreomycin: 고리형 펩타이드 항결핵 항생제 → 통풍 (gout)
{: .text-alpha }

## 한 문장 요약

Capreomycin은 다제내성 결핵 치료에 쓰이는 고리형 펩타이드 계열 주사용 항생제입니다.
TxGNN 모델은 **통풍(gout)**에 효과가 있을 수 있다고 예측했지만, 현재 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | ○ 유효균종 결핵균 ○ 적응증 1차 선택약(이소니아지드, 리팜피신, 에탐부톨, 아미노살리실산 및 스트렙토마이신)이 무효하거나 독성 혹 은 내성균의 출현으로 인해 사용할 수 없는 경우, 결핵균에 의한 폐감염에 다른 항결핵제와 병용투여 한다. ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201104025/EE)) |
| 예측 신규 적응증 | 통풍 (gout) |
| TxGNN 예측 점수 | 0.9991 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 허가되었으나 미시판 (수출용 허가만 유효: 1건 / 전체 1건) |
| 허가증 수 | 1건 (국내 0건 · 유효 0건 / 수출용 1건 · 유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Capreomycin의 작용 기전(비공식 번역): “70S 리보솜 억제제”. 영어 원문: "70S ribosome inhibitor" ([ChEMBL CHEMBL2218913 (capreomycin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2218913), CC BY-SA 3.0; 확인일 2026-12-01). Capreomycin은 세균의 단백질 합성을 억제하는 것으로 알려진 항생제이며, 다제내성 결핵 치료에 사용됩니다.

통풍은 요산 대사 이상과 이로 인한 염증성 관절염이 핵심입니다. 이번 자료에서는 capreomycin과 요산 대사 또는 통풍성 염증을 연결할 만한 기전을 찾을 수 없었습니다. 예측 점수가 높더라도 이는 모델의 계산 결과일 뿐, 생물학적 근거로 확인된 것은 아닙니다.

또한 신독성과 이독성이 알려진 주사제이므로, 만성이면서 생명을 위협하지 않는 질환인 통풍에는 위험 대비 이익이 불리할 것으로 보입니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201104025 | 카프레신주(카프레오마이신황산염)(수출용) | 백색-엷은 황백색의 분말이 들어있는 무색 바이알제 | 한국코러스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201104025/EE) | 유효 |

<!-- licenses:end -->

허가 건수와 상태는 빠른 개요와 위 표에 있습니다. 수출용 제품입니다.

<!-- review:begin kr-lic-20261124c-capreomycin-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “허가증은 1건이며 단일 성분 제제로 유효 상태입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-capreomycin-1 -->

<!-- review:begin kr-lf-20261225-capreomycin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Capreomycin의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M252471]카프레오마이신황산염 | 1 |
| 업체 | 한국코러스(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-capreomycin-1 -->

## 안전성 고려사항

**약물 상호작용**: 조회 결과 총 58건이 확인되었습니다. 이 중 주요 항목은 다음과 같습니다.
- **Major(중대)**: Kanamycin, Neomycin. 둘 다 아미노글리코시드 계열로, 신독성·이독성이 겹칠 수 있습니다.
- **Moderate(중등도)**: Amphotericin B 제제(일반, 지질복합체, 콜레스테릴황산염, 리포좀), 스테로이드(Hydrocortisone, Dexamethasone, Betamethasone, Triamcinolone, Beclomethasone), 프로톤펌프억제제(Omeprazole, Esomeprazole, Lansoprazole, Rabeprazole, Dexlansoprazole), 5-ASA 계열(Mesalazine, Balsalazide, Olsalazine), Exenatide

그 밖의 경고 및 금기는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
통풍에 대한 임상시험과 문헌이 전혀 없고, 기전상 연결고리도 확인되지 않아 근거는 모델 예측뿐입니다(L5). 신독성·이독성 우려가 있는 주사제라는 점도 불리합니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기) 확보 및 분석
- 작용 기전(MOA) 데이터 보완
- 통풍과의 생물학적 연관성을 보여 주는 전임상 또는 기전 연구
- 통풍 대상의 임상시험 또는 문헌 근거

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 단일·복합 표기: “허가증은 1건이며 단일 성분 제제로 유효 상태입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL2218913 (capreomycin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2218913) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

