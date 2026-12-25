---
layout: default
title: Cefmetazole Sodium
parent: 모델 예측만 (L5)
nav_order: 203
evidence_level: L5
indication_count: 9
drugbank_id: DB00274
monitor_inn: "Cefmetazole"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "Ureaplasma urethritis", "gonococcal urethritis", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy"]
last_modified_at: 2026-12-19
description: "Cefmetazole Sodium: 예측 신규 적응증 다클론성 과점도 증후군 (polyclonal hyperviscosity syndrome) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Cefmetazole Sodium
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

## Cefmetazole Sodium: 다클론성 과점도 증후군 (polyclonal hyperviscosity syndrome)
{: .text-alpha }

## 한 문장 요약

Cefmetazole Sodium은 세팜마이신계 항생제로, 세균 세포벽 합성을 억제하는 주사제입니다.
TxGNN 모델은 **다클론성 과점도 증후군(polyclonal hyperviscosity syndrome)**에 효과가 있을 수 있다고 예측하지만, 이를 지지하는 임상시험과 문헌은 **한 건도 없어** 근거는 모델 예측에 그칩니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201804110/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200404837/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201203746/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200901742/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200724/EE);  |
| 예측 신규 적응증 | 다클론성 과점도 증후군 (polyclonal hyperviscosity syndrome) |
| TxGNN 예측 점수 | 0.9950 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 12건 / 전체 16건) |
| 허가증 수 | 16건 (유효 12건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Cefmetazole Sodium의 작용 기전(비공식 번역): “세균 페니실린 결합 단백질 억제제”. 영어 원문: "Bacterial penicillin-binding protein inhibitor" ([ChEMBL CHEMBL1201118 (cefmetazole sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201118), CC BY-SA 3.0; 확인일 2026-12-19). 알려진 정보에 따르면 Cefmetazole은 세균 세포벽 합성을 억제하는 세팜마이신계 항생제입니다.

다클론성 과점도 증후군은 면역글로불린이 과도하게 늘어 혈액 점도가 높아지는 상태로, 감염이나 항균제 반응성과 관련된 과정이 아닙니다. 따라서 이 약의 기전과 이 질환 사이에서 타당한 생물학적 연결고리를 찾을 수 없습니다. 0.9950이라는 높은 점수는 근거 없이 모델 구조에서 나온 결과로 보이며, 해석에 주의가 필요합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198600078 | 세포타졸주1그람(세프메타졸나트륨) | 백색-엷은 황색의 분말 또는 덩어리가 충진된 바이알임. | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198600078/EE) | 유효 |
| 199100044 | 셉타신주1g(세프메타졸나트륨) | 흰색내지 담황색의 분말이든 무색 바이알 주사제이다. | 신풍제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199100044/EE) | 유효 |
| 199200932 | 삼천당세프메타졸주500mg(세프메타졸나트륨) | 흰색-엷은 노랑색의 분말 또는 덩어리가 충진된 바이알 | 삼천당제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199200932/EE) | 유효 |
| 200200724 | 영진세프메타졸주1그람(세프메타졸나트륨)(수출명:피레타졸정주용1그람,토키오졸정주용1그람) | 흰색 ~ 연한 노란색의 가루 또는 덩어리가 충진된 바이알 | 영진약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200724/EE) | 유효 |
| 200404837 | 메타키트주사(세프메타졸나트륨) | 흰색∼연한노란색 가루 또는 덩어리가 든 무색투명한 유리바이알과 용해액이… | (주)유케이케미팜 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200404837/EE) | 유효 |

위 표는 허가 16건 중 5건입니다.

<!-- licenses:end -->

위 표는 유효한 허가 중 일부이며, 전체 목록은 허가 데이터를 참조하세요.

<!-- review:begin kr-lf-20261225-cefmetazole_sodium-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Cefmetazole Sodium의 자료에는 허가 16건이 있고, 그중 12건이 유효하며 4건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M020227]세프메타졸나트륨 | 12 |
| 업체 | 한국코러스(주) | 4 |
| 업체 | 경동제약(주) | 3 |
| 업체 | (주)유케이케미팜 | 1 |
| 업체 | 영진약품(주) | 1 |
| 업체 | 삼천당제약(주) | 1 |
| 업체 | 그 밖에 2종 | 2 |
| 제형 구성 | 단일제 | 12 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 12건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-cefmetazole_sodium-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 이 예측을 뒷받침하는 임상시험이나 문헌이 없고, 기전상 연결고리도 확인되지 않습니다. 근거 수준은 L5입니다.

**진행하려면 필요한 것:**
- 허가사항(첨부문서)의 적응증, 경고, 금기 정보 확보
- 약물 작용 기전(MOA) 데이터 확보
- 이 질환에 대한 전임상 또는 임상 근거 확인 (현재는 없음)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1201118 (cefmetazole sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201118) |
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1201118 (cefmetazole sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201118) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 12건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

