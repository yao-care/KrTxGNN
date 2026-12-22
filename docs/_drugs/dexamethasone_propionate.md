---
layout: default
title: Dexamethasone Propionate
parent: 모델 예측만 (L5)
nav_order: 331
evidence_level: L5
indication_count: 9
drugbank_id: DB01234
monitor_inn: "Dexamethasone"
predicted_indications: ["alopecia mucinosa", "telogen effluvium", "Quinquaud's folliculitis decalvans", "alopecia antibody deficiency", "hereditary hypotrichosis with recurrent skin vesicles", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome", "atrichia with papular lesions", "alopecia universalis onychodystrophy vitiligo", "prolapse of lacrimal gland"]
last_modified_at: 2026-12-20
description: "Dexamethasone Propionate: 예측 신규 적응증 알로페시아 뮤키노사 (alopecia mucinosa) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Dexamethasone Propionate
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

## Dexamethasone Propionate: 알로페시아 뮤키노사 (alopecia mucinosa)
{: .text-alpha }

## 한 문장 요약

Dexamethasone propionate는 글루코코르티코이드 계열 약물로, 한국에서 크림, 연고, 점안제, 정제, 주사제 등 다양한 제형의 제품이 허가되어 있습니다.
TxGNN 모델은 **알로페시아 뮤키노사(alopecia mucinosa)**에 효과가 있을 수 있다고 예측하지만, 현재 이 질환을 직접 다룬 임상시험과 문헌은 **없습니다**.
따라서 이 예측은 모델 점수에만 기반한 가설 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196300064/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200559/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199002082/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201111067/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199602981/EE);  |
| 예측 신규 적응증 | 알로페시아 뮤키노사 (alopecia mucinosa) |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 17건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Dexamethasone Propionate 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “코르티코스테로이드인 덱사메타손은 여러 염증성 사이토카인을 억제함으로써 염증을 억제하여 부종, 피브린 침착, 모세혈관 누출 및 염증세포 이동을 감소시키는 것으로 나타났다.” 영어 원문: "Dexamethasone, a corticosteroid, has been shown to suppress inflammation by inhibiting multiple inflammatory cytokines resulting in decreased edema, fibrin deposition, capillary leakage and migration of inflammatory cells." ([DailyMed: Ozurdex (dexamethasone) prescribing information, Allergan, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4b204f44-6e8a-4d17-803c-268f0b04679f), 버전 2026-03-11; 확인일 2026-12-20). 다만 코르티코스테로이드는 국소 도포나 병변 내 주사로 염증성 모낭 피부질환에 사용되는 경우가 있어, 항염증 작용에 근거한 설명은 가능합니다.

알로페시아 뮤키노사는 모낭 주변의 염증과 점액 침착을 특징으로 하는 질환이어서 항염증 기전이 이론적으로 관련될 수 있습니다. 그러나 이를 뒷받침하는 임상시험이나 문헌이 제공되지 않았으므로, 높은 예측 점수만으로 임상적 효과가 입증되었다고 볼 수 없습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

허가 목록은 일부일 수 있습니다. 아래는 허가 적응증 텍스트가 기록된 주요 허가입니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 196300064 | 부광덱사메타손정 | 백색의 정제 | 부광약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196300064/EE) | 유효 |
| 197800388 | 신일덱사메타손정 | 한쪽면은 둥글고 한면은 평면의 모양을 가진 흰색의 정제 | 신일제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197800388/EE) | 유효 |
| 198400277 | 유한디나트륨인산덱사메타손주사액(수출명:덱사컴,유한덱사컴) | (내수용) 갈색 앰플 내에 무색 투명한 액체가 들어있는 주사제 (수출용)… | (주)유한양행 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198400277/EE) | 유효 |

위 표는 허가 최소 20건 중 3건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
알로페시아 뮤키노사를 직접 다룬 임상시험이나 문헌이 없고, 근거는 모델 예측뿐이어서 근거 수준은 L5입니다. 기전 및 안전성 데이터도 부족해 현 단계에서는 진행을 보류하는 것이 적절합니다.

**진행하려면 필요한 것:**
- 알로페시아 뮤키노사에 대한 코르티코스테로이드 사용 근거(증례 보고, 관찰 연구, 임상시험) 확인
- 약물의 작용 기전(MOA) 데이터 확보
- 허가사항(경고, 금기)의 확보 및 안전성 검토
- 투여 경로(국소, 병변 내 등)의 적합성 평가

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Ozurdex (dexamethasone) prescribing information, Allergan, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4b204f44-6e8a-4d17-803c-268f0b04679f) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

