---
layout: default
title: Sarpogrelate Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 852
evidence_level: L5
indication_count: 3
drugbank_id: DB12163
monitor_inn: "Sarpogrelate"
predicted_indications: ["migraine disorder", "dysthymic disorder", "migraine with brainstem aura"]
last_modified_at: 2026-12-19
description: "Sarpogrelate Hydrochloride: 예측 신규 적응증 편두통 (migraine disorder) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Sarpogrelate Hydrochloride
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **3** 건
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

## Sarpogrelate Hydrochloride: 편두통 (migraine disorder)
{: .text-alpha }

## 한 문장 요약

Sarpogrelate Hydrochloride는 선택적 5-HT2A 수용체 길항제 계열의 약물입니다.
TxGNN 모델은 **편두통(migraine disorder)**에 효과가 있을 수 있다고 예측하지만, 현재 이 예측을 직접 뒷받침하는 **임상시험과 문헌은 없습니다**.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201903593/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202003458/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201903477/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202001519/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201708370/EE);  |
| 예측 신규 적응증 | 편두통 (migraine disorder) |
| TxGNN 예측 점수 | 0.9936 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 |
| 허가증 수 | 20건 이상 (목록이 일부만 제시되었을 수 있음) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

이 보고서를 위해 정리된 데이터에는 상세한 작용 기전 정보가 없습니다. 다만 Sarpogrelate는 알려진 약리학상 선택적 5-HT2A 수용체 길항제입니다. 세로토닌 신호전달(5-HT2A/2B/2C 수용체 포함)은 두개강 혈관의 수축·이완과 혈소판의 세로토닌 방출을 통해 편두통의 병태생리에 관여하는 것으로 알려져 있어, 기전상 그럴듯한 근거가 있습니다.

과거 methysergide, pizotifen 같은 5-HT2 길항제가 편두통 예방 목적으로 사용된 적이 있어 간접적인 개연성은 있습니다. 그러나 이는 Sarpogrelate 자체에 대한 직접 근거가 아니며, TxGNN 점수가 매우 높더라도 모델 기반 예측일 뿐입니다.

## 한국 시판 정보

국내에는 단일 성분 제제 허가가 20건 이상 확인되며 모두 유효 상태입니다. 목록은 일부만 제시되었을 수 있습니다. 허가 적응증 본문은 데이터에 포함되어 있지 않아(허가사항 PDF 링크만 제공) 표에서 생략하였습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201208740 | 사포나딜정100밀리그램(사르포그렐레이트염산염) | 흰색의 원형 필름코팅정제 | 아주약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201208740/EE) | 유효 |
| 201308236 | 안포그렐정100밀리그램(사르포그렐레이트염산염) | 분할선이 있는 흰색의 원형 필름코팅정 | (주)일화 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201308236/EE) | 유효 |
| 201402039 | 안플리코정(사르포그렐레이트염산염) | 흰색의 원형 필름코팅정 | 한국프라임제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201402039/EE) | 유효 |
| 201406194 | 사포엔정(사르포그렐레이트염산염) | 흰색의 원형 필름코팅정제 | 에이치엘비제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201406194/EE) | 유효 |
| 201500370 | 안플레이드SR정300밀리그램(사르포그렐레이트염산염) | 흰색의 장방형 필름코팅정 | 에이치케이이노엔(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201500370/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 점수는 높지만 편두통에 대한 임상시험과 문헌이 전혀 없어 모델 예측 단계(L5)에 머물러 있습니다. 허가사항의 경고·금기 정보도 확보되지 않아 안전성 검토를 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 식약처 허가사항(경고·금기) 확보 및 안전성 검토
- DrugBank 등에서 작용 기전 데이터 보완
- 편두통에 대한 전임상·임상 연구 및 문헌 검색
- 5-HT2A 길항제 기반 편두통 예방 근거와의 비교 분석
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

