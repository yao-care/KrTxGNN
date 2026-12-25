---
layout: default
title: Warfarin Sodium
parent: 모델 예측만 (L5)
nav_order: 977
evidence_level: L5
indication_count: 7
drugbank_id: DB00682
monitor_inn: "Warfarin"
predicted_indications: ["heparin cofactor 2 deficiency", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2", "thrombophilia", "rheumatoid arthritis", "breast fibrocystic disease", "benign mammary dysplasia"]
last_modified_at: 2026-12-19
description: "Warfarin Sodium: 예측 신규 적응증 Heparin cofactor 2 deficiency (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Warfarin Sodium
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **7** 건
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

## Warfarin Sodium: Heparin cofactor 2 deficiency
{: .text-alpha }

## 한 문장 요약

Warfarin Sodium은 비타민 K 의존성 응고인자(II, VII, IX, X)와 단백질 C·S의 합성을 억제하는 항응고제입니다.
TxGNN 모델은 **헤파린 보조인자 2 결핍증(heparin cofactor 2 deficiency)**에 효과가 있을 수 있다고 예측하며, 이를 직접 뒷받침하는 임상시험은 없고 **증례 보고 3편**만 확인됩니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198601052/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200502107/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200600456/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201905321/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198601051/EE) |
| 예측 신규 적응증 | Heparin cofactor 2 deficiency |
| TxGNN 예측 점수 | 0.9987 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 5건 / 전체 6건) |
| 허가증 수 | 6건 (유효 5건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되어 있지 않습니다. 알려진 정보에 따르면 warfarin은 비타민 K 의존성 응고인자와 단백질 C·S를 억제해 트롬빈 생성을 줄이는 항응고제입니다.

헤파린 보조인자 2 결핍증은 트롬빈 억제 기능이 약해지는 유전성 혈전성향증입니다. 따라서 트롬빈 생성을 낮추는 warfarin이 기전상 적용될 가능성은 있습니다.

다만 제시된 근거는 결핍 환자에서 혈전증이 발생한 증례 보고뿐입니다. warfarin의 효능을 통제된 방식으로 확인한 자료는 없습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [2033902](https://pubmed.ncbi.nlm.nih.gov/2033902/) | 1991 | 증례 보고 | Nihon Kyobu Shikkan Gakkai zasshi | 선천성 항트롬빈 II 결핍 환자에서 반복 혈전증과 폐경색이 발생했으며, warfarin을 7년간 투여한 뒤 헤파린으로 전환함 |
| [2214444](https://pubmed.ncbi.nlm.nih.gov/2214444/) | 1990 | 증례 보고 | Kyobu geka | 가족성 헤파린 보조인자 II 결핍 14세 환자에서 우심실 혈전이 발생해 수술로 제거함 |
| [11570053](https://pubmed.ncbi.nlm.nih.gov/11570053/) | 2001 | 증례 보고(가족 연구) | Journal of UOEH | 다발성 혈전증 가계에서 한 환자가 warfarin 시작 후에도 7세에 반대쪽 다리 심부정맥혈전증이 재발함 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198601051 | 대화와르파린나트륨정5밀리그람(수출명:COUFARIN) | (내수용) 분홍색의 원형정제 (수출용) 분홍색의 원형정제 | 대화제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198601051/EE) | 유효 |
| 198601052 | 대화와르파린나트륨정2밀리그램 | 백색의 원형정제 | 대화제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198601052/EE) | 유효 |
| 200502107 | 쿠파린정5밀리그램(와파린나트륨) | 연한분홍색의 원형 정제 | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200502107/EE) | 유효 |
| 200600456 | 쿠파린정2밀리그램(와파린나트륨) | 백색의 원형 정제 | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200600456/EE) | 유효 |
| 201905321 | 뉴파린정(와파린나트륨)(수출용) | 연한 분홍색의 원형 정제 | (주)아이월드제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201905321/EE) | 유효 |

위 표는 허가 6건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-warfarin_sodium-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Warfarin Sodium의 자료에는 허가 6건이 있고, 그중 5건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M081434]와파린나트륨 | 3 |
| 주성분 (MFDS 원문) | [M103721]와르파린나트륨 | 2 |
| 업체 | 대화제약(주) | 2 |
| 업체 | 하나제약(주) | 2 |
| 업체 | (주)아이월드제약 | 1 |
| 제형 구성 | 단일제 | 5 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 5건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-warfarin_sodium-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
이 질환에 대한 근거는 증례 보고 3편뿐이며, 그중 한 건에서는 warfarin 투여 중에도 혈전이 재발했습니다. 통제된 임상시험이나 비교 자료가 없어 효능과 안전성을 판단하기 어렵습니다.

**진행하려면 필요한 것:**
- 헤파린 보조인자 2 결핍증 환자를 대상으로 한 코호트 연구 또는 임상시험 자료
- 허가사항의 경고·금기 정보 확보 (출혈 위험, INR 모니터링 계획 포함)
- 상세한 작용 기전(MOA) 데이터 확보
- 이 질환에서 warfarin과 다른 항응고제(헤파린, 직접 경구 항응고제)를 비교하는 자료

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 5건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

