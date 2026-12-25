---
layout: default
title: Clenbuterol Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 249
evidence_level: L5
indication_count: 2
drugbank_id: DB01407
monitor_inn: "Clenbuterol"
predicted_indications: ["migraine disorder", "migraine with brainstem aura"]
last_modified_at: 2026-12-19
description: "Clenbuterol Hydrochloride: 예측 신규 적응증 편두통 (migraine disorder) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Clenbuterol Hydrochloride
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

## Clenbuterol Hydrochloride: 편두통 (migraine disorder)
{: .text-alpha }

## 한 문장 요약

Clenbuterol Hydrochloride는 베타-2 아드레날린 작용제 계열로 알려진 약물이며, 한국에서는 주로 복합제 형태로 허가되어 있습니다.
TxGNN 모델은 **편두통(migraine disorder)**에 효과가 있을 수 있다고 예측하지만, 현재 이 예측을 지지하는 **임상시험은 0건**, **문헌도 0편**입니다.
따라서 현 단계에서는 모델 예측만 존재하는 초기 가설 수준입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198900506/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198800155/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198801976/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198801980/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198901574/EE);  |
| 예측 신규 적응증 | 편두통 (migraine disorder) |
| TxGNN 예측 점수 | 0.9919 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 9건 / 전체 14건) |
| 허가증 수 | 14건 (유효 9건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 없습니다. 일반적인 약리학 지식에 따르면 clenbuterol은 베타-2 아드레날린 작용제이며, 베타 아드레날린 신호를 통한 혈관 긴장도 또는 신경염증 조절이 편두통과 연결될 가능성을 생각해 볼 수 있습니다. 다만 이는 검증되지 않은 추정입니다.

오히려 우려되는 점이 있습니다. 편두통 예방에는 베타 차단제(길항제)가 확립된 치료법인데, 작용제인 clenbuterol은 이론상 반대 방향으로 작용할 것으로 예상됩니다. 이번 예측은 치료 효과가 아니라 지식 네트워크상의 근접성을 반영했을 가능성이 있습니다. 또한 베타 작용제는 빈맥, 떨림, 심계항진을 일으킬 수 있어 두통을 악화시키거나 유발할 수도 있습니다.

같은 모델이 예측한 2순위 "뇌간 조짐을 동반한 편두통(migraine with brainstem aura)"은 상위 질환인 편두통과 같은 근접성에서 나온 결과로 보이며, 독립적인 근거가 아닙니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198800155 | 카벤시럽 | 달고 특이한 맛이 있는 투명한 시럽제 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198800155/EE) | 유효 |
| 198801976 | 암브로콜정(암브록솔,클렌부테롤) | 이 약은 연한 노란색의 원형 정제이다 | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198801976/EE) | 유효 |
| 198801980 | 암브로콜시럽(암브록솔,클렌부테롤) | 흰색의 불투명 플라스틱병 또는 반투명 플라스틱병에 든 딸기향을 가진 무색… | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198801980/EE) | 유효 |
| 198900506 | 코니톱시럽 | 오렌지향을 지닌 무색의 시럽제 | 코오롱제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198900506/EE) | 유효 |
| 198901574 | 디아코론정(수출용)(수출명:암브로테롤정) | 미황색의 원형정제 | 대화제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198901574/EE) | 유효 |

위 표는 허가 14건 중 5건입니다.

<!-- licenses:end -->

유효한 허가 9건은 모두 복합제입니다. 단일제 허가 1건(소아용코판시럽)은 취소 상태입니다. 위 표는 대표 5건만 나열한 것입니다.

<!-- review:begin kr-lf-20261225-clenbuterol_hydrochloride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Clenbuterol Hydrochloride의 자료에는 허가 14건이 있고, 그중 9건이 유효하며 5건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M233843]암브록솔염산염\|[M222889]클렌부테롤염산염 | 9 |
| 업체 | 한미약품(주) | 2 |
| 업체 | 코오롱제약(주) | 1 |
| 업체 | (주)종근당 | 1 |
| 업체 | 대화제약(주) | 1 |
| 업체 | 삼아제약(주) | 1 |
| 업체 | 그 밖에 3종 | 3 |
| 제형 구성 | 복합제 | 9 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 9건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-clenbuterol_hydrochloride-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

일반적인 약리학 지식상 베타 작용제는 빈맥, 떨림, 심계항진을 유발할 수 있으며, 심장 안전성 문제가 보고되어 있습니다. 이는 제공된 데이터가 아닌 일반 지식에 근거한 설명입니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
편두통 예측은 TxGNN 점수(0.9919)만 있고 임상시험과 문헌 근거가 전혀 없어 근거 수준이 L5입니다. 베타 차단제가 편두통 예방에 쓰이는 점을 고려하면 작용제의 기전상 타당성도 낮아 보이며, 심혈관계 부작용 우려도 있습니다.

**진행하려면 필요한 것:**
- 작용 기전(MOA) 데이터 확보 및 편두통 병태생리와의 연관성 검토
- 편두통에 대한 전임상 또는 임상 근거 탐색
- 허가 문서(첨부문서)의 경고·금기 사항 확인 및 심혈관 안전성 평가
- 단일 성분 기준의 허가 및 제형 현황 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 9건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

