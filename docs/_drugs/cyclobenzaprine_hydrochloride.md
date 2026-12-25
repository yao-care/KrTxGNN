---
layout: default
title: Cyclobenzaprine Hydrochloride
parent: 중등도 근거 (L3-L4)
nav_order: 273
evidence_level: L4
indication_count: 3
drugbank_id: DB00924
monitor_inn: "Cyclobenzaprine"
predicted_indications: ["myofascial pain syndrome", "neuralgia", "papillary conjunctivitis"]
last_modified_at: 2026-12-19
description: "Cyclobenzaprine Hydrochloride: 예측 신규 적응증 근막통증증후군 (myofascial pain syndrome) (근거 수준 L4). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Cyclobenzaprine Hydrochloride
{: .fs-9 }

근거 수준: **L4** | 예측 적응증: **3** 건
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

## Cyclobenzaprine Hydrochloride: 근막통증증후군 (myofascial pain syndrome)
{: .text-alpha }

## 한 문장 요약

Cyclobenzaprine hydrochloride는 중추신경계에 작용하는 골격근 이완제 계열의 약물입니다.
TxGNN 모델은 **근막통증증후군(myofascial pain syndrome)**에 효과가 있을 수 있다고 예측합니다.
다만 이 질환을 직접 연구한 근거는 제한적이며, 임상시험 10건은 대부분 섬유근육통 등 인접 질환을 다루고 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200903044/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199502223/EE) |
| 예측 신규 적응증 | 근막통증증후군 (myofascial pain syndrome) |
| TxGNN 예측 점수 | 0.9909 |
| 근거 수준 | L4 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Proceed with Guardrails |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Cyclobenzaprine Hydrochloride 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “사이클로벤자프린은 근육 기능을 방해하지 않으면서 국소적 원인에 의한 골격근 연축을 완화한다. 사이클로벤자프린은 중추신경계 질환으로 인한 근육 연축에는 효과적인 것으로 입증되지 않았다. 동물 모델에서 사이클로벤자프린은 골격근 과활동을 감소시키거나 소실시켰다.” 영어 원문: "Cyclobenzaprine relieves skeletal muscle spasm of local origin without interfering with muscle function. Cyclobenzaprine has not been shown to be effective in muscle spasm due to central nervous system disease. In animal models, cyclobenzaprine reduced or abolished skeletal muscle hyperactivity." ([DailyMed: Amrix (cyclobenzaprine hydrochloride) prescribing information, Cephalon, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3902123b-1365-ac3c-0934-afff9eeeb1bd), 버전 2024-04-30; 확인일 2026-12-19). 일반 약리학 지식에 따르면 cyclobenzaprine은 삼환계 항우울제와 구조가 유사한 중추성 근이완제로, 주로 뇌간에서 5-HT2 길항 작용을 통해 긴장성 체성 운동 활동을 줄이는 것으로 알려져 있습니다. 항히스타민 및 항콜린 작용도 함께 가집니다.

근막통증증후군은 근육 경직과 통증 유발점(trigger point)이 핵심 병태입니다. 근육 긴장을 낮추는 이 약의 작용은 이러한 병태와 맞닿아 있습니다. 또한 저용량 설하제형이 목표로 하는 수면 회복 효과가 중추성 통증 민감화 완화에 도움이 될 가능성도 있습니다.

이 연결은 데이터셋이 아니라 일반 약리학에 근거한 추정입니다. 매우 높은 TxGNN 점수는 계산 모델의 예측일 뿐 임상 근거로 계산하지 않았습니다.

## 임상시험 근거

근막통증증후군 자체를 직접 대상으로 cyclobenzaprine을 평가한 시험은 확인되지 않았습니다. 아래 시험 대부분은 TNX-102 SL(설하 cyclobenzaprine)의 섬유근육통 연구로, 인접 질환에 대한 간접 근거입니다.

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT05273749](https://clinicaltrials.gov/study/NCT05273749) | Phase 3 | 완료 | 457 | 섬유근육통에서 TNX-102 SL 5.6 mg 취침 전 투여, 14주 이중맹검 위약대조 |
| [NCT04172831](https://clinicaltrials.gov/study/NCT04172831) | Phase 3 | 완료 | 503 | 섬유근육통에서 TNX-102 SL 5.6 mg, 14주 이중맹검 위약대조 |
| [NCT04508621](https://clinicaltrials.gov/study/NCT04508621) | Phase 3 | 완료 | 514 | 섬유근육통에서 TNX-102 SL 5.6 mg, 14주 이중맹검 위약대조 |
| [NCT02436096](https://clinicaltrials.gov/study/NCT02436096) | Phase 3 | 완료 | 519 | 섬유근육통에서 TNX-102 SL 2.8 mg, 12주 이중맹검 위약대조 |
| [NCT01903265](https://clinicaltrials.gov/study/NCT01903265) | Phase 2/3 | 완료 | 205 | 섬유근육통에서 TNX-102 SL 2.8 mg, 12주 용량 및 효능 평가 |
| [NCT02829814](https://clinicaltrials.gov/study/NCT02829814) | Phase 3 | 조기 종료 | 51 | 섬유근육통 TNX-102 SL 위약대조, 조기 종료로 검정력 부족 |
| [NCT02589275](https://clinicaltrials.gov/study/NCT02589275) | Phase 3 | 완료 | 375 | 섬유근육통 3개월 공개 연장 시험, 안전성 및 효능 |
| [NCT02015234](https://clinicaltrials.gov/study/NCT02015234) | Phase 3 | 완료 | 158 | 섬유근육통 12개월 공개 연장 시험, 장기 안전성 |
| [NCT01041495](https://clinicaltrials.gov/study/NCT01041495) | Phase 4 | 조기 종료 | 37 | cyclobenzaprine ER 보강 요법, 섬유근육통 피로 및 근육통 대상 |
| [NCT04704297](https://clinicaltrials.gov/study/NCT04704297) | Phase 4 | 모집 중 | 180 | 요통 근막통증증후군에서 통증 유발점 주사, cyclobenzaprine 시험은 아님 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [12764337](https://pubmed.ncbi.nlm.nih.gov/12764337/) | 2003 | RCT | Annals of Emergency Medicine | 급성 근막 긴장에서 ibuprofen에 cyclobenzaprine을 추가했을 때의 진통 효과와 부작용 비교 |
| [11889661](https://pubmed.ncbi.nlm.nih.gov/11889661/) | 2002 | RCT | Journal of Orofacial Pain | 기상 시 턱 통증에서 clonazepam 또는 cyclobenzaprine을 교육 및 자가관리에 추가한 효과 비교 |
| [24822235](https://pubmed.ncbi.nlm.nih.gov/24822235/) | 2014 | RCT | Journal of Oral & Facial Pain and Headache | 근막통증 환자의 기상 시 턱 통증에서 cyclobenzaprine, tizanidine, 위약 비교 |
| [20673246](https://pubmed.ncbi.nlm.nih.gov/20673246/) | 2011 | RCT | Pain Practice | 근막 통증 유발점 통증에서 침술과 cyclobenzaprine 병용 주사 비교 |
| [3464212](https://pubmed.ncbi.nlm.nih.gov/3464212/) | 1986 | Review | The American Journal of Medicine | 섬유조직염의 임상 증후군 고찰 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199502223 | 시클펜정(시클로벤자프린염산염) | 미황색 타원형 정제 | 영풍제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199502223/EE) | 유효 |
| 200903044 | 본렉스이알캡슐15밀리그램(시클로벤자프린염산염) | 흰색 내지 미백색의 구형 입자가 들어있는 상·하부 밝은 주황색의 불투명… | (주)새한제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200903044/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-cyclobenzaprine_hydrochloride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Cyclobenzaprine Hydrochloride의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M246272]시클로벤자프린염산염 | 2 |
| 업체 | (주)새한제약 | 1 |
| 업체 | 영풍제약(주) | 1 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-cyclobenzaprine_hydrochloride-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Proceed with Guardrails**

**사유:**
근막통증증후군을 직접 대상으로 한 cyclobenzaprine 병용 RCT가 일부 있으나, 대규모 Phase 3 시험은 인접 질환인 섬유근육통에 집중되어 있습니다. 직접 근거가 제한적이므로 근거 수준은 보수적으로 L4로 판단하며, 신중한 진행이 필요합니다.

**진행하려면 필요한 것:**
- 근막통증증후군을 직접 대상으로 한 위약대조 임상시험
- 허가사항의 경고, 금기 및 상호작용 정보 확보
- 작용 기전(MOA) 데이터 보완
- 항콜린 작용과 진정 작용에 대한 안전성 모니터링 계획

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Amrix (cyclobenzaprine hydrochloride) prescribing information, Cephalon, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3902123b-1365-ac3c-0934-afff9eeeb1bd) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

