---
layout: default
title: Vecuronium Bromide
parent: 모델 예측만 (L5)
nav_order: 1074
evidence_level: L5
indication_count: 2
drugbank_id: DB01339
monitor_inn: "Vecuronium"
predicted_indications: ["insomnia (disease)", "irritable bowel syndrome"]
last_modified_at: 2026-12-20
description: "Vecuronium Bromide: 예측 신규 적응증 불면증 (insomnia (disease)) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Vecuronium Bromide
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

## Vecuronium Bromide: 불면증 (insomnia (disease))
{: .text-alpha }

## 한 문장 요약

Vecuronium Bromide는 마취 및 중환자 치료 환경에서 사용되는 비탈분극성 신경근 차단제입니다.
TxGNN 모델은 **불면증(insomnia (disease))**에 효과가 있을 수 있다고 예측했지만, 이 예측을 직접 뒷받침하는 임상시험이나 문헌은 확인되지 않았습니다.
관련성이 낮은 소아 약동학 연구 **1건**만 검색되었으며, 약리학적으로도 타당성이 낮아 보류를 권장합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198900195/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201403443/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199100162/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201206851/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201403444/EE) |
| 예측 신규 적응증 | 불면증 (insomnia (disease)) |
| TxGNN 예측 점수 | 0.9934 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 |
| 허가증 수 | 5건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Vecuronium Bromide 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “베쿠로늄은 이 계열 약물(쿠라레 유사)의 특징적인 약리 작용을 모두 지닌 비탈분극성 신경근 차단제이다. 이는 운동 종판에서 콜린성 수용체에 대해 경쟁함으로써 작용한다.” 영어 원문: "Vecuronium is a nondepolarizing neuromuscular blocking agent possessing all of the characteristic pharmacological actions of this class of drugs (curariform). It acts by competing for cholinergic receptors at the motor end-plate." ([DailyMed: vecuronium bromide prescribing information, Phlow Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b012b1b1-9e59-4525-8f4d-dae98344d15f), 버전 2026-10-23; 확인일 2026-12-20). 다만 알려진 약리 정보에 따르면 vecuronium은 신경근접합부의 니코틴성 아세틸콜린 수용체를 길항하여 골격근을 이완시키는 약물입니다.

이 약은 진정, 수면 유도 등 중추신경계 작용이 알려져 있지 않으며 혈액-뇌 장벽도 의미 있게 통과하지 못합니다. 따라서 신경근 차단이 수면 시작이나 유지를 개선한다고 볼 만한 기전적 경로가 없습니다. 오히려 진정 없이 근육만 마비되면 마취 중 각성(awareness under paralysis)이라는 심각한 환자 안전 문제가 생길 수 있습니다.

TxGNN 점수가 높게 나왔지만, 이는 네트워크 기반 예측의 산물일 가능성이 크고 약리학적 근거로는 지지되지 않습니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT01431326](https://clinicaltrials.gov/study/NCT01431326) | 해당 없음 | 완료 | 3520 | 표준 진료로 투여되는 소아 대상 미연구 약물의 약동학 조사. 불면증 평가 변수가 없어 효능 근거로 볼 수 없음 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198900195 | 베카론주(베쿠로늄브롬화물) | [바이알] 투명색 바이알에 충진된 흰색 분말 | 이연제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198900195/EE) | 유효 |
| 199100162 | 베카론주10밀리그램(베쿠로늄브롬화물) | 흰색 동결건조 분말이 들어있는 무색투명한 바이알 주사제 | 이연제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199100162/EE) | 유효 |
| 201206851 | 베로늄주10mg(브롬화베쿠로니움)(수출용) | 백색의 결정성 가루 또는 덩어리가 무색 투명한 바이알에 든 쓸 때 녹여… | 대한뉴팜(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201206851/EE) | 유효 |
| 201403443 | 베크론주사4밀리그램(베쿠로늄브롬화물)(수출용) | 흰색의 결정성 가루 또는 덩어리가 든 무색 투명한 바이알 | 명문제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201403443/EE) | 유효 |
| 201403444 | 베크론주사10밀리그램(베쿠로늄브롬화물)(수출용) | 흰색의 결정성 가루 또는 덩어리가 든 무색 투명한 바이알 | 명문제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201403444/EE) | 유효 |

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
불면증을 직접 다룬 임상시험이나 문헌이 없어 근거 수준은 L5입니다. 진정 작용이 없는 신경근 차단제를 불면증에 쓰는 것은 약리학적으로 타당하지 않고 환자 안전상 위험합니다.

**진행하려면 필요한 것:**
- 작용 기전(MOA) 데이터 보완
- 허가사항(경고, 금기) 확보 및 분석
- 불면증에 대한 기전적 연결고리를 보여주는 전임상 또는 임상 근거
- 이러한 근거가 없다면 이 예측은 추가 개발 대상에서 제외하는 것이 바람직함

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: vecuronium bromide prescribing information, Phlow Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b012b1b1-9e59-4525-8f4d-dae98344d15f) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

