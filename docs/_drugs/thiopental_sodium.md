---
layout: default
title: Thiopental Sodium
parent: 모델 예측만 (L5)
nav_order: 1013
evidence_level: L5
indication_count: 8
drugbank_id: DB00599
monitor_inn: "Thiopental"
predicted_indications: ["trichotillomania", "Prinzmetal angina", "migraine disorder", "Tourette syndrome", "migraine with brainstem aura", "obsolete bundle branch block", "substance abuse/dependence", "nephrogenic syndrome of inappropriate antidiuresis"]
last_modified_at: 2026-12-20
description: "Thiopental Sodium: 예측 신규 적응증 발모벽 (trichotillomania) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Thiopental Sodium
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **8** 건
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

## Thiopental Sodium: 발모벽 (trichotillomania)
{: .text-alpha }

## 한 문장 요약

Thiopental Sodium은 GABA-A 수용체에 작용하는 바르비튜레이트계 주사제입니다.
TxGNN 모델은 **발모벽(trichotillomania)**에 효과가 있을 수 있다고 예측하지만, 현재 이 예측을 직접 지지하는 **임상시험은 0건, 문헌도 0편**입니다. 따라서 모델 예측 단계에 머물러 있습니다.

---

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200308471/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200109981/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198601870/EE) |
| 예측 신규 적응증 | 발모벽 (trichotillomania) |
| TxGNN 예측 점수 | 0.9995 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 3건 / 전체 3건) |
| 허가증 수 | 3건 (유효 3건) |
| 권장 결정 | Hold |

---

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Thiopental Sodium의 작용 기전(비공식 번역): “GABA-A 수용체; 음이온 채널 양성 알로스테릭 조절제”. 영어 원문: "GABA-A receptor; anion channel positive allosteric modulator" ([ChEMBL CHEMBL738 (thiopental sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL738), CC BY-SA 3.0; 확인일 2026-12-20). 일반적으로 thiopental은 GABA-A 수용체를 양성 조절하는 바르비튜레이트계 전신마취제로 알려져 있습니다.

발모벽은 주로 습관 반전 요법 같은 행동 치료와, 세로토닌·글루타메이트·도파민 경로에 작용하는 약물로 치료합니다. thiopental의 진정·GABA 작용과 발모벽 병태생리 사이에서 데이터가 뒷받침하는 기전적 연결고리는 확인되지 않았습니다.

TxGNN 점수는 높지만 이는 계산상의 예측일 뿐이며, 이를 확인해 줄 임상시험이나 문헌이 없습니다. 이 예측은 가설 수준으로만 보아야 합니다.

---

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

---

## 문헌 근거

현재 관련 문헌이 없습니다.

---

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198601870 | 펜토탈소디움0.5그램주(치오펜탈나트륨) | 황백색의 분말을 충진한 갈색 바이알 | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198601870/EE) | 유효 |
| 200109981 | 펜토탈소디움0.5그램주(치오펜탈나트륨)(영문: ThiopentalSodiumInj. 0.5g, PentotalSodiuminj. 0.5g) | 황백색의 분말을 충진한 갈색 바이알 | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200109981/EE) | 유효 |
| 200308471 | 펜토탈소디움주사0.25그램(치오펜탈나트륨) | 황백색의 분말을 충진한 갈색 바이알 | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200308471/EE) | 유효 |

<!-- licenses:end -->

---

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

---

## 결론 및 다음 단계

**결정: Hold**

**사유:**
발모벽에 대한 임상시험과 문헌이 모두 없고 기전적 근거도 확인되지 않아, 모델 예측만 존재하는 L5 단계입니다. 현재 데이터로는 재창출 개발을 진행할 근거가 부족합니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기 등 안전성 정보) 확보: 현재 한국 허가 문서에서 파싱되지 않음
- 상세한 약물 작용 기전(MOA) 데이터
- 발모벽과 thiopental을 직접 다룬 전임상 또는 임상 연구 근거
- 주사용 마취제라는 제형·투여 경로 특성이 발모벽 만성 치료에 적합한지에 대한 타당성 검토

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL738 (thiopental sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL738) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL738 (thiopental sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL738) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

