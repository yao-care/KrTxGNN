---
layout: default
title: Carbimazole
parent: 모델 예측만 (L5)
nav_order: 182
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Carbimazole: 예측 신규 적응증 갑상선호르몬 수용체 β 변이에 의한 갑상선호르몬 저항성 (근거 수준 L5). 기존 적응증: 갑상샘 기능 감소를 필요로 하는 다음의 상태: 1. 갑상샘 기능 항진증 2. 갑상샘 기능 항진증에서의…"
monitor_inn: "CARBIMAZOLE"
predicted_indications: ["resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "hyperthyroxinemia"]
---

# Carbimazole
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

## Carbimazole: 갑상선호르몬 수용체 β 변이에 의한 갑상선호르몬 저항성
{: .text-alpha }

## 한 문장 요약

Carbimazole은 메티마졸(methimazole)의 전구약물로, 한국에서 항갑상선제로 허가·시판되고 있습니다. TxGNN 모델은 **갑상선호르몬 수용체 베타 변이에 의한 갑상선호르몬 불응증**에 효과가 있을 수 있다고 예측했지만, 이를 지지하는 임상시험은 없고 문헌도 **1편(증례 논의)**뿐입니다. 기전상 오히려 부적절할 가능성이 높아, 이 예측은 모델 예측 수준(L5)에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 갑상샘 기능 감소를 필요로 하는 다음의 상태: 1. 갑상샘 기능 항진증 2. 갑상샘 기능 항진증에서의 갑상샘 절제술 전처치 3. 방사성 요오드 요법의 전처치 및 병용요법 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200401519/EE)) |
| 예측 신규 적응증 | 갑상선호르몬 수용체 베타 변이에 의한 갑상선호르몬 불응증 (Resistance to thyroid hormone, RTH-beta) |
| TxGNN 예측 점수 | 0.9971 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 4건 / 전체 4건) |
| 허가증 수 | 4건 (유효 4건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Carbimazole의 작용 기전(비공식 번역): “갑상선 과산화효소 억제제”. 영어 원문: "Thyroid peroxidase inhibitor" ([ChEMBL CHEMBL508102 (carbimazole): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL508102), CC BY-SA 3.0; 확인일 2026-11-19). 알려진 정보에 따르면 Carbimazole은 메티마졸의 전구약물로, 갑상선 과산화효소(thyroid peroxidase)를 억제하여 갑상선호르몬 합성을 줄입니다. 따라서 호르몬 과잉 상태인 갑상선기능항진증에서 효능이 기대됩니다.

갑상선호르몬 불응증(RTH-beta)은 TR-beta 변이 때문에 조직이 갑상선호르몬에 잘 반응하지 않아 TSH와 T3/T4가 모두 높아지는 질환입니다. 호르몬 합성을 억제하면 이론상 T4 수치는 낮아질 수 있습니다.

그러나 이 경우 TSH가 더 상승해 갑상선종이 커질 수 있고, 이미 호르몬에 불응하는 조직에서 기능저하증이 생길 위험이 있습니다. 높은 TxGNN 점수는 치료적 타당성보다는 두 질환이 공유하는 고타이록신혈증 표현형을 반영했을 가능성이 큽니다. 일반적인 진료에서도 RTH에는 항갑상선제 사용을 권장하지 않습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [24165508](https://pubmed.ncbi.nlm.nih.gov/24165508/) | 2013 | 증례 논의/리뷰 | BMJ Case Reports | 10년간 갑상선기능항진증으로 진단되어 carbimazole을 간헐적으로 투여받았으나, 유리 T4 상승과 TSH 비억제가 지속된 환자. 이런 소견에서의 감별진단을 다룸 (치료 효과를 입증한 연구가 아님) |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200401519 | 카멘정5밀리그람(카르비마졸) | 흰색의 장방형 필름코팅정 | (주)다림바이오텍 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200401519/EE) | 유효 |
| 200501363 | 카멘정20밀리그람(카르비마졸)(수출용) | 분홍색의 장방형 필름코팅정 | (주)다림바이오텍 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200501363/EE) | 유효 |
| 200401526 | 카멘정10밀리그람(카르비마졸) | 황색의 장방형 필름코팅정 | (주)다림바이오텍 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200401526/EE) | 유효 |
| 200004631 | 카르메졸정5밀리그람(카르비마졸)(수출용)(수출명:카르빔정) | 흰색원형 정제 | 유니메드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200004631/EE) | 유효 |

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

참고로 문헌에서는 임신 중 carbimazole 노출 후 후비공 폐쇄증 등 태아 기형 가능성이 보고되었습니다(PMID 12124735). 이는 다른 예측 적응증(신생아 갑상선중독증)에 관한 근거에서 나온 것입니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
이 예측을 지지하는 임상시험은 없고, 문헌도 치료 효과를 입증하지 않는 증례 논의 1편뿐입니다. 기전상 TSH 상승, 갑상선종 악화, 조직 수준의 기능저하 위험이 있어 오히려 부적절할 가능성이 높습니다.

**진행하려면 필요한 것:**
- RTH-beta 환자에서 항갑상선제의 효과와 안전성을 평가한 임상 또는 관찰 연구
- 허가 문서(MFDS 허가사항)에서 경고·금기 정보 확보
- 상세한 약물 작용 기전(MOA) 데이터

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL508102 (carbimazole): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL508102) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

