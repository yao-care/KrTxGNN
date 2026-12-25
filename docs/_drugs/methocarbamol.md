---
layout: default
title: Methocarbamol
parent: 모델 예측만 (L5)
nav_order: 507
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Methocarbamol: 예측 신규 적응증 마미 증후군 (Cauda Equina Syndrome) (근거 수준 L5). 기존 적응증: 운동기 질환에 따른 통증을 수반하는 연축 : 요배통증, 경견완증후군, 변형성 척추증, 견관절주의염"
monitor_inn: "Methocarbamol"
predicted_indications: ["cauda equina syndrome", "irritable bowel syndrome", "panuveitis (disease)", "anaphylaxis", "iris disease", "uveitis", "ventricular tachycardia", "food-dependent exercise-induced anaphylaxis", "conjunctivitis", "obsolete bundle branch block"]
---

# Methocarbamol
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

## Methocarbamol: 근골격계 질환에서 마미 증후군으로
{: .text-alpha }

## 한 문장 요약

Methocarbamol은 중추 작용 골격근 이완제로, 한국에서 단일 성분제(정제 및 주사제)로 널리 시판되고 있습니다. TxGNN 모델은 **마미 증후군(cauda equina syndrome)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 지지하는 **임상시험은 0건, 직접 관련된 문헌도 0편**입니다. 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 운동기 질환에 따른 통증을 수반하는 연축 : 요배통증, 경견완증후군, 변형성 척추증, 견관절주의염 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201307106/EE)) |
| 예측 신규 적응증 | 마미 증후군 (Cauda Equina Syndrome) |
| TxGNN 예측 점수 | 0.9998 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 18건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Methocarbamol 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “인간에서 methocarbamol의 작용기전은 확립되지 않았으나, 전반적인 CNS 억제에 기인할 수 있다. 이 약물은 횡문근의 수축 기전, 운동 종판 또는 신경 섬유에 대해 직접적인 작용을 나타내지 않는다.” 영어 원문: "The mechanism of action of methocarbamol in humans has not been established, but may be due to general CNS depression. It has no direct action on the contractile mechanism of striated muscle, the motor end plate or the nerve fiber." ([DailyMed: Methocarbamol Tablets, Usp, 500 Mg (methocarbamol) prescribing information, Marlex Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d2e38ac9-1cf3-14ca-e053-2a95a90a8522), 버전 2026-11-06; 확인일 2026-11-19). Methocarbamol은 중추 작용 골격근 이완제로 알려져 있으나 정확한 기전은 충분히 규명되지 않았습니다. 근육 경련이나 요통과 관련된 증상 완화에는 쓰일 수 있습니다.

그러나 마미 증후군은 신경 압박으로 인한 응급 질환으로, 치료의 핵심은 수술적 감압입니다. Methocarbamol이 이 질환의 경과를 바꿀 수 있다고 볼 만한 근거는 없으며, 연관성은 모델 점수에 의존한 추정에 그칩니다.

참고로 점수 상위 10개 예측(과민성 장 증후군, 범포도막염, 아나필락시스, 포도막염 등)도 모두 L5 수준이며, 마미 증후군이 가장 높은 점수를 받았습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

마미 증후군에 대해 검색된 문헌이 없습니다. 참고로, 상위 예측 중 아나필락시스 항목에서 검색된 문헌 2편은 이번 예측(마미 증후군)과 직접 관련이 없어 표에 포함하지 않았습니다.

## 한국 시판 정보

주요 허가 5건입니다. 허가 적응증은 본문 대신 허가 문서 링크만 제공되어 요약할 수 없습니다.

<!-- review:begin kr-lic-20261105-methocarbamol-1 -->

> **검토 정정 (2026-11-05)**: 원래 문장: “총 20건이 모두 유효한 단일 성분 허가이며, 취소된 허가는 없습니다. 이 중 상당수는 수출용입니다.” 삭제: 허가가 취소되었거나 허가·시판되지 않는다고 했으나, 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-methocarbamol-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201307106 | 메노펜정(수출용) | 흰색의 장방형 필름코팅정제 | (주)마더스제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201307106/EE) | 유효 |
| 201604759 | 오토캄주(메토카르바몰) | 무색의 용액이 든 갈색 앰플 | (주)오스코리아제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201604759/EE) | 유효기간만료 |
| 199201853 | 비씨메토카르바몰주사 | 무색투명한 액체를 담은 갈색 앰플 주사제 | (주)비씨월드제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199201853/EE) | 유효 |
| 200302732 | 메다몰정250mg(메토카르바몰)(수출용) | 흰색의 원형정제 | (주)넥스팜코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200302732/EE) | 유효 |
| 199202181 | 토박신주사액(메토카르바몰) | 무색 투명한 액이 들어있는 갈색 앰플 | 위더스제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199202181/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-methocarbamol-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Methocarbamol의 자료에는 허가 20건이 있고, 그중 18건이 유효하며 2건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M050463]메토카르바몰 | 17 |
| 주성분 (MFDS 원문) | [M040353]아세트아미노펜\|[M050463]메토카르바몰 | 1 |
| 업체 | 명문제약(주) | 3 |
| 업체 | (주)넥스팜코리아 | 2 |
| 업체 | 한국유니온제약(주) | 2 |
| 업체 | (주)마더스제약 | 1 |
| 업체 | (주)비씨월드제약 | 1 |
| 업체 | 그 밖에 9종 | 9 |
| 제형 구성 | 단일제 | 17 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 18건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-methocarbamol-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건이 조회되었으며, 주요 항목은 다음과 같습니다.
  - **Major**: Morphine, Morphine(리포좀) — 중추신경 억제 가중 가능성에 유의해야 합니다.
  - **Moderate**: Dronabinol, Nabilone, Metoclopramide, Opium, Sibutramine
- **지식그래프 기반 금기 연관 질환**(허가 문구가 아닌 모델 지식그래프 기준): 간질, 신장 질환, 간 질환, 담낭 질환, 혈소판감소증, 소화성 궤양, 통풍, 약물 남용/의존, 혈우병, 빈혈, 위염, 라이증후군, 알츠하이머병, 폰 빌레브란트병 등. 참고용이며 허가사항 확인이 필요합니다.

허가사항의 경고 및 주의사항은 별도로 확인하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 점수는 매우 높지만(0.9998), 임상시험과 직접 관련 문헌이 전혀 없고 기전상 타당성도 약합니다. 마미 증후군은 수술적 감압이 필요한 질환이어서 재창출 후보로 진행할 근거가 부족합니다.

**진행하려면 필요한 것:**
- 허가 문서(MFDS)에서 허가 적응증, 경고, 금기 확인
- DrugBank 등에서 작용 기전(MOA) 데이터 확보
- 마미 증후군 관련 증상(근경련, 통증) 완화 목적의 사용에 대한 전임상·임상 근거 탐색
- 근거가 없다면 다른 상위 예측(예: 과민성 장 증후군)이나 증상 완화 목적의 보조 요법으로 방향 재검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-05 | 삭제: “총 20건이 모두 유효한 단일 성분 허가이며, 취소된 허가는 없습니다. 이 중 상당수는 수출용입니다” | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Methocarbamol Tablets, Usp, 500 Mg (methocarbamol) prescribing information, Marlex Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d2e38ac9-1cf3-14ca-e053-2a95a90a8522) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 18건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

