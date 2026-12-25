---
layout: default
title: Procyclidine
parent: 모델 예측만 (L5)
nav_order: 629
drugbank_id: DB00387
evidence_level: L5
indication_count: 10
monitor_inn: "Procyclidine"
predicted_indications: ["Rasmussen subacute encephalitis", "myelitis", "PLA2G6-associated neurodegeneration", "attention deficit-hyperactivity disorder", "faciodigitogenital syndrome", "transaldolase deficiency", "progressive supranuclear palsy-corticobasal syndrome", "paralysis agitans, juvenile, of Hunt", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "fructose-1,6-bisphosphatase deficiency"]
last_modified_at: 2026-11-24
description: "Procyclidine: 예측 신규 적응증 라스무센 아급성 뇌염 (근거 수준 L5). 기존 적응증: 1. 뇌염후·동맥경화성·특발성 파킨슨병 : 진전, 강직, 피로, 무력증, 나태 등 2…"
---

# Procyclidine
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

## Procyclidine: 기존 허가 적응증에서 라스무센 아급성 뇌염으로
{: .text-alpha }

## 한 문장 요약

Procyclidine은 중추 작용 무스카린 길항제(항콜린제)로, 한국에서 허가되어 있습니다(허가 건수와 상태는 빠른 개요 참조). 다만 이번 보고서에 정리된 허가 자료에는 적응증이 문서 링크로만 제공되어 구체적인 허가 적응증 문구를 확인할 수 없었습니다.
TxGNN 모델은 **라스무센 아급성 뇌염(Rasmussen subacute encephalitis)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 **임상시험은 0건, 문헌도 0건**으로 모델 예측만 있는 단계입니다.

<!-- review:begin kr-lic-20261124c-procyclidine-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “Procyclidine은 중추 작용 무스카린 길항제(항콜린제)로, 한국에서 단일 성분 제제 3건이 허가되어 있습니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-procyclidine-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 뇌염후·동맥경화성·특발성 파킨슨병 : 진전, 강직, 피로, 무력증, 나태 등 2. 항정신병약(페노티아진, 레세르핀 등)으로 인한 추체외로증상 : 근긴장이상, 운동이상, 정좌불능 등 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201210742/EE)) |
| 예측 신규 적응증 | 라스무센 아급성 뇌염 |
| TxGNN 예측 점수 | 0.9974 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 3건 / 전체 4건) |
| 허가증 수 | 4건 (유효 3건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Procyclidine의 작용 기전(비공식 번역): “무스카린성 아세틸콜린 수용체 M1 길항제”. 영어 원문: "Muscarinic acetylcholine receptor M1 antagonist" ([ChEMBL CHEMBL1761 (procyclidine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1761), CC BY-SA 3.0; 확인일 2026-12-01). 작용 기전은 출처와 함께 위에 인용되어 있습니다 ([ChEMBL](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1761)).

라스무센 뇌염은 난치성 발작을 동반하는 만성 면역 매개 국소 뇌염입니다. 항콜린 작용이 이 질환의 병태생리를 직접 다룬다고 볼 만한 기전은 확립되어 있지 않습니다. 높은 예측 점수(0.9974)는 TxGNN 모델(딥러닝)이 산출한 값으로, 모델이 관련 질환 간에 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아니며, 임상적 뒷받침도 없습니다.

참고로 상위 10개 예측 중 기전상 상대적으로 설득력이 있는 후보는 증상 조절 관점의 **소아기 파킨슨증(paralysis agitans, juvenile, of Hunt)**, **PLA2G6 관련 신경변성**, **진행성 핵상 마비-피질기저핵 증후군**입니다. 이들은 파킨슨증·근긴장이상 증상과 겹치지만, 이 역시 임상 근거는 없는 추측 단계입니다. 특히 비정형 파킨슨증에서는 항콜린제의 효과가 낮고 고령·인지장애 환자에서 내약성이 떨어집니다. ADHD의 경우 항콜린제의 인지·기억 저하 작용이 오히려 주의력을 악화시킬 수 있습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201210742 | 파마프로시클리딘정(프로시클리딘염산염) | 연한 청색의 타원형 정제 | (주)한국파마 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201210742/EE) | 유효 |
| 201206444 | 영프로마정(프로시클리딘염산염) | 연한 청색의 타원형 정제 | 영진약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201206444/EE) | 유효 |
| 199803128 | 프로이머정(프로싸이클리딘염산염) | 연한 청색의 타원형 정제 | 초당약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199803128/EE) | 유효 |

위 표는 허가 4건 중 3건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-procyclidine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Procyclidine의 자료에는 허가 4건이 있고, 그중 3건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M255188]프로시클리딘염산염 | 2 |
| 주성분 (MFDS 원문) | [M251683]프로싸이클리딘염산염 | 1 |
| 업체 | (주)한국파마 | 1 |
| 업체 | 영진약품(주) | 1 |
| 업체 | 초당약품공업(주) | 1 |
| 제형 구성 | 단일제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 3건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-procyclidine-1 -->

## 안전성 고려사항

허가사항의 경고·금기 정보는 확보되지 않았으므로 허가사항을 참조하세요.

**약물 상호작용** (DDInter 기준 총 70건 중 일부):
- **주요(Major)**: 염화칼륨(Potassium chloride), 시트르산칼륨(Potassium citrate)
- **중등도(Moderate)**: 히오시아민, 아트로핀, 글리코피로늄, 디사이클로민, 트로스피움, 메펜졸레이트, 메스코폴라민, 클리디늄 등 다른 항콜린제; 로페라마이드, 모르핀, 오피움, 엘룩사돌린 등 장운동 억제 또는 오피오이드 계열; 드로나비놀, 나빌론; 메토클로프라미드; 프람린타이드

항콜린 작용이 중복되는 약물과의 병용 시 주의가 필요합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
라스무센 뇌염에 대한 예측은 모델 점수만 있고 임상시험과 문헌이 전혀 없으며, 기전적 연관성도 확립되어 있지 않습니다. 허가 적응증 본문과 안전성 정보도 확보되지 않아 안전성 1차 검토를 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 식약처(MFDS) 허가 문서에서 허가 적응증, 경고, 금기 정보 확보
- DrugBank 등에서 작용 기전(MOA) 데이터 확보
- 라스무센 뇌염과 항콜린제에 관한 문헌 검토
- 기전상 상대적으로 타당한 소아기 파킨슨증 등 증상 조절 후보에 대한 선별적 문헌 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 단일·복합 표기: “Procyclidine은 중추 작용 무스카린 길항제(항콜린제)로, 한국에…” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1761 (procyclidine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1761) |
| 2026-12-01 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1761 (procyclidine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1761) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 3건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

