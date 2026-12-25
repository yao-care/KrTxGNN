---
layout: default
title: Alitretinoin
parent: 모델 예측만 (L5)
nav_order: 40
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Alitretinoin: 예측 신규 적응증 무월경 (Amenorrhea) (근거 수준 L5). 기존 적응증: 최소 4주간의 강력한 국소 스테로이드 치료에도 반응하지 않는 성인의 만성 중증…"
monitor_inn: "Alitretinoin"
predicted_indications: ["amenorrhea (disease)", "acne (disease)", "atypical coarctation of aorta", "pregnancy associated osteoporosis", "aortic malformation", "postmenopausal osteoporosis", "autosomal dominant neovascular inflammatory vitreoretinopathy", "breast fibrocystic disease", "benign mammary dysplasia", "Worth syndrome"]
---

# Alitretinoin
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

## Alitretinoin: 무월경 (Amenorrhea)
{: .text-alpha }

## 한 문장 요약

Alitretinoin은 레티노이드 계열 약물로, 한국에서는 연질캡슐 제형으로 허가되어 시판 중이며 해외에서는 중증 만성 수부 습진 치료에 사용됩니다.
TxGNN 모델은 **무월경(Amenorrhea)**에 효과가 있을 수 있다고 예측하지만, 현재 이 예측을 지지하는 **임상시험은 0건**, **문헌도 0편**입니다.
따라서 이 예측은 모델 계산 결과일 뿐 실제 근거는 없는 상태입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 최소 4주간의 강력한 국소 스테로이드 치료에도 반응하지 않는 성인의 만성 중증 손습진(PGA(physician'sglobal assessment)따라 평가) ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201906967/EE)) |
| 예측 신규 적응증 | 무월경 (Amenorrhea) |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 18건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Alitretinoin 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “알리트레티노인(9-시스-레티노산)은 자연적으로 존재하는 내인성 레티노이드로서, 알려진 모든 세포 내 레티노이드 수용체 아형(RARα, RARβ, RARγ, RXRα, RXRβ 및 RXRγ)에 결합하여 이를 활성화한다. 일단 활성화되면 이 수용체들은 정상 세포와 종양 세포 모두에서 세포 분화 및 증식 과정을 조절하는 유전자의 발현을 조절하는 전사인자로 기능한다.” 영어 원문: "Alitretinoin (9-cis-retinoic acid) is a naturally occurring endogenous retinoid that binds to and activates all known intracellular retinoid receptor subtypes (RARα, RARβ, RARγ, RXRα, RXRβ and RXRγ). Once activated these receptors function as transcription factors that regulate the expression of genes that control the process of cellular differentiation and proliferation in both normal and neoplastic cells." ([DailyMed: Panretin (alitretinoin) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49c16717-7d86-4257-80c9-baa1417e5555), 버전 2025-11-25; 확인일 2026-11-19). 다만 약리 정보상 alitretinoin(9-cis-레티노산)은 레티노산 수용체(RARα, RARβ, RARγ)와 레티노이드 X 수용체(RXRα, RXRγ)에 작용하는 리간드입니다.

이론적으로는 RAR/RXR 신호가 생식 조직에도 관여하므로 간접적 연관을 가정해 볼 수 있습니다. 그러나 이는 추측일 뿐 이번 자료에서는 이를 뒷받침하는 임상시험이나 문헌이 확인되지 않았습니다. 또한 레티노이드는 기형 유발성이 있어 가임기 환자에게 중대한 안전성 문제가 됩니다.

<!-- review:begin kr-lic-20261105-alitretinoin-1 -->

> **검토 정정 (2026-11-05)**: 원래 문장: “전체 20건이 모두 단일 성분 제제이며 유효한 상태입니다(취소 0건).” 삭제: 허가가 취소되었거나 허가·시판되지 않는다고 했으나, 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-alitretinoin-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201906967 | 알리덤연질캡슐10밀리그램(알리트레티노인) | 황색 내지 황녹색의 균일한 액이 들어있는 암갈색의 타원형 연질캡슐 | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201906967/EE) | 유효 |
| 201906880 | 유니톡연질캡슐30밀리그램(알리트레티노인) | 황색 내지 황녹색의 균일한 액이 들어있는 적갈색의 타원형 연질캡슐 | 한국유니온제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201906880/EE) | 취하 |
| 201906969 | 알티톡연질캡슐30밀리그램(알리트레티노인) | 황색 내지 황녹색의 균일한 액이 들어있는적갈색의 타원형 연질캡슐 | (주)메디카코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201906969/EE) | 유효 |
| 201906396 | 팜톡연질캡슐30밀리그램(알리트레티노인) | 황색 내지 황녹색의 균일한 액이 들어있는 적갈색의 타원형 연질캡슐 | (주)동구바이오제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201906396/EE) | 유효 |
| 201306906 | 알리톡연질캡슐10밀리그램(알리트레티노인) | 갈색의 타원형 연질캡슐 | (주)글락소스미스클라인 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201306906/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-alitretinoin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Alitretinoin의 자료에는 허가 20건이 있고, 그중 18건이 유효하며 2건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M256772]알리트레티노인 | 18 |
| 업체 | 하나제약(주) | 2 |
| 업체 | (주)메디카코리아 | 2 |
| 업체 | (주)동구바이오제약 | 2 |
| 업체 | 한국휴텍스제약(주) | 2 |
| 업체 | (주)대웅제약 | 2 |
| 업체 | 그 밖에 4종 | 8 |
| 제형 구성 | 단일제 | 18 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 18건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-alitretinoin-1 -->

## 안전성 고려사항

- **약물 상호작용**: 약리학 데이터상 RARα/β/γ, RXRα/β/γ 및 VKORC1(비타민 K 에폭시드 환원효소 복합체 서브유닛 1)과의 상호작용이 확인되었습니다. VKORC1은 와파린 등 항응고제의 표적이므로 병용 시 주의가 필요할 수 있습니다.
- **지식그래프상 금기 질환**: 균상식육종 및 변이형, 원발성 피부 T세포 림프종, 모낭친화성 균상식육종, 국소 파제트양 세망증, 육아종성 이완 피부병이 금기로 연결되어 있습니다. 이는 허가사항 문구가 아니라 지식그래프 기반 정보입니다.
- **기형 유발성**: 레티노이드 계열의 기형 유발 위험은 가임기 여성에게 특히 중요한 고려사항입니다.

그 외 상세 경고 및 금기는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
무월경에 대한 임상시험과 문헌이 전혀 없어 근거 수준이 L5(모델 예측만 존재)입니다. 기전 연결도 추측 수준이며, 가임기 환자 대상 기형 유발 위험이 커서 현 단계에서는 진행을 권고하지 않습니다.

**진행하려면 필요한 것:**
- 식약처 허가사항(적응증, 경고, 금기)의 확보 및 분석
- 상세한 약물 작용 기전(MOA) 데이터 확보
- 무월경에 대한 전임상 또는 임상 근거 확인
- 임신 예방 프로그램 등 기형 유발성에 대한 안전 관리 방안 수립

**참고:** 같은 약물의 다른 예측 중 여드름(acne)은 문헌 2편(리뷰)이 있어 근거 수준 L4이며 "연구 과제(Research Question)"로 분류됩니다. 다만 이는 레티노이드 계열 일반 근거로, alitretinoin 자체에 대한 시험은 없습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-05 | 삭제: “전체 20건이 모두 단일 성분 제제이며 유효한 상태입니다(취소 0건)” | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Panretin (alitretinoin) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49c16717-7d86-4257-80c9-baa1417e5555) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 18건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

