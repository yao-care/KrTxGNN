---
layout: default
title: Heparin Sodium
parent: 모델 예측만 (L5)
nav_order: 479
evidence_level: L5
indication_count: 2
drugbank_id: DB01109
monitor_inn: "Heparin"
predicted_indications: ["thrombophilia due to protein C deficiency, autosomal recessive", "primary release disorder of platelets"]
last_modified_at: 2026-12-19
description: "Heparin Sodium: 예측 신규 적응증 단백질 C 결핍으로 인한 혈전성향증, 상염색체 열성 (thrombophilia due to protein C deficiency, autosomal recessive) (근거 수준 L5)."
---

# Heparin Sodium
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

## Heparin Sodium: 단백질 C 결핍으로 인한 혈전성향증, 상염색체 열성 (thrombophilia due to protein C deficiency, autosomal recessive)
{: .text-alpha }

## 한 문장 요약

Heparin Sodium은 항트롬빈 작용을 강화해 트롬빈과 Xa 인자를 억제하는 항응고제입니다.
TxGNN 모델은 **단백질 C 결핍으로 인한 혈전성향증, 상염색체 열성(thrombophilia due to protein C deficiency, autosomal recessive)**에 효과가 있을 수 있다고 예측합니다.
다만 이 질환을 직접 다룬 임상시험과 문헌은 **0건**이며, 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 이 약은 정맥류상 부종, 표재성 정맥염, 사고시 외상, 운동시 부상(타박상), 건초염의 진통·소염에 사용합니다.; [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201601133/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199903185/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201307075/EE); https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202004281/ |
| 예측 신규 적응증 | 단백질 C 결핍으로 인한 혈전성향증, 상염색체 열성 (thrombophilia due to protein C deficiency, autosomal recessive) |
| TxGNN 예측 점수 | 0.9929 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 19건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Heparin Sodium 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “헤파린은 자연적으로 존재하는 혈장 단백질인 안티트롬빈 III와 상호작용하여 구조적 변화를 유도하며, 이는 안티트롬빈 III의 세린 프로테아제 활성을 현저히 증강시켜 응고 과정의 최종 단계에 관여하는 활성화된 응고인자, 특히 Xa 및 IIa를 억제한다. 소량의 헤파린은 인자 Xa를 억제하고, 다량의 헤파린은 트롬빈(인자 IIa)을 억제한다.” 영어 원문: "Heparin interacts with the naturally occurring plasma protein, antithrombin III, to induce a conformational change, which markedly enhances the serine protease activity of antithrombin III, thereby inhibiting the activated coagulation factors involved in the closing sequence, particularly Xa and IIa. Small amounts of heparin inhibit Factor Xa, and larger amounts inhibit thrombin (Factor IIa)." ([DailyMed: Heparin Sodium And Dextrose (heparin sodium) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eede8a0c-5ae6-4166-84b3-12081405f08e), 버전 2026-11-24; 확인일 2026-12-19). 일반적으로 알려진 바로는 헤파린은 항트롬빈을 강화해 트롬빈과 Xa 인자를 억제합니다.

단백질 C 결핍에서는 단백질 C가 Va 및 VIIIa 인자를 불활성화하지 못해 트롬빈 생성이 통제되지 않고 과응고 상태가 됩니다. 헤파린의 항응고 작용은 이론적으로 이 상태를 상쇄할 수 있습니다.

그러나 이는 네트워크 기반 예측과 이론적 추론일 뿐입니다. 이번에 정리된 데이터에는 이를 뒷받침하는 임상시험이나 문헌이 없으므로, 외부 가이드라인과 증례 보고를 통한 별도 검증이 필요합니다.

## 한국 시판 정보

허가 목록은 일부이며, 단일 성분 주사제 중심으로 주요 5건을 나열합니다. 허가 적응증 문구는 허가 문서 링크로만 제공되어 요약하지 않았습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 197300034 | 중외헤파린주(헤파린나트륨) | 무색 내지 연한 노란색의 투명한 액이 갈색유리 바이알에 든 주사제 | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197300034/EE) | 유효 |
| 198200870 | 한림헤파린나트륨주 | 무색 내지 미황색의 투명한 액이 들어있는 무색투명한 바이알제이다. | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198200870/EE) | 유효 |
| 198500112 | 중외헤파린나트륨주사액1000아이유 | 무색 내지 연한 노란색의 투명한 액이 갈색유리 바이알에 든 주사제 | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500112/EE) | 유효 |
| 198700152 | 베노플러스겔(수출명:베노포르테겔,트롬보실겔) | 무색 투명하고 균질한 겔 | (주)유유제약 | — | 유효 |
| 199903185 | 파인주사1,000IU/mL(헤파린나트륨) | 무색~엷은 황색의 투명한 액이 들어있는 갈색 바이알 | (주)휴온스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199903185/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-heparin_sodium-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Heparin Sodium의 자료에는 허가 20건이 있고, 그중 19건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M249378]헤파린나트륨 | 9 |
| 주성분 (MFDS 원문) | [M080565]무정형에스신\|[M249378]헤파린나트륨\|[M070611]살리실산글리콜 | 5 |
| 주성분 (MFDS 원문) | [M249378]헤파린나트륨\|[M051015]알란토인\|[M082390]덱스판테놀 | 2 |
| 주성분 (MFDS 원문) | [M249378]헤파린나트륨\|[M051015]알란토인\|[M278679]덱스판테놀 | 1 |
| 주성분 (MFDS 원문) | [M249378]헤파린나트륨\|[M051015]알란토인\|[M208314]양파추출액 | 1 |
| 주성분 (MFDS 원문) | [M202582]D-판테놀\|[M249378]헤파린나트륨\|[M051015]알란토인 | 1 |
| 업체 | (주)휴온스 | 3 |
| 업체 | 태극제약(주) | 2 |
| 업체 | 제이더블유중외제약(주) | 2 |
| 업체 | (주)킵스바이오파마 | 1 |
| 업체 | (주)제일제약 | 1 |
| 업체 | 그 밖에 10종 | 10 |
| 제형 구성 | 복합제 | 10 |
| 제형 구성 | 단일제 | 9 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 19건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-heparin_sodium-1 -->

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 점수는 높지만, 이 질환을 직접 연구한 임상시험이나 문헌이 없어 근거 수준이 L5입니다. 안전성 정보도 확보되지 않았습니다.

**진행하려면 필요한 것:**
- 단백질 C 결핍증에서 헤파린 사용에 관한 외부 가이드라인, 증례 보고, 관찰 연구 검토
- 허가사항(경고, 금기) 확보 및 분석
- 작용 기전(MOA) 데이터 보완
- 헤파린유발 혈소판감소증(HIT) 등 출혈 및 혈액학적 안전성 평가 계획 수립

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Heparin Sodium And Dextrose (heparin sodium) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eede8a0c-5ae6-4166-84b3-12081405f08e) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 19건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

