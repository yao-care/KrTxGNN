---
layout: default
title: Calcium Acetate
parent: 모델 예측만 (L5)
nav_order: 172
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-01
description: "Calcium Acetate: 예측 신규 적응증 칼슘-알칼리 증후군 (calcium-alkali syndrome) (근거 수준 L5). 기존 적응증: 말기 신부전환자의 고인산혈증"
monitor_inn: "CALCIUM ACETATE"
predicted_indications: ["calcium-alkali syndrome", "primary bone dysplasia with defective bone mineralization"]
---

# Calcium Acetate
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

## Calcium Acetate: 고인산혈증 치료제에서 칼슘-알칼리 증후군으로
{: .text-alpha }

## 한 문장 요약

Calcium acetate(초산칼슘)는 한국에서 허가된 단일 성분 제제입니다. 이 보고서에서 확인된 기존 허가 적응증의 구체적 내용은 데이터에 포함되어 있지 않습니다.
TxGNN 모델은 **칼슘-알칼리 증후군(calcium-alkali syndrome)**에 효과가 있을 수 있다고 예측하지만, 현재 **임상시험 0건**과 **문헌 0편**으로 뒷받침하는 근거가 없습니다. 오히려 이 약은 해당 질환의 원인이 될 수 있어 예측의 타당성이 낮습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 말기 신부전환자의 고인산혈증 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199800503/EE)) |
| 예측 신규 적응증 | 칼슘-알칼리 증후군 (calcium-alkali syndrome) |
| TxGNN 예측 점수 | 0.9990 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 5건 / 전체 5건) |
| 허가증 수 | 5건 (유효 5건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Calcium Acetate 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “아세트산칼슘은 식사와 함께 복용하면 식이 인산염과 결합하여 불용성 인산칼슘 복합체를 형성하고, 이는 대변으로 배설되어 혈청 인 농도를 감소시킨다.” 영어 원문: "Calcium acetate, when taken with meals, combines with dietary phosphate to form an insoluble calcium phosphate complex, which is excreted in the feces, resulting in decreased serum phosphorus concentration." ([DailyMed: calcium acetate prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2072d9f4-abb1-4699-bde5-6041dd79cad5), 버전 2026-11-11; 확인일 2026-12-01). Calcium acetate는 칼슘염이며, 일반적으로 인산염 결합제로 사용되는 약물로 알려져 있습니다. 다만 이 보고서에 정리된 데이터만으로는 허가 적응증을 확인할 수 없습니다.

칼슘-알칼리 증후군은 칼슘과 흡수 가능한 알칼리를 과다 섭취하여 고칼슘혈증, 대사성 알칼리증, 신장 손상이 나타나는 질환입니다. Calcium acetate는 칼슘 공급원이므로 이 질환을 치료하기보다 **오히려 유발할 수 있는 약물**입니다. 이 점수(0.9990)는 TxGNN 모델(딥러닝)이 산출한 것이며, 모델이 학습한 관련 질환 간 유사성을 반영했을 수 있을 뿐 생물학적 근거는 아닙니다.

따라서 이 적응증으로의 재창출은 생물학적으로 타당하지 않으며, 고칼슘혈증을 악화시킬 수 있어 안전성 위험이 있습니다.

**참고: 2순위 예측 — 결함성 골 광물화를 동반한 원발성 골이형성증 (점수 0.9988)**
칼슘은 뼈 광물(hydroxyapatite)의 핵심 성분이므로 보충 논리는 가능합니다. 그러나 이 범주는 저인산효소증, 골형성부전증, 구루병 유사 질환 등 이질적인 질환군입니다. 일부에서는 칼슘 추가가 효과가 없거나 해로울 수 있습니다. 또한 인산염을 낮추는 작용이 인산염 의존성 질환에서 광물화를 악화시킬 수 있습니다. 이 역시 임상 근거가 없는 추측 수준입니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199800503 | 포슬로정(초산칼슘) | 백색의 원형정제 | 한올바이오파마(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199800503/EE) | 유효 |
| 199800751 | 포스바인정(아세트산칼슘)(수출용) | 백색의 원형 정제 | 코오롱제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199800751/EE) | 유효 |
| 199801011 | 네프로정(아세트산칼슘) | 반할선이 있는 흰색의 원형 정제 | 알보젠코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199801011/EE) | 유효 |
| 201200637 | 포슈인정(아세트산칼슘) | 흰색의 원형 정제 | (유)한풍제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201200637/EE) | 유효 |
| 199802023 | 포스포정(아세트산칼슘)(수출용) | 흰색의 장방형 필름코팅정제 | 하이플생명과학(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199802023/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-calcium_acetate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Calcium Acetate의 자료에는 허가 5건이 있고, 그중 5건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M248502]아세트산칼슘 | 3 |
| 주성분 (MFDS 원문) | [M071253]초산칼슘 | 1 |
| 주성분 (MFDS 원문) | [M270311]아세트산칼슘 | 1 |
| 업체 | 한올바이오파마(주) | 1 |
| 업체 | 코오롱제약(주) | 1 |
| 업체 | 알보젠코리아(주) | 1 |
| 업체 | (유)한풍제약 | 1 |
| 업체 | 하이플생명과학(주) | 1 |
| 제형 구성 | 단일제 | 5 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 5건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-calcium_acetate-1 -->

## 안전성 고려사항

- **지식 그래프상 금기 관련 질환**: 신장 질환, 만성 신부전, 말기 신부전, 고칼슘혈증, 부갑상선기능항진증, 신석회화증, 신결석증, 사르코이도시스, 악성종양의 체액성 고칼슘혈증, 심장 질환, 심혈관 질환, 디기탈리스 중독, 심실세동 등이 연관되어 있습니다. 이는 라벨 문구가 아닌 지식 그래프 기반 정보이므로 허가사항으로 확인이 필요합니다.
- **약물 상호작용**: 총 83건이 확인되었습니다. 주요 항목은 다음과 같습니다.
  - **Major**: Dolutegravir, Bictegravir
  - **Moderate**: Doxycycline, Tetracycline, Gemifloxacin(항생제), Alendronic acid, Risedronic acid, Ibandronate(비스포스포네이트), Nifedipine, Amlodipine(칼슘채널차단제), Atenolol, Acebutolol, Bisoprolol, Betaxolol(베타차단제), Hydrochlorothiazide, Bendroflumethiazide, Benzthiazide(티아지드계 이뇨제), Baloxavir marboxil, Calcipotriol(국소), Calcitriol(국소)

<!-- review:begin kr-lang-20270101-calcium_acetate-1 -->

> **검토 정정 (2027-01-01)**: 원래 문장: “**지식 그래프상 금기 관련 질환**: 신장 질환, 만성 신부전, 말기 신부전, 고칼슘혈증, 부갑상선기능항진증, 신석회화증, 신결석증, 사르코이ドーシス, 악성종양의 체액성 고칼슘혈증, 심장 질환, 심혈관 질환, 디기탈리스 중독, 심실세동 등이 연관되어 있습니다. 이는 라벨 문구가 아닌 지식 그래프 기반 정보이므로 허가사항으로 확인이 필요합니다.” 정정: 보고서를 생성할 때 다른 언어의 표기가 섞여 들어갔습니다. 표기만 고쳤으며 사실, 모델 예측, 근거 수준, 결정은 바뀌지 않았습니다. 근거: [本站語言設定 KrTxGNN/docs/_config.yml 的 lang（頁面正文一律用這個語言）](https://github.com/yao-care/KrTxGNN/blob/main/docs/_config.yml); [正文語言判定程式（母 repo yao-care/txgnn 的 .claude/report_lang.py，2027-01-01 起由各站 gate 執行）](https://github.com/yao-care/txgnn).

<!-- review:end kr-lang-20270101-calcium_acetate-1 -->

허가사항의 경고 및 금기 항목은 별도로 확인해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
칼슘-알칼리 증후군은 calcium acetate 같은 칼슘염이 원인이 될 수 있는 질환이며, 근거 수준은 L5(모델 예측만 존재)입니다. 임상시험과 문헌이 없고 고칼슘혈증 악화 위험이 있어 진행을 권장하지 않습니다.

**진행하려면 필요한 것:**
- 허가증 문서에서 허가 적응증, 경고 및 금기 정보 확보 (현재 안전성 선별 진행을 막는 핵심 공백)
- 작용 기전(MOA) 데이터 확보
- 원발성 골이형성증을 계속 검토한다면 구체적인 하위 유형과 기전 가설 설정
- 관련 임상시험 및 문헌 조사를 통한 근거 확보

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: calcium acetate prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2072d9f4-abb1-4699-bde5-6041dd79cad5) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 5건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2027-01-01 | **지식 그래프상 금기 관련 질환**: 신장 질환, 만성 신부전, 말기 신부전, 고칼슘혈증, 부갑상선기능항진증, 신석회화증, 신결석증, 사르코이ドーシス, 악성종양의 체액성 고칼슘혈증, 심장 질환, 심혈관 질환, 디기탈리스 중독, 심실세동 등이 연관되어 있습니다. 이는 라벨 문구가 아닌 지식 그래프 기반 정보이므로 허가사항으로 확인이 필요합니다. | 정정 | [本站語言設定 KrTxGNN/docs/_config.yml 的 lang（頁面正文一律用這個語言）](https://github.com/yao-care/KrTxGNN/blob/main/docs/_config.yml); [正文語言判定程式（母 repo yao-care/txgnn 的 .claude/report_lang.py，2027-01-01 起由各站 gate 執行）](https://github.com/yao-care/txgnn) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

