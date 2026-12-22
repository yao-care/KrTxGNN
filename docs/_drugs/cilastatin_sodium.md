---
layout: default
title: Cilastatin Sodium
parent: 모델 예측만 (L5)
nav_order: 249
evidence_level: L5
indication_count: 8
drugbank_id: DB01597
monitor_inn: "Cilastatin"
predicted_indications: ["staphylococcus aureus infection", "chronic rhinosinusitis", "chronic ethmoidal sinusitis", "sinusitis", "paranasal sinus neoplasm (disease)", "paratyphoid fever", "diffuse scleroderma", "salmonellosis"]
last_modified_at: 2026-12-20
description: "Cilastatin Sodium: 예측 신규 적응증 황색포도알균 감염 (staphylococcus aureus infection) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Cilastatin Sodium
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

## Cilastatin Sodium: 황색포도알균 감염 (staphylococcus aureus infection)
{: .text-alpha }

## 한 문장 요약

Cilastatin Sodium은 카바페넴계 항생제 이미페넴과 함께 복합제로 쓰이며, 이미페넴이 신장에서 분해되는 것을 막는 신장 디하이드로펩티다제-I 억제제입니다.
TxGNN 모델은 **황색포도알균 감염(staphylococcus aureus infection)**에 효과가 있을 수 있다고 예측하지만, 이 예측 대상 질환을 직접 연구한 근거는 확인되지 않아 근거 수준은 **L5**입니다.
항균 효과는 이미페넴에서 나오는 것으로 보이며, 시니라스타틴 단독 재창출로 보기는 어렵습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200201807/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200100265/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200100266/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200400453/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200606747/EE);  |
| 예측 신규 적응증 | 황색포도알균 감염 (staphylococcus aureus infection) |
| TxGNN 예측 점수 | 0.9994 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 10건 / 전체 13건) |
| 허가증 수 | 13건 (유효 10건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Cilastatin Sodium의 작용 기전(비공식 번역): “신장 디펩티다아제 억제제”. 영어 원문: "Renal dipeptidase inhibitor" ([ChEMBL CHEMBL766 (cilastatin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL766), CC BY-SA 3.0; 확인일 2026-12-20). 알려진 정보에 따르면 Cilastatin은 항균제가 아니라 신장 디하이드로펩티다제-I 억제제이며, 이미페넴과 함께 투여되어 이미페넴의 신장 분해를 막는 역할을 합니다.

따라서 황색포도알균에 대한 활성은 이미페넴에서 비롯된 것으로 보는 것이 타당합니다. TxGNN의 높은 점수는 이미페넴/실라스타틴 복합제와 세균 감염의 연관성을 반영했을 가능성이 크며, Cilastatin 자체의 독립적인 기전적 기여는 확인되지 않습니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT01356472](https://clinicaltrials.gov/study/NCT01356472) | Phase 4 | 불명 | 60 | 인공호흡기 관련 폐렴 환자에서 메티실린 내성 황색포도알균(MRSA)에 대한 리네졸리드 단독 또는 카바페넴 병용 평가. 카바페넴이 이미페넴/실라스타틴인지 불분명하며 결과 없음 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [3460521](https://pubmed.ncbi.nlm.nih.gov/3460521/) | 1986 | 임상 연구 | Antimicrob Agents Chemother | 이미페넴-실라스타틴을 MSSA·MRSA 감염 23명에서 효능·독성 평가 |
| [3890534](https://pubmed.ncbi.nlm.nih.gov/3890534/) | 1985 | 임상 연구 | Am J Med | 중등도~중증 연부조직 감염 243명에서 이미페넴/실라스타틴 평가, 황색포도알균이 가장 흔한 균 |
| [3859210](https://pubmed.ncbi.nlm.nih.gov/3859210/) | 1985 | 임상 연구 | Am J Med | 심내막염 17명에서 이미페넴/실라스타틴 효능 평가 |
| [33020155](https://pubmed.ncbi.nlm.nih.gov/33020155/) | 2020 | 증례 논평 | Antimicrob Agents Chemother | 난치성 MRSA 감염에 이미페넴/실라스타틴+포스포마이신 병용 사례 |
| [22196394](https://pubmed.ncbi.nlm.nih.gov/22196394/) | 2012 | Review | Int J Antimicrob Agents | MRSA 병인, 치료, 내성에 관한 종설 |
| [8228122](https://pubmed.ncbi.nlm.nih.gov/8228122/) | 1993 | RCT | J Hepatol | 식도정맥류 경화요법 후 감염 예방에서 이미페넴/실라스타틴 vs 대조군 |
| [28052987](https://pubmed.ncbi.nlm.nih.gov/28052987/) | 2017 | 기초 연구 | J Am Soc Nephrol | 메갈린 차단을 통한 Cilastatin의 약물 유발 신독성 억제 |

위 문헌은 대부분 이미페넴/실라스타틴 복합제 또는 다른 항생제를 다룬 것이며, Cilastatin 단독의 황색포도알균 감염 효과를 직접 검증한 연구는 아닙니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200100265 | 프리페넴주250밀리그램(수출명:CHOONGWAEPREPENEMINJ.250mg) | 백색 또는 미황색의 가루가 든 주사제 | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200100265/EE) | 유효 |
| 200100266 | 프리페넴주500밀리그램(수출명:CHOONGWAEPREPENEMINJ.500mg) | 백색 또는 미황색의 가루가 든 주사제 | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200100266/EE) | 유효 |
| 200400453 | 실라페넴주500밀리그램 | 백색 또는 미황색의 가루가 든 무색투명한 바이알 | 제일약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200400453/EE) | 유효 |
| 200606747 | 티펨주500밀리그람 | 흰색 또는 연한 노란색 가루가 바이알에 든 주사제 | 명문제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200606747/EE) | 유효 |
| 200703652 | 자니심주사(수출용) | 백색-미황색의 가루가 들어있는 무색 투명한 바이알 | 천우신약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200703652/EE) | 유효 |

위 표는 허가 13건 중 5건입니다.

<!-- licenses:end -->

모든 허가는 이미페넴과의 복합제 허가이며, 전체 10건 중 유효 3건, 취소 3건입니다.

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
황색포도알균 감염을 Cilastatin 단독으로 직접 연구한 임상시험이나 문헌이 없어 근거 수준은 L5입니다. 관련 문헌의 항균 효과는 이미페넴에서 비롯되므로 Cilastatin의 재창출 근거로 삼기 어렵습니다.

**진행하려면 필요한 것:**
- Cilastatin 단독의 항균 또는 병용 상승 효과를 검증하는 전임상 연구
- 상세한 약물 작용 기전(MOA) 데이터 확보
- 허가사항(경고, 금기) 확인 및 안전성 검토

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL766 (cilastatin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL766) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

