---
layout: default
title: Ioversol
parent: 모델 예측만 (L5)
nav_order: 433
evidence_level: L5
indication_count: 9
monitor_inn: "Ioversol"
predicted_indications: ["osteoarthritis", "rheumatoid arthritis", "brachyolmia", "hemoglobinopathy", "brachyolmia-amelogenesis imperfecta syndrome", "acromesomelic dysplasia, Hunter-Thompson type", "myosclerosis", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "alopecia"]
last_modified_at: 2026-11-24
description: "Ioversol: 예측 신규 적응증 골관절염 (근거 수준 L5). 기존 적응증: 성인 : 뇌동맥조영, 말초동맥조영, 내장ㆍ신장동맥 및 대동맥조영, 관상동맥조영 및 좌심실조영, CT…"
---

# Ioversol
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

## Ioversol: 기존 허가 적응증 정보 미확인에서 골관절염으로
{: .text-alpha }

## 한 문장 요약

Ioversol은 요오드 기반의 수용성 조영제입니다. 한국에는 허가증이 있으나(허가 건수와 상태는 빠른 개요 참조), 이 보고서용으로 수집된 데이터에는 허가 적응증 본문이 없고 허가 문서 링크만 있습니다.
TxGNN 모델은 **골관절염(osteoarthritis)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 연구한 임상시험은 없습니다. 연결된 문헌 1편도 Ioversol이 아닌 다른 요오드화 유성 색전제를 사용한 연구입니다. 따라서 근거는 **모델 예측 수준(L5)**입니다.

<!-- review:begin kr-lic-20261124c-ioversol-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “한국에는 단일 성분 허가증 7건이 있으나, 이 보고서용으로 수집된 데이터에는 허가 적응증 본문이 없고 허가 문서 링크만 있습니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-ioversol-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 성인 : 뇌동맥조영, 말초동맥조영, 내장ㆍ신장동맥 및 대동맥조영, 관상동맥조영 및 좌심실조영, CT 조영증강 (두부, 체부), 정맥요로조영(IVP) 소아 (1세 이상) : 심혈관조영술, CT 조영 증강 (두부, 체부), 정맥요로조영(IVP) ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200109916/EE)) |
| 예측 신규 적응증 | 골관절염 |
| TxGNN 예측 점수 | 0.9963 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 7건 / 전체 8건) |
| 허가증 수 | 8건 (유효 7건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Ioversol 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “이오버솔을 혈관 내 주사하면 조영제가 흐르는 경로에 있는 혈관이 조영되어, 유의한 혈액희석이 일어날 때까지 내부 구조를 방사선학적으로 시각화할 수 있다. 이오버솔은 신속 정맥 주사 후 30~60초 이내에 신실질에서 시각화될 수 있다.” 영어 원문: "Intravascular injection of ioversol opacifies those vessels in the path of the flow of the contrast medium, permitting radiographic visualization of the internal structures until significant hemodilution occurs. Ioversol may be visualized in the renal parenchyma within 30 to 60 seconds following rapid intravenous injection." ([DailyMed: Optiray 320 (ioversol) prescribing information, Liebel-Flarsheim Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6cb6ca5f-b249-49b0-a9eb-8aa583da7c74), 버전 2025-12-29; 확인일 2026-11-19). Ioversol은 요오드화 수용성 조영제로, 영상 진단에 쓰이는 약물이며 관절염에 대한 약리학적 항염증 또는 관절 보호 기전은 알려져 있지 않습니다.

연결된 문헌(PMID 38102013, LipioJoint-1)은 무릎 골관절염에서 요오드화 유성 에멀전(Lipiodol 계열)을 이용한 무릎동맥 색전술을 평가했습니다. 치료 효과는 동맥 색전 자체에서 나온 것이며 Ioversol에서 나온 것이 아닙니다. 따라서 두 약물의 연관성은 시술 중 영상 또는 조영제 사용이라는 간접적 수준에 그칩니다.

즉, 높은 TxGNN 점수(0.9963)는 TxGNN 모델(딥러닝)에서 나온 값이며, 모델이 관련 질환 간에 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아니고, 약리학적 근거로 뒷받침되지 않습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [38102013](https://pubmed.ncbi.nlm.nih.gov/38102013/) | 2024 | 임상시험 (단일군, 색전술) | Diagnostic and Interventional Imaging | 무릎 골관절염에서 요오드화 유성 에멀전을 이용한 일시적 무릎동맥 색전술의 안전성과 효능 평가. Ioversol을 평가한 연구가 아님 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200109916 | 옵티레이320울트라젝트주사(이오버솔) | 무색 내지 연한 노란색의 액이 무색투명한 플라스틱 시린지에 든 주사제로… | 이미징솔루션코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200109916/EE) | 유효 |
| 200109917 | 옵티레이320주사(이오버솔) | 무색 내지 연한 노란색의 액이 무색투명한 바이알 또는 병에 든 주사제로… | 이미징솔루션코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200109917/EE) | 유효 |
| 200109921 | 옵티레이350주사(이오버솔) | 무색 내지 연한 노란색의 액이 무색투명한 바이알 또는 병에 든 주사제로… | 이미징솔루션코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200109921/EE) | 유효 |
| 201600304 | 이오솔주350(이오버솔)(수출용) | 무색-엷은 노란색 액이 든 무색 투명한 바이알 주사제 | (주)오스코리아제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201600304/EE) | 유효 |
| 201600303 | 이오솔주320(이오버솔)(수출용) | 무색-엷은 노란색 액이 든 무색 투명한 바이알 주사제 | (주)오스코리아제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201600303/EE) | 유효 |

위 표는 허가 8건 중 5건입니다.

<!-- licenses:end -->

위에는 허가 일부만 나열했습니다. 표에 없는 허가 중 레이버솔주350(201400649)과 레이버솔주320(201400648)은 수출용 제품이고, 옵티슈어320주(201309137)는 취하된 허가입니다. 허가 건수와 상태는 빠른 개요에 있습니다.

<!-- review:begin kr-lic-20261124b-ioversol-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “허가증은 총 7건이며, 위에는 5건만 나열했습니다. 나머지 2건은 수출용 제품인 레이버솔주350(201400649)과 레이버솔주320(201400648)입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 허가 건수가 자료와 맞지 않아, 건수를 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124b-ioversol-1 -->

<!-- review:begin kr-lf-20261225-ioversol-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Ioversol의 자료에는 허가 8건이 있고, 그중 7건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M088691]이오버솔 | 7 |
| 업체 | 이미징솔루션코리아(주) | 3 |
| 업체 | (주)오스코리아제약 | 2 |
| 업체 | 일성아이에스(주) | 2 |
| 제형 구성 | 단일제 | 7 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 7건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-ioversol-1 -->

## 안전성 고려사항

- **약물 상호작용**: 상호작용 100건이 조회되었으며, 이 중 주요 항목은 다음과 같습니다.
  - 중대(Major): Metformin, Amphotericin B 제제(일반, 지질복합체, 콜레스테릴황산염, 리포좀), Mesalazine, Balsalazide, Olsalazine, Sulfasalazine, Vancomycin, Kanamycin, Neomycin, Streptomycin, Polymyxin B
  - 중등도(Moderate): Mannitol
- 이 밖의 안전성 정보는 허가사항을 참조하세요.
- 겸상적혈구병 등 일부 질환에서는 조영제의 고삼투압 효과로 인한 안전성 우려가 있을 수 있습니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
골관절염을 직접 연구한 Ioversol 임상시험이 없고, 유일한 문헌도 다른 요오드화 색전제를 사용한 시술 연구입니다. Ioversol에는 항관절염 기전이 알려져 있지 않으므로 TxGNN의 높은 점수만으로는 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- 한국 허가 문서에서 적응증, 경고, 금기 정보 확보 (현재 안전성 심사 진행의 차단 요인)
- DrugBank 등에서 작용 기전 데이터 확보
- Ioversol 자체를 골관절염에 적용한 전임상 또는 임상 근거 확인
- 한국 시판 상태(취소 여부) 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Optiray 320 (ioversol) prescribing information, Liebel-Flarsheim Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6cb6ca5f-b249-49b0-a9eb-8aa583da7c74) |
| 2026-11-24 | 허가 건수: “허가증은 총 7건이며, 위에는 5건만 나열했습니다. 나머지 2건은 수출용 제품인 레이버…” → 자료 기준으로 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-24 | 단일·복합 표기: “한국에는 단일 성분 허가증 7건이 있으나, 이 보고서용으로 수집된 데이터…” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 7건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

