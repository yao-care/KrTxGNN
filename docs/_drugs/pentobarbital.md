---
layout: default
title: Pentobarbital
parent: 모델 예측만 (L5)
nav_order: 590
drugbank_id: DB00312
evidence_level: L5
indication_count: 9
monitor_inn: "Pentobarbital"
predicted_indications: ["obesity disorder", "manic bipolar affective disorder", "hypervitaminosis", "proximal 16p11.2 microdeletion syndrome", "obsolete hypertelorism (disease)", "major affective disorder", "frontorhiny", "monogenic obesity", "trichotillomania"]
last_modified_at: 2026-11-24
description: "Pentobarbital: 예측 신규 적응증 비만 (obesity disorder) (근거 수준 L5). 기존 적응증: 1. 마취전 투약, 전신마취의 도입 2. 불안, 긴장상태의 진정, 불면증 3. 경련상태의 억제"
---

# Pentobarbital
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

## Pentobarbital: 기존 적응증에서 비만(obesity disorder)으로
{: .text-alpha }

## 한 문장 요약

Pentobarbital은 바르비투르산계 진정·최면제로, 한국 허가 자료의 제품은 주사용 앰플제(엔토발주100밀리그램)입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). TxGNN 모델은 **비만(obesity disorder)**에 효과가 있을 수 있다고 예측하지만, 이를 직접 뒷받침하는 임상시험은 **0건**이며 검토된 문헌 20편은 대부분 Pentobarbital을 동물 실험의 마취제로 사용한 연구입니다. 근거는 모델 예측 수준(L5)에 머물러 있습니다.

<!-- review:begin kr-lic-20261201s-pentobarbital-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Pentobarbital은 한국에서 주사용 앰플제(엔토발주100밀리그램)로 허가된 바르비투르산계 진정·최면제입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-pentobarbital-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 마취전 투약, 전신마취의 도입 2. 불안, 긴장상태의 진정, 불면증 3. 경련상태의 억제 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198802975/EE)) |
| 예측 신규 적응증 | 비만 (obesity disorder) |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Pentobarbital의 작용 기전(비공식 번역): “GABA-A 수용체; 음이온 채널 양성 알로스테릭 조절제”. 영어 원문: "GABA-A receptor; anion channel positive allosteric modulator" ([ChEMBL CHEMBL448 (pentobarbital): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL448), CC BY-SA 3.0; 확인일 2026-11-19). 일반적으로 Pentobarbital은 GABA-A 수용체를 통해 중추신경을 억제하는 바르비투르산계 약물로 알려져 있으나, 이는 이번 데이터에 포함된 정보가 아니며 비만 치료와의 연결고리도 확인되지 않았습니다.

검토된 문헌에서 Pentobarbital은 주로 비만 쥐·토끼·생쥐 실험에서 마취 또는 수면 유도 목적으로 사용되었을 뿐, 비만 치료제로 평가된 것이 아닙니다. 시상하부 지방 조절, 인슐린 동태, 렙틴 유사 펩타이드, 당뇨병성 심장 기능 등을 다룬 연구들도 Pentobarbital의 비만 치료 효과와는 관련이 없습니다.

오히려 바르비투르산계 약물은 진정 작용과 함께 체중 증가 및 대사 장애를 유발할 수 있어, 비만에 유리한 효과를 기대하기 어렵습니다. 따라서 매우 높은 예측 점수(0.9999)는 TxGNN 모델(딥러닝)이 산출한 값으로, 모델이 학습한 관련 질환 간 유사성을 반영할 수 있을 뿐 생물학적 근거는 아니므로 임상적 근거로 해석해서는 안 됩니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

비만을 직접 대상으로 Pentobarbital의 치료 효과를 평가한 문헌은 없습니다. 아래는 검토된 문헌 중 일부이며, 모두 Pentobarbital을 실험 도구로 사용했습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [17469936](https://pubmed.ncbi.nlm.nih.gov/17469936/) | 2007 | RCT | Exp Clin Psychopharmacol | 건강한 성인에서 d-암페타민과 모다피닐의 행동·주관적 효과 비교 (Pentobarbital 평가 아님) |
| [34072024](https://pubmed.ncbi.nlm.nih.gov/34072024/) | 2021 | 전임상 | Molecules | 브라질너트 종자 추출물이 생쥐에서 불안 유사 행동·지질·과체중을 감소시켰고, Pentobarbital 유도 수면을 증강 |
| [19321699](https://pubmed.ncbi.nlm.nih.gov/19321699/) | 2009 | 전임상 | Am J Physiol Regul Integr Comp Physiol | 고지방식 토끼에서 신장 교감신경 자극 반응 변화 (Pentobarbital 마취 하 실험) |
| [16914422](https://pubmed.ncbi.nlm.nih.gov/16914422/) | 2006 | 전임상 | Am J Physiol Regul Integr Comp Physiol | 어린 Zucker 쥐에서 교감신경 반응성과 인슐린 저항성의 연관 (Pentobarbital 마취 하 실험) |
| [9145938](https://pubmed.ncbi.nlm.nih.gov/9145938/) | 1997 | 전임상 | Physiol Behav | 쥐의 시상하부 복내측핵 병변이 식후 열 발생을 감소시킴 |
| [34445005](https://pubmed.ncbi.nlm.nih.gov/34445005/) | 2021 | 연구 | Nutrients | 가르시니아 캄보지아 껍질 추출물이 Pentobarbital 유도 수면 시험에서 각성 효과를 보임 |
| [39563316](https://pubmed.ncbi.nlm.nih.gov/39563316/) | 2024 | 전임상 | Cardiovasc Diabetol | 리폭신 A4가 당뇨병 관련 심장 기능 이상에서 심장 리모델링과 기능을 개선 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198802975 | 엔토발주100밀리그램(펜토바르비탈나트륨) | 무색 액이 든 무색 투명한 앰플제 | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198802975/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-pentobarbital-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Pentobarbital의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040700]펜토바르비탈나트륨 | 1 |
| 업체 | 한림제약(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-pentobarbital-1 -->

## 안전성 고려사항

**약물 상호작용**: 데이터에서 총 100건의 상호작용이 확인되었습니다. 이 중 주요 항목은 다음과 같습니다.
- **중대(Major)**: Morphine
- **중등도(Moderate)**: Doxycycline, Hydrocortisone, Dexamethasone, Betamethasone, Triamcinolone, Bupropion, Aprepitant, Metronidazole, Canagliflozin, Saxagliptin, Linagliptin, Dronabinol, Nabilone, Eliglustat, Cholecalciferol, Calcifediol, Calcitriol
- **경미(Minor)**: Pyridoxine, Cimetidine

그 밖의 경고 및 금기 정보는 허가사항을 참조하세요.

## 다른 예측 적응증 요약

비만 외에 TxGNN이 예측한 다른 적응증도 근거는 약합니다.

| 순위 | 예측 적응증 | 근거 수준 | 비고 |
|------|-----------|---------|------|
| 2 | 조증 양극성 정동장애 | L5 | 1960년대 증례 보고만 있으며, 조증 환자의 진정에 관한 비특이적 사용 기록임 |
| 6 | 주요 정동장애 | L5 | 간접 근거뿐이며, 약물 선호도 연구는 남용 가능성을 다룸 |
| 3, 4, 5, 7, 8, 9 | 비타민 과다증, 16p11.2 미세결실 증후군, 안구격리증(폐기된 항목), 전비증, 단일유전자 비만, 발모벽 | L5 | 문헌과 임상시험 모두 없음 |

## 결론 및 다음 단계

**결정: Hold**

**사유:**
비만에 대한 직접적인 임상시험이나 치료 효과를 평가한 문헌이 없으며, 검토된 문헌에서 Pentobarbital은 동물 실험의 마취제로만 쓰였습니다. 바르비투르산계 약물의 진정·체중 증가 가능성과 약물 상호작용 100건, 의존성 위험을 고려하면 재창출을 진행할 근거가 부족합니다.

**진행하려면 필요한 것:**
- 허가 적응증 본문 확보 (MFDS 허가사항 PDF 내려받기 및 분석)
- 경고·금기 등 허가사항 안전성 정보 확보
- 작용 기전(MOA) 데이터 확보 (DrugBank 조회)
- 비만에 대한 Pentobarbital의 직접적인 전임상 또는 임상 근거 확보
- 한국 시판 상태(취소 여부) 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL448 (pentobarbital): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL448) |
| 2026-12-01 | „주사용 앰플제로 허가된“ → 허가 자료의 제품 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

