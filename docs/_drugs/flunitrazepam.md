---
layout: default
title: Flunitrazepam
parent: 모델 예측만 (L5)
nav_order: 355
evidence_level: L5
indication_count: 8
monitor_inn: "FLUNITRAZEPAM"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "anxiety", "anxiety disorder", "alcohol withdrawal delirium", "agoraphobia", "benign paroxysmal torticollis of infancy", "atrophoderma vermiculata"]
last_modified_at: 2026-11-24
description: "Flunitrazepam: 예측 신규 적응증 편두통 (migraine disorder) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Flunitrazepam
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

## Flunitrazepam: 벤조디아제핀계 GABA-A 수용체 조절제 → 편두통 (migraine disorder)
{: .text-alpha }

## 한 문장 요약

Flunitrazepam은 GABA-A 수용체의 벤조디아제핀 결합 부위에 작용하는 벤조디아제핀계 약물입니다.
TxGNN 모델은 **편두통(migraine disorder)**에 효과가 있을 수 있다고 예측하지만, 이 예측을 직접 뒷받침하는 임상시험과 문헌은 **0건**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198301310/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198501814/EE) |
| 예측 신규 적응증 | 편두통 (migraine disorder) |
| TxGNN 예측 점수 | 0.9971 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Flunitrazepam의 작용 기전(비공식 번역): “GABA-A 수용체; 음이온 채널 양성 알로스테릭 조절제”. 영어 원문: "GABA-A receptor; anion channel positive allosteric modulator" ([ChEMBL CHEMBL13280 (flunitrazepam): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL13280), CC BY-SA 3.0; 확인일 2026-11-19). 다만 약리학 자료에 따르면 flunitrazepam은 GABA-A 수용체의 α1, α2, α3, α5 소단위에 작용합니다. GABA 신경 억제를 강화하면 신경 흥분성이 낮아지므로, 편두통에도 간접적으로 관련될 가능성은 이론적으로 있습니다.

그러나 이는 가능성 있는 추정일 뿐 입증된 것이 아닙니다. 편두통과 flunitrazepam을 연결하는 임상시험이나 문헌이 없고, 벤조디아제핀은 표준 편두통 치료제도 아닙니다. 이 예측은 TxGNN 점수에만 근거합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198301310 | 라제팜정(플루니트라제팜) | 백색의 원형 정제 | 환인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198301310/EE) | 유효 |
| 198501814 | 루나팜정(플루니트라제팜) | 흰색의 원형 정제 | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198501814/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-flunitrazepam-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Flunitrazepam의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M088375]플루니트라제팜 | 2 |
| 업체 | 환인제약(주) | 1 |
| 업체 | 명인제약(주) | 1 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-flunitrazepam-1 -->

## 안전성 고려사항

- **약물 상호작용(약리학 표적)**: GABA-A 수용체 α1, α2, α3, α5 소단위에 결합합니다. 중추신경 억제 작용이 있는 다른 약물과 병용할 때 주의가 필요합니다.
- **남용 가능성**: 편두통 외 다른 예측 질환의 문헌에서 반복적으로 보고된 바에 따르면 flunitrazepam은 남용 가능성이 높고, 기억 장애(전향성 기억상실), 정신운동 장애, 역설 반응, 알코올과의 상가 작용이 보고되어 있습니다.

허가사항의 경고 및 금기는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
편두통 예측은 TxGNN 점수만 높을 뿐, 직접 연구가 전혀 없어 근거 수준이 L5입니다. 벤조디아제핀은 표준 편두통 치료가 아니며 의존성과 남용 위험도 큽니다.

**진행하려면 필요한 것:**
- 편두통에서 flunitrazepam 또는 GABA-A 조절의 효과를 보여주는 전임상 또는 임상 연구
- 상세한 약물 작용 기전(MOA) 데이터
- 허가사항(경고, 금기)의 전체 내용 확보
- 의존성, 남용, 호흡억제 위험을 고려한 위험-이익 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL13280 (flunitrazepam): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL13280) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

