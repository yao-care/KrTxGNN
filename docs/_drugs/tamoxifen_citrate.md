---
layout: default
title: Tamoxifen Citrate
parent: 모델 예측만 (L5)
nav_order: 983
evidence_level: L5
indication_count: 3
drugbank_id: DB00675
monitor_inn: "Tamoxifen"
predicted_indications: ["mammary Paget disease", "Ehrlich tumor carcinoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
last_modified_at: 2026-12-20
description: "Tamoxifen Citrate: 예측 신규 적응증 유방 파제트병 (mammary Paget disease) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Tamoxifen Citrate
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

## Tamoxifen Citrate: 유방 파제트병 (mammary Paget disease)
{: .text-alpha }

## 한 문장 요약

Tamoxifen Citrate는 에스트로겐 수용체 조절제 계열의 약물입니다.
TxGNN 모델은 **유방 파제트병(mammary Paget disease)**에 효과가 있을 수 있다고 예측하지만, 이 질환 자체에서 타목시펜의 효능을 직접 검증한 연구는 없습니다.
현재 확인된 근거는 **1건의 임상시험**(타목시펜 복용 환자의 자궁내막 안전성 시험)과 **10편의 문헌**(대부분 증례 보고 및 질환 기술)이며, 근거 수준은 L5입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199403106/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199302443/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200402432/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199904114/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199203344/EE);  |
| 예측 신규 적응증 | 유방 파제트병 (mammary Paget disease) |
| TxGNN 예측 점수 | 0.9969 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 |
| 허가증 수 | 12건 (유효 11건, 취하·취소 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Tamoxifen Citrate 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “Tamoxifen은 에스트로겐 작용제/길항제이다. Tamoxifen은 에스트로겐 수용체 결합에 대해 에스트로겐과 경쟁하며, 이로 인해 유방 조직에서 에스트로겐 수용체 신호전달 의존성 성장이 감소할 수 있다. Tamoxifen은 마우스에 이종이식된 사람 유방암 세포주에 대해 항종양 활성을 나타내었다.” 영어 원문: "Tamoxifen is an estrogen agonist/antagonist. Tamoxifen competes with estrogen for binding to the estrogen receptor, which can result in a decrease in estrogen receptor signaling-dependent growth in breast tissue. Tamoxifen has demonstrated antitumor activity against human breast cancer cell lines xenografted in mice." ([DailyMed: Soltamox (tamoxifen citrate) prescribing information, Mayne Pharma](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6ff055-590c-41e6-9530-1fdf04cdbd02), 버전 2021-11-29; 확인일 2026-12-20). 알려진 정보에 따르면 타목시펜은 에스트로겐 수용체를 조절하는 약물로, 호르몬 수용체 양성 유방암에서 내분비 치료로 확립되어 있습니다.

유방 파제트병은 대개 기저의 상피내암(DCIS) 또는 침윤성 유방암과 동반됩니다. 따라서 타목시펜의 이득이 있다면 파제트병 자체에 대한 특이적 효과가 아니라, 동반된 유방 질환 치료를 통한 간접적 효과일 가능성이 높습니다.

검색된 문헌은 주로 증례 보고와 수술 관련 연구로, 타목시펜의 효능을 직접 평가한 것이 아닙니다. 일부 증례에서 타목시펜 반응이 언급되었으나(예: 광범위한 유두 파제트병 1건, 유방외 파제트병 1건) 근거로 삼기에는 매우 제한적입니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT00002920](https://clinicaltrials.gov/study/NCT00002920) | Phase 3 | 완료 | 313 | 타목시펜 치료 중인 폐경 후 유방암 환자(유두 파제트병 포함)에서 메드록시프로게스테론 vs 관찰의 자궁내막 병변 예방 효과. 타목시펜의 파제트병 효능 시험이 아니라 안전성 관련 시험 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [25759627](https://pubmed.ncbi.nlm.nih.gov/25759627/) | 2014 | 코호트(메타분석) | Breast Care | 파제트병에서 유방절제술 및 유방보존술 후 국소 재발률 분석 (재발률 20~40%) |
| [18288984](https://pubmed.ncbi.nlm.nih.gov/18288984/) | 2008 | Review | Current Medicinal Chemistry | 골소실 관련 질환 약물요법 리뷰. 파제트병과 직접 관련 낮음 |
| [1648987](https://pubmed.ncbi.nlm.nih.gov/1648987/) | 1991 | Review | British Journal of Surgery | 유두 파제트병 48명 분석. 타목시펜 치료는 1건 |
| [34463889](https://pubmed.ncbi.nlm.nih.gov/34463889/) | 2022 | 증례 보고 | Investigational New Drugs | 호르몬 수용체 양성 전이성 유방외 파제트병에서 타목시펜 치료 성공 사례 (유방 파제트병 아님) |
| [14965622](https://pubmed.ncbi.nlm.nih.gov/14965622/) | 2001 | 증례 보고 | Breast | 광범위한 유두 파제트병에서 타목시펜 반응 및 방사선 치료 병용 |
| [16277886](https://pubmed.ncbi.nlm.nih.gov/16277886/) | 2005 | 증례 보고 | Clinical Breast Cancer | 유방보존치료 후 국소 재발로 나타난 유두 파제트병 |
| [8955252](https://pubmed.ncbi.nlm.nih.gov/8955252/) | 1996 | 증례 보고 | The American Surgeon | 남성 유방 파제트병 증례 및 문헌 고찰 |
| [12924421](https://pubmed.ncbi.nlm.nih.gov/12924421/) | 2003 | 증례 보고 | Surgery Today | 파제트병 동반 양측 동시성 유방암 1례 |
| [19112575](https://pubmed.ncbi.nlm.nih.gov/19112575/) | 2009 | 증례 시리즈 | Archives of Gynecology and Obstetrics | 외음부 및 유방 파제트병과 동반 암 |
| [17319355](https://pubmed.ncbi.nlm.nih.gov/17319355/) | 2006 | 증례 시리즈 | Nigerian Journal of Clinical Practice | 나이지리아 환자 8명의 유두-유륜 파제트병 특징 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198801218 | 타목센정20밀리그램(타목시펜시트르산염)(수출명:Tamooex Tabs.20mg,XifenTabs.20mg,GyraxenTabs.20mg) | 백색의 원형 필림코팅제이다 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198801218/EE) | 유효 |
| 199203344 | 타모프렉스정10밀리그램(타목시펜시트르산염) | 백색의 정제 | (주)한독테바 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199203344/EE) | 유효 |
| 199302443 | 광동타목시펜정10밀리그램(타목시펜시트르산염) | 백색의 원형필름코팅정제 | 광동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199302443/EE) | 유효 |
| 199403106 | 타모프렉스정20밀리그램(타목시펜시트르산염) | 백색의 정제 | (주)한독테바 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199403106/EE) | 유효 |
| 199502076 | 광동타목시펜정20밀리그램(타목시펜시트르산염) | 이 약은 흰색의 원형 필름코팅정제 | 광동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199502076/EE) | 유효 |

위 표는 허가 12건 중 5건입니다.

<!-- licenses:end -->

위 표는 주요 5건이며, 이 외에 수출용 제품 등을 포함해 총 12건의 허가증이 있습니다.

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 호르몬 요법 (선택적 에스트로겐 수용체 조절제) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요. 자궁내막 이상 관련 시험(NCT00002920)이 있어 자궁내막 감시가 중요할 수 있음 |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 |

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

참고로, 이번에 확인된 임상시험(NCT00002920)은 타목시펜 복용 환자의 자궁내막 병변 예방을 다루고 있어, 자궁내막 관련 이상반응에 유의할 필요가 있음을 시사합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
유방 파제트병에서 타목시펜의 효능을 직접 평가한 임상시험이나 연구가 없고, 문헌은 대부분 증례 보고와 질환 기술에 그칩니다. 이 질환에서 기대되는 이득은 동반된 유방암 치료를 통한 간접적 효과일 가능성이 높아 모델 예측만으로는 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- 파제트병 환자를 대상으로 한 타목시펜의 관찰 연구 또는 임상시험
- 동반 유방암의 호르몬 수용체 상태에 따른 층화 분석
- 허가사항(경고, 금기, 적응증)의 확인 및 정리
- 상세한 약물 작용 기전(MOA) 데이터 보완
- 자궁내막 안전성 모니터링 계획 수립

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Soltamox (tamoxifen citrate) prescribing information, Mayne Pharma](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6ff055-590c-41e6-9530-1fdf04cdbd02) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Soltamox (tamoxifen citrate) prescribing information, Mayne Pharma](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6ff055-590c-41e6-9530-1fdf04cdbd02) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

