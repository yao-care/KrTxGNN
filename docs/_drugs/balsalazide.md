---
layout: default
title: Balsalazide
parent: 모델 예측만 (L5)
nav_order: 123
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Balsalazide: 예측 신규 적응증 통풍 (Gout) (근거 수준 L5). 기존 적응증: 경증~중등증의 활동기 궤양성대장염의 치료 및 관해의 유지"
monitor_inn: "balsalazide"
predicted_indications: ["gout", "congenital hypotrichosis with juvenile macular dystrophy", "ankylosing spondylitis", "rheumatoid arthritis", "rheumatoid vasculitis", "hypermobility of coccyx", "inflammatory spondylopathy", "Kummell disease", "polyarticular juvenile rheumatoid arthritis", "anus disease"]
---

# Balsalazide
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

## Balsalazide: 궤양성 대장염에서 통풍으로
{: .text-alpha }

## 한 문장 요약

Balsalazide는 대장 내 세균에 의해 메살라민(5-ASA)으로 전환되는 프로드럭입니다(한국의 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). TxGNN 모델은 **통풍(gout)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다. 모델 예측만 있는 단계(L5)입니다.

<!-- review:begin kr-lic-20261201s-balsalazide-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Balsalazide는 대장 내 세균에 의해 메살라민(5-ASA)으로 전환되는 프로드럭으로, 한국에서 허가를 받아 시판 중입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-balsalazide-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 경증~중등증의 활동기 궤양성대장염의 치료 및 관해의 유지 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200500130/EE)) |
| 예측 신규 적응증 | 통풍 (Gout) |
| TxGNN 예측 점수 | 0.9975 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Balsalazide 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “발살라지드 이나트륨은 손상되지 않은 상태로 결장에 전달되며, 결장에서 세균의 아조 환원에 의해 절단되어 분자 중 치료적 활성 부분인 메살라민과 4-아미노벤조일-β-알라닌 운반체 부분을 등몰량으로 방출한다. 발살라지드 이나트륨이 절단될 때 방출되는 운반체 부분은 극히 소량만 흡수되며 대체로 불활성이다.” 영어 원문: "Balsalazide disodium is delivered intact to the colon where it is cleaved by bacterial azoreduction to release equimolar quantities of mesalamine, which is the therapeutically active portion of the molecule, and the 4-aminobenzoyl-β-alanine carrier moiety. The carrier moiety released when balsalazide disodium is cleaved is only minimally absorbed and is largely inert." ([DailyMed: balsalazide disodium prescribing information, Zydus Pharmaceuticals (USA) Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0ed73067-e2ca-4184-a93a-5a2141bb4898), 버전 2026-11-03; 확인일 2026-11-19). 다만 Balsalazide는 대장 세균의 azoreductase에 의해 메살라민(5-ASA)과 비활성 운반체로 분해되는 프로드럭으로 알려져 있습니다. 메살라민은 COX/리폭시게나제 경로 억제, NF-κB 조절, 활성 라디칼 제거 등의 항염증 작용을 가집니다. 이론적으로는 통풍 발작의 염증 반응과 연결될 수 있습니다.

그러나 이 연결고리는 **추측 수준**입니다. 이 약은 주로 대장에서 국소적으로 작용하고 전신 노출이 낮습니다. 요산 저하 작용이나 NLRP3 인플라마좀 관련 기전도 확립되어 있지 않습니다. 따라서 이 예측은 TxGNN 모델의 결과에만 근거합니다.

참고로 TxGNN 상위 10개 예측은 통풍, 선천성 모발감소증 동반 연소성 황반이영양증, 강직성 척추염, 류마티스 관절염, 류마티스 혈관염, 미골 과운동성, 염증성 척추병증, Kummell병, 다관절형 소아 류마티스 관절염, 항문 질환입니다. 모두 근거 수준은 L5이며 권장 결정은 Hold입니다. 이 점수는 TxGNN 모델(딥러닝)에서 나온 것으로, 모델이 학습한 관련 질환 간 유사성을 반영할 수 있으며 생물학적 근거는 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200500130 | 콜라잘캡슐(발살라지드이나트륨이수화물) | 황색 내지 옅은 주황색의 분말이 들어있는 상하부 미황색의 경질캡슐제 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200500130/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-balsalazide-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Balsalazide의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M102338]발살라지드이나트륨이수화물 | 1 |
| 업체 | (주)종근당 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-balsalazide-1 -->

## 안전성 고려사항

- **지식그래프 기반 금기 질환**: 신장 질환(kidney disease), 요관 농증(pyoureter), 유문 협착증(pyloric stenosis). 이는 허가 문서가 아닌 지식그래프 정보이므로 허가사항에서 확인이 필요합니다.
- **약물 상호작용**: 총 196건이 확인되었습니다. 주요 항목은 다음과 같습니다.
  - **주의 필요(Major)**: 정맥용 인간 면역글로불린 G
  - **중등도(Moderate)**: 아자티오프린, NSAID(이부프로펜, 케토롤락, 셀레콕시브), 아시클로버, 포스카르넷, 독시사이클린, 아미노글리코사이드(아미카신), 암포테리신 B 제제, 아목시실린, 암피실린, 아지트로마이신, 바시트라신, 포스포마이신, 질산갈륨, 아세토헥사미드

통풍 치료에 흔히 쓰이는 NSAID와의 상호작용이 보고되어 있으므로, 신기능 관련 위험을 포함해 병용 시 주의가 필요합니다.

안전성 관련 그 밖의 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
통풍에 대한 임상시험과 문헌이 모두 없고, 근거는 TxGNN 예측 점수뿐입니다. 전신 노출이 낮은 국소 작용 약물이라는 점도 통풍에 대한 기전적 타당성을 약화시킵니다. 허가사항의 경고·금기 정보도 확인되지 않아 안전성 평가를 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 허가사항(MFDS 첨부문서)의 경고·금기·적응증 정보 확인
- 상세한 작용 기전(MOA) 데이터 확보 (DrugBank 등)
- 통풍 관련 전임상 연구 또는 문헌 검토를 통한 기전적 근거 확인
- 상대적으로 기전적 개연성이 있는 후보(강직성 척추염 등 장-관절 축 질환)를 우선 검토하되, 설파피리딘 성분이 없다는 한계를 고려
- 신장 질환 환자와 NSAID 병용 시의 안전성 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: balsalazide disodium prescribing information, Zydus Pharmaceuticals (USA) Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0ed73067-e2ca-4184-a93a-5a2141bb4898) |
| 2026-12-01 | „허가를 받아 시판 중“ → 표 안내 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

