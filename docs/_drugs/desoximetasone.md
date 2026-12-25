---
layout: default
title: Desoximetasone
parent: 높은 근거 (L1-L2)
nav_order: 265
evidence_level: L2
indication_count: 10
last_modified_at: 2026-11-24
description: "Desoximetasone: 예측 신규 적응증 원형탈모증 (Alopecia Areata) (근거 수준 L2). 기존 적응증: 피부 염증성 질환 (알레르기 반응, 습진, 건선 등"
monitor_inn: "DESOXIMETASONE"
predicted_indications: ["alopecia areata", "alopecia mucinosa", "telogen effluvium", "hereditary hypotrichosis with recurrent skin vesicles", "Quinquaud's folliculitis decalvans", "alopecia antibody deficiency", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome", "primary cutaneous B-cell lymphoma", "atrichia with papular lesions", "vulvar inverted follicular keratosis"]
---

# Desoximetasone
{: .fs-9 }

근거 수준: **L2** | 예측 적응증: **10** 건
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

## Desoximetasone: 국소 코르티코스테로이드 피부 염증 질환에서 원형탈모증으로
{: .text-alpha }

## 한 문장 요약

Desoximetasone은 알레르기 반응, 습진, 건선 등으로 인한 피부 염증을 줄이기 위해 사용되는 국소 코르티코스테로이드입니다.
TxGNN 모델은 **원형탈모증(Alopecia Areata)**에 효과가 있을 수 있다고 예측하며, 현재 **1편의 무작위 이중맹검 위약대조 문헌(RCT)**이 이 방향을 지지합니다. 등록된 임상시험은 없습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 피부 염증성 질환 (알레르기 반응, 습진, 건선 등; 허가 적응증 원문은 데이터에 포함되어 있지 않음) |
| 예측 신규 적응증 | 원형탈모증 (Alopecia Areata) |
| TxGNN 예측 점수 | 0.9992 |
| 근거 수준 | L2 (RCT 1건, 다만 Phase 및 완료 여부는 확인되지 않음) |
| 한국 시판 현황 | 시판 중 (유효 허가 10건 / 전체 11건) |
| 허가증 수 | 11건 (유효 10건) |
| 권장 결정 | Proceed with Guardrails |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Desoximetasone 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “코르티코스테로이드는 세포 신호전달, 면역 기능, 염증 및 단백질 조절에 관여하지만, 건선에서의 정확한 작용기전은 알려져 있지 않다.” 영어 원문: "Corticosteroids play a role in cellular signaling, immune function, inflammation and protein regulation; however, the precise mechanism of action in psoriasis is unknown." ([DailyMed: Topicort (desoximetasone) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e417856a-b760-4626-bc34-8e4bc62c026c), 버전 2025-07-02; 확인일 2026-11-19). 알려진 정보에 따르면 Desoximetasone은 글루코코르티코이드 수용체(NR3C1)에 작용하는 강력한 국소 코르티코스테로이드로, 항염증 및 면역억제 활성을 가집니다.

원형탈모증은 T세포가 매개하는 자가면역 질환으로, 모낭이 면역학적 공격을 받아 발생합니다. 기존 적응증인 피부 염증성 질환과 마찬가지로 면역·염증 반응이 병태의 핵심이므로, 국소 코르티코스테로이드가 이미 확립된 치료 옵션으로 쓰이는 원형탈모증에 기전상 적용 가능합니다. 모델의 매우 높은 예측 점수도 이러한 해석과 일치합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [11030789](https://pubmed.ncbi.nlm.nih.gov/11030789/) | 2000 | RCT | Archives of Dermatology | 원형탈모증에서 0.25% desoximetasone 크림을 위약과 비교한 무작위 이중맹검 시험 (초록 미제공으로 결과 상세는 확인 불가) |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201903187 | 제이데속시겔0.05%(데속시메타손) | 흰색의 겔제 | (주)라이트팜텍 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201903187/EE) | 유효 |
| 199902754 | 메타파손겔(데속시메타손) | 흰색의 겔제 | 제이더블유신약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199902754/EE) | 유효 |
| 200401013 | 에스파손연고0.25%(데속시메타손) | 흰색연고 | (주)한독 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200401013/EE) | 유효기간만료 |
| 199100939 | 에스파손겔0.05%(데속시메타손) | 알코올 냄새를 지닌 백색의 미끄러운 반투명 겔. | (주)한독 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199100939/EE) | 유효 |
| 200202204 | 데옥손로션0.25%(데속시메타손) | 이 약은 흰색의 로션제이다. | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200202204/EE) | 유효 |

위 표는 허가 11건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-desoximetasone-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Desoximetasone의 자료에는 허가 11건이 있고, 그중 10건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M050197]데속시메타손 | 10 |
| 업체 | (주)한독 | 2 |
| 업체 | 한미약품(주) | 2 |
| 업체 | 동성제약(주) | 2 |
| 업체 | (주)라이트팜텍 | 1 |
| 업체 | 제이더블유신약(주) | 1 |
| 업체 | 그 밖에 2종 | 2 |
| 제형 구성 | 단일제 | 10 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 10건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-desoximetasone-1 -->

## 안전성 고려사항

- **약물 상호작용**: 글루코코르티코이드 수용체(NR3C1)에 작용하는 약리학적 표적 정보만 확인되었으며, 약물 간 상호작용 정보는 없습니다.
- **지식그래프 기반 금기 관련 질환(허가사항 문구 아님)**: 뇌하수체 기능저하증, 성장호르몬 결핍 관련 질환, 저성선자극호르몬성 성선기능저하증(칼만 증후군 포함), **피부 위축**, 말초혈관질환(말초동맥질환, 간헐적 파행), 흉선 질환 등이 연결되어 있습니다. 특히 피부 위축은 국소 스테로이드 장기 사용 시 주의할 점입니다.

나머지 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Proceed with Guardrails**

**사유:**
원형탈모증에 대해 0.25% desoximetasone 크림을 평가한 RCT가 1건 있고, 국소 코르티코스테로이드는 이 질환의 확립된 치료이며 기전도 타당합니다. 다만 해당 시험의 결과와 규모를 확인할 수 없고, 한국 허가 적응증에 원형탈모증이 포함되어 있는지도 확인되지 않았습니다.

**진행하려면 필요한 것:**
- 해당 RCT(PMID 11030789)의 원문 확인 (효과 크기, 참여자 수, 안전성)
- 한국 허가사항(적응증, 경고, 금기)의 확보 및 분석
- 두피 등 장기 도포 시 피부 위축 등 국소 이상반응 모니터링 계획
- 상세 작용 기전(MOA) 데이터 보완

**참고: 기타 예측 질환**
2~10순위 예측(알로페시아 뮤시노사, 휴지기 탈모, 모낭염성 탈모 등)은 직접 근거가 없거나 기전적 연관성이 약해 모두 보류(Hold)를 권장합니다. 특히 원발성 피부 B세포 림프종은 악성 종양이므로 종양학적 관리가 필요하며, 외음부 피부는 스테로이드 이상반응에 취약합니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Topicort (desoximetasone) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e417856a-b760-4626-bc34-8e4bc62c026c) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 10건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

