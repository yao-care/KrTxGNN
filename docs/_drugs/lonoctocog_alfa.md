---
layout: default
title: Lonoctocog Alfa
parent: 모델 예측만 (L5)
nav_order: 482
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Lonoctocog Alfa: 예측 신규 적응증 가성 폰빌레브란트병 (pseudo-von Willebrand disease) (근거 수준 L5). 기존 적응증: A형 혈우병 (혈액응고 제 8인자의 선천성 결핍) 성인 및 소아 환자에서의 - 출혈 억제 및 예방 - 출혈…"
monitor_inn: "LONOCTOCOG ALFA"
predicted_indications: ["pseudo-von Willebrand disease", "primary release disorder of platelets", "Glanzmann thrombasthenia", "Scott syndrome"]
---

# Lonoctocog Alfa
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **4** 건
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

## Lonoctocog alfa: 혈액응고인자 VIII 보충에서 가성 폰빌레브란트병으로
{: .text-alpha }

## 한 문장 요약

Lonoctocog alfa는 B 도메인이 제거된 단일 사슬 재조합 혈액응고인자 VIII(rFVIIIsc) 제제입니다. TxGNN 모델은 **가성 폰빌레브란트병(pseudo-von Willebrand disease)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 뒷받침하는 **임상시험과 문헌은 각각 0건**이며 예측 수준의 근거만 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | A형 혈우병 (혈액응고 제 8인자의 선천성 결핍) 성인 및 소아 환자에서의 - 출혈 억제 및 예방 - 출혈 예방 또는 빈도 감소를 위한 일상적인 예방요법 - 수술 전후 예방 (외과적 예방) 이 약은 본 빌레브란트 환자의 치료에는 사용되지 않는다. ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202000311/EE)) |
| 예측 신규 적응증 | 가성 폰빌레브란트병 (pseudo-von Willebrand disease) |
| TxGNN 예측 점수 | 0.9985 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Lonoctocog Alfa의 작용 기전(비공식 번역): “혈액응고인자 VIII 외인성 단백질”. 영어 원문: "Coagulation factor VIII exogenous protein" ([ChEMBL CHEMBL4594603 (lonoctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4594603), CC BY-SA 3.0; 확인일 2026-11-19). 알려진 정보에 따르면 Lonoctocog alfa는 재조합 단일 사슬 혈액응고인자 VIII로, 응고 경로에서 인자 IXa의 보조인자로 작용하여 인자 X 활성화를 돕습니다.

가성 폰빌레브란트병(혈소판형 VWD)은 혈소판 GPIbα의 기능 획득 결함으로 폰빌레브란트인자(VWF)와의 결합이 과도해지고, 고분자량 VWF 다량체가 소실되어 출혈 경향이 나타나는 질환입니다. 이 경우 인자 VIII 수치는 VWF 감소에 따라 이차적으로 경도 저하될 뿐이며, 인자 VIII 보충은 근본 결함인 혈소판 GPIbα 이상을 교정하지 못합니다.

따라서 기전상 연관성은 약하고 간접적입니다. 높은 예측 점수는 검증된 기전보다는 TxGNN 모델(딥러닝)이 관련 질환 간에 학습한 유사성을 반영했을 가능성이 크며, 생물학적 근거는 아닙니다.

같은 맥락에서 다른 예측 질환도 기전적 근거가 부족합니다.

| 순위 | 예측 질환 | TxGNN 점수 | 기전적 평가 |
|----|---------|----------|-----------|
| 2 | 혈소판 일차 분비 장애 | 0.9984 | 인자 VIII 보충은 혈소판 과립 분비 결함을 해결하지 못하며, 효과는 간접적이고 추측에 그침 |
| 3 | 글란츠만 혈소판무력증 | 0.9976 | 혈소판 응집 결함(αIIbβ3)을 교정하지 못해 뚜렷한 기전적 근거 없음 |
| 4 | 스콧 증후군 | 0.9944 | 인자 VIII가 텐아제 복합체의 구성 요소라는 이론적 연관은 있으나, 부족한 막 표면을 복원하지 못해 효과 가능성이 낮음 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202000311 | 앱스틸라주[로녹토코그알파(혈액응고인자VIII, 유전자재조합)] | 흰색 또는 연노란색의 동결건조 분말이 무색투명한 바이알에 든 주사제로,… | 씨에스엘코리아(유) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202000311/EE) | 유효 |

<!-- licenses:end -->

## 결론 및 다음 단계

**결정: Hold**

**사유:**
임상시험과 문헌 근거가 전혀 없고 모델 예측만 있는 L5 수준입니다. 또한 인자 VIII 보충이 예측 질환들의 근본 결함(혈소판 기능 또는 VWF-GPIbα 상호작용 이상)을 교정하지 못한다는 점에서 기전적 타당성도 낮습니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기, 적응증)의 확보 및 분석 (식약처 의약품안전나라에서 허가사항 문서 확인)
- 약물의 상세 작용 기전 데이터 (DrugBank 조회)
- 가성 폰빌레브란트병 등 예측 질환에서 인자 VIII 보충의 효과를 평가한 임상 또는 전임상 근거
- 예측 질환별 표준 치료와의 비교 및 투여 경로 적합성 평가

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL4594603 (lonoctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4594603) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

