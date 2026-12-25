---
layout: default
title: Diazepam
parent: 높은 근거 (L1-L2)
nav_order: 275
evidence_level: L2
indication_count: 10
monitor_inn: "Diazepam"
predicted_indications: ["insomnia (disease)", "cauda equina syndrome", "sleep disorder, initiating and maintaining sleep", "attention deficit hyperactivity disorder, inattentive type", "barbiturate abuse", "antidepressant type abuse", "hallucinogen abuse", "specific developmental disorder", "attention deficit-hyperactivity disorder", "obsolete neurogenic bladder (disease)"]
last_modified_at: 2026-12-24
description: "Diazepam: 예측 신규 적응증 불면증 (insomnia (disease)) (근거 수준 L2). 기존 적응증: 1. 신경증에서의 불안·긴장 2. 정신신체장애(소화기 질환, 순환기 질환, 자율신경실조증…"
---

# Diazepam
{: .fs-9 }

근거 수준: **L2** | 예측 적응증: **10** 건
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

## Diazepam: 불면증 (insomnia (disease))
{: .text-alpha }

## 한 문장 요약

Diazepam은 벤조디아제핀계 약물로, GABA-A 수용체의 억제성 신경전달을 강화하는 작용을 합니다.
TxGNN 모델은 **불면증(insomnia (disease))**에 효과가 있을 수 있다고 예측합니다.
이 예측을 직접 다룬 연구로는 불면증 외래환자 100명을 대상으로 diazepam과 lormetazepam을 7일간 이중맹검 비교한 시험(PMID 6113175)이 있으며, 근거 수준은 **L2**입니다. 등록된 임상시험은 없고, 문헌은 대부분 간접 근거입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 신경증에서의 불안·긴장 2. 정신신체장애(소화기 질환, 순환기 질환, 자율신경실조증, 갱년기장애)에서의 불안· 긴장·우울 3. 마취전 투약 4. 알코올 금단증상 5. 골격근경련 또는 결신발작(소발작) 간질의 치료 보조제 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198501812/EE)) |
| 예측 신규 적응증 | 불면증 (insomnia (disease)) |
| TxGNN 예측 점수 | 1.0000 |
| 근거 수준 | L2 |
| 한국 시판 현황 | 시판 중 (유효 허가 7건 / 전체 11건) |
| 허가증 수 | 11건 (유효 7건) |
| 권장 결정 | Proceed with Guardrails |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Diazepam 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “허가된 적응증에 대한 디아제팜의 작용기전은 GABA A 수용체의 벤조디아제핀 결합 부위에 결합함으로써 억제성 신경전달물질인 감마 아미노부티르산(GABA)의 작용을 증강시키는 것과 관련된 것으로 생각된다.” 영어 원문: "The mechanism of action of diazepam for the listed indications is thought to involve potentiation of gamma aminobutyric acid (GABA), an inhibitory neurotransmitter, resulting from binding at the benzodiazepine site of the GABA A receptor." ([DailyMed: Valium (diazepam) prescribing information, Waylis Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=260e2041-2bb3-482f-850e-b5d47a7bdbe6), 버전 2026-10-06; 확인일 2026-11-19). 다만 문헌에 따르면 diazepam은 GABA-A 수용체의 벤조디아제핀 결합 부위에 작용하는 양성 알로스테릭 조절제로, 억제성 신경전달을 강화해 진정·수면 유도 효과를 냅니다.

이는 수면 유도에 잘 알려진 기전이며, 벤조디아제핀계 약물은 단기 불면증에 임상적으로 사용되어 왔습니다. 따라서 이번 예측은 전혀 새로운 재창출이라기보다 기존 임상 사용에 가까운 방향입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [6113175](https://pubmed.ncbi.nlm.nih.gov/6113175/) | 1981 | 이중맹검 비교시험 | J Int Med Res | 불면증 외래환자 100명에서 lormetazepam 1 mg이 diazepam 5 mg보다 입면 시간 단축 등에서 유의하게 우수 |
| [39581171](https://pubmed.ncbi.nlm.nih.gov/39581171/) | 2024 | Review | Bioorg Chem | GABA-A 조절제(diazepam 포함)의 불면증·불안 등 신경계 질환 적용 고찰 |
| [31770357](https://pubmed.ncbi.nlm.nih.gov/31770357/) | 2019 | Review | Med Lett Drugs Ther | 카나비스 및 카나비노이드 관련 개요(간접 근거) |
| [23330992](https://pubmed.ncbi.nlm.nih.gov/23330992/) | 2013 | Review | Expert Opin Drug Metab Toxicol | 항불안제의 약동학 고찰(간접 근거) |
| [40583063](https://pubmed.ncbi.nlm.nih.gov/40583063/) | 2025 | Cohort | Cell Mol Biol Lett | 벤조디아제핀 및 Z-약물의 장기 사용과 유방암 악화 위험 연관 |
| [36692463](https://pubmed.ncbi.nlm.nih.gov/36692463/) | 2023 | Meta-analysis | Acta Pharm | 만성 질환 노인에서 진정제 치료의 용량·효과·이상반응 평가 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198501812 | 명인디아제팜정5밀리그램 | 미황색의 원형정제 | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198501812/EE) | 유효 |
| 198501813 | 명인디아제팜정10밀리그램 | 청색의 원형 정제 | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198501813/EE) | 유효 |
| 197900546 | 삼진디아제팜주 | 무색 또는 미황색의 액이 든 갈색앰플주사제 | 삼진제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197900546/EE) | 유효 |
| 197700525 | 대원디아제팜정2밀리그램(수출명:디아잠정2밀리그램)(수출명2:트레즈콘정2밀리그램) | 백색의 원형 정제 | 대원제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197700525/EE) | 유효 |
| 197700535 | 삼진디아제팜정2밀리그람 | 백색의 정제 | 삼진제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197700535/EE) | 유효 |

위 표는 허가 11건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-diazepam-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Diazepam의 자료에는 허가 11건이 있고, 그중 7건이 유효하며 4건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040102]디아제팜 | 7 |
| 업체 | 명인제약(주) | 3 |
| 업체 | 삼진제약(주) | 3 |
| 업체 | 대원제약(주) | 1 |
| 제형 구성 | 단일제 | 7 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 7건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-diazepam-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건의 상호작용이 확인되었습니다. 주요 항목은 다음과 같습니다.
  - 중대(Major): Morphine
  - 중등도(Moderate): Bupropion, Aprepitant, Omeprazole, Esomeprazole, Cimetidine, Clarithromycin, Cisapride, Clotrimazole, Miconazole, Dronabinol, Metoclopramide
  - 경미(Minor): Dexamethasone, Betamethasone, 제산제 계열(수산화알루미늄, 탄산칼슘, 마그네슘 제제 등)
- 문헌상 벤조디아제핀의 장기 사용은 의존성, 인지 저하, 낙상, 수면 구조 변화와 관련됩니다. 노인에서는 특히 주의가 필요합니다.

경고 및 금기 등 그 밖의 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Proceed with Guardrails**

**사유:**
불면증 환자에서 diazepam을 직접 평가한 이중맹검 비교시험이 있고 GABA-A 기전도 타당하지만, 위약 대조 Phase 3 시험은 없습니다. 의존성과 상호작용 위험이 있어 단기·제한적 사용 조건이 필요합니다.

**진행하려면 필요한 것:**
- 허가사항의 경고·금기 및 적응증 정보 확인
- 작용 기전(MOA) 데이터 보완
- 위약 대조 임상시험 등 직접 근거 확보
- 단기 사용 원칙, 노인 대상 주의, 의존성 및 병용약물(특히 아편계) 모니터링 계획 수립

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Valium (diazepam) prescribing information, Waylis Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=260e2041-2bb3-482f-850e-b5d47a7bdbe6) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 7건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

