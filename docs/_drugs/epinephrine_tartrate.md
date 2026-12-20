---
layout: default
title: Epinephrine Tartrate
parent: 모델 예측만 (L5)
nav_order: 410
evidence_level: L5
indication_count: 3
drugbank_id: DB00668
monitor_inn: "Epinephrine"
predicted_indications: ["obstructive lung disease", "Rienhoff syndrome", "respiratory malformation"]
last_modified_at: 2026-12-20
description: "Epinephrine Tartrate: 예측 신규 적응증 폐쇄성 폐질환 (obstructive lung disease) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Epinephrine Tartrate
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **3** 건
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

## Epinephrine Tartrate: 폐쇄성 폐질환 (obstructive lung disease)
{: .text-alpha }

## 한 문장 요약

Epinephrine Tartrate는 비선택적 아드레날린 작용제로, 기관지 평활근 이완과 점막 부종 감소 작용을 가진 약물입니다.
TxGNN 모델은 **폐쇄성 폐질환(obstructive lung disease)**에 효과가 있을 수 있다고 예측하며, 이 질환을 직접 다룬 **임상시험 13건**과 **문헌 20편**이 검토되었습니다. 다만 이 중 천식 환자를 대상으로 한 Phase 3 시험이 일부 있어 근거는 비교적 풍부한 편입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201708377/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201708378/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198400285/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196900031/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202103993/EE);  |
| 예측 신규 적응증 | 폐쇄성 폐질환 (obstructive lung disease) |
| TxGNN 예측 점수 | 0.9971 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 |
| 허가증 수 | 최소 20건 (목록이 일부만 표시되었을 수 있음) |
| 권장 결정 | Proceed with Guardrails |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Epinephrine Tartrate 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “에피네프린은 알파 및 베타 아드레날린 수용체 모두에 작용한다. 에피네프린은 알파 아드레날린 수용체에 대한 작용을 통해 아나필락시스 중에 발생하는 혈관 확장 및 혈관 투과성 증가를 감소시키는데, 이러한 혈관 확장 및 혈관 투과성 증가는 혈관 내 체액량 손실과 저혈압을 초래할 수 있다.” 영어 원문: "Epinephrine acts on both alpha and beta-adrenergic receptors. Through its action on alpha-adrenergic receptors, epinephrine lessens the vasodilation and increased vascular permeability that occurs during anaphylaxis, which can lead to loss of intravascular fluid volume and hypotension." ([DailyMed: Auvi-Q (epinephrine) prescribing information, kaleo, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6180fb40-7fca-4602-b3da-ce62b8cd2470), 버전 2026-11-18; 확인일 2026-12-20). 알려진 약리학에 따르면 epinephrine은 베타-2 수용체 자극으로 기관지 평활근을 이완시켜 기도 저항을 낮추고, 알파-1 자극으로 점막 부종과 기관지 혈관 충혈을 줄입니다.

이러한 작용은 천식, 세기관지염 등 가역적 기도 폐쇄 상태의 병태생리와 직접 맞닿아 있습니다. 실제로 epinephrine 흡입제(E004)가 천식 환자에서 연구되었고, 영유아 세기관지염에서도 여러 시험이 진행되었습니다. 따라서 이 예측은 완전히 새로운 재창출이라기보다 이미 연구된 사용 방향에 가깝습니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT01460511](https://clinicaltrials.gov/study/NCT01460511) | Phase 3 | 완료 | 70 | 소아(4~11세) 천식에서 epinephrine 흡입 에어로졸(E004) vs 위약, 4주 이중맹검 |
| [NCT01476904](https://clinicaltrials.gov/study/NCT01476904) | Phase 3 | 완료 | 208 | 천식 환자에서 E004의 3개월 안전성 연장 시험 |
| [NCT01737905](https://clinicaltrials.gov/study/NCT01737905) | Phase 3 | 완료 | 28 | 소아 천식에서 E004 단회 투여 교차 시험 |
| [NCT03567473](https://clinicaltrials.gov/study/NCT03567473) | Phase 3 | 완료 | 864 | 영아 세기관지염에서 epinephrine+dexamethasone vs 위약, 입원율 비교 |
| [NCT01705964](https://clinicaltrials.gov/study/NCT01705964) | Phase 4 | 완료 | 49 | 소아 중증 천식 악화에서 근주 epinephrine 보조요법 |
| [NCT03614273](https://clinicaltrials.gov/study/NCT03614273) | 해당 없음 | 완료 | 60 | 세기관지염에서 3% 고장성 식염수 vs 분무 아드레날린 |
| [NCT01834820](https://clinicaltrials.gov/study/NCT01834820) | Phase 4 | 완료 | 120 | 세기관지염에서 epinephrine, dexamethasone, 고장성 식염수 병용 파일럿 |
| [NCT00622817](https://clinicaltrials.gov/study/NCT00622817) | 해당 없음 | 완료 | 65 | 세기관지염에서 아드레날린 흡입 vs 비강 충혈제거 점비액 |
| [NCT00817466](https://clinicaltrials.gov/study/NCT00817466) | Phase 4 | 불명 | 500 | 0~12개월 급성 세기관지염의 최적 흡입 치료 비교 |
| [NCT01255709](https://clinicaltrials.gov/study/NCT01255709) | Phase 2 | 완료 | 24 | 건강 성인에서 E004의 약동학 (효능 시험 아님) |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [33893229](https://pubmed.ncbi.nlm.nih.gov/33893229/) | 2021 | 네트워크 메타분석 | Pediatrics | 급성기 세기관지염 중재들의 비교 효능 분석 |
| [21678340](https://pubmed.ncbi.nlm.nih.gov/21678340/) | 2011 | Review | Cochrane Database Syst Rev | 세기관지염에서 epinephrine 효과 체계적 고찰 |
| [14974006](https://pubmed.ncbi.nlm.nih.gov/14974006/) | 2004 | Review | Cochrane Database Syst Rev | 세기관지염에서 epinephrine, 기관지확장제의 단기 이득 |
| [35093318](https://pubmed.ncbi.nlm.nih.gov/35093318/) | 2022 | 무작위 시험 | J Pediatr | 중환자실 세기관지염에서 코르티코스테로이드와 흡입 epinephrine 병용 |
| [35953216](https://pubmed.ncbi.nlm.nih.gov/35953216/) | 2022 | Review | Emerg Med Clin North Am | 응급실에서의 천식 및 COPD 악화 평가와 관리 |
| [30488718](https://pubmed.ncbi.nlm.nih.gov/30488718/) | 2019 | Review | Expert Rev Respir Med | 라세미 epinephrine 등 소아 세기관지염 치료 전략 |
| [16855963](https://pubmed.ncbi.nlm.nih.gov/16855963/) | 2006 | Review | Cochrane Database Syst Rev | 세기관지염에서 기관지확장제 |
| [21157348](https://pubmed.ncbi.nlm.nih.gov/21157348/) | 2011 | Review | Curr Opin Pediatr | 세기관지염 치료 최신 동향, 확실한 경과 개선 치료는 없음 |
| [11940264](https://pubmed.ncbi.nlm.nih.gov/11940264/) | 2002 | Review | Crit Care | 중증 천식 임상 고찰 |
| [33446622](https://pubmed.ncbi.nlm.nih.gov/33446622/) | 2020 | Review | Med Lett Drugs Ther | 천식 치료 약물 개관 |

## 한국 시판 정보

허가증은 최소 20건이며 아래는 일부 목록입니다. 허가 적응증 텍스트는 자료에 기록되어 있지 않아 제품 정보만 표시합니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 196900031 | 대한에피네프린주사액 | 무색의 투명한 액이 갈색의 앰플에 든 주사제 | 대한약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196900031/EE) | 유효 |
| 197200086 | 보스민액(에피네프린) | 무색-미황색이 액체 | 제일약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197200086/EE) | 유효 |
| 197900442 | 휴온스리도카인염산염수화물-에피네프린주(1:100,000)[수출명:메디카인주(1:100,000),MEDICAINEINJ.2%(1:100,000),… | 무색 투명한 액체가 충진된 무색의 카트리지식 앰플 | (주)휴온스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197900442/EE) | 유효 |
| 198100130 | 유한2%염산리도카인.에피네프린주사(1:100000)[군납명:염산리도카인2%에리네프린주사(1:100,000)][수출명:에피카인주사(1:100,00… | 무색 투명한 액체가 충진된 무색의 카트리지식 앰플 | (주)유한양행 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198100130/EE) | 유효 |
| 198400285 | 제일에피네프린주사액 | 무색의 투명한 액이 든 갈색 투명한 앰플주사제. 이 약은 공기 또 는 빛… | (주)제일제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198400285/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Proceed with Guardrails**

**사유:**
천식 환자를 대상으로 한 완료된 Phase 3 시험(E004)과 세기관지염 관련 Phase 3 시험이 있어 이 방향을 지지하는 근거가 있습니다. 다만 허가 적응증, 작용 기전, 안전성 정보가 이번 자료에 비어 있어 조건부 진행이 적절합니다.

**진행하려면 필요한 것:**
- 허가사항 PDF에서 경고 및 금기 확인 (필수)
- DrugBank에서 작용 기전 데이터 보충
- 투여 경로 검토: 국내 허가 제형은 주사제이며, 연구된 흡입 제형은 국내 허가 제형이 아님
- 대상 질환 범위 명확화: 천식과 세기관지염은 근거 수준이 서로 다르며, 세기관지염 관련 Cochrane 고찰은 효과가 제한적임을 시사함

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Auvi-Q (epinephrine) prescribing information, kaleo, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6180fb40-7fca-4602-b3da-ce62b8cd2470) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Auvi-Q (epinephrine) prescribing information, kaleo, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6180fb40-7fca-4602-b3da-ce62b8cd2470) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

