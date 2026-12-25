---
layout: default
title: Doxazosin Mesylate
parent: 모델 예측만 (L5)
nav_order: 340
evidence_level: L5
indication_count: 2
drugbank_id: DB00590
monitor_inn: "Doxazosin"
predicted_indications: ["migraine disorder", "migraine with brainstem aura"]
last_modified_at: 2026-12-19
description: "Doxazosin Mesylate: 예측 신규 적응증 편두통 (migraine disorder) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Doxazosin Mesylate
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

## Doxazosin Mesylate: 편두통 (migraine disorder)
{: .text-alpha }

## 한 문장 요약

Doxazosin Mesylate는 선택적 알파-1 아드레날린 수용체 길항제 계열의 약물입니다.
TxGNN 모델은 **편두통(migraine disorder)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 지지하는 근거는 **임상시험 0건**과 **1997년 문헌 1편**(소규모 환자 10명의 경험을 다룬 글)뿐입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200612573/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200402698/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200501979/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200402566/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200404719/EE);  |
| 예측 신규 적응증 | 편두통 (migraine disorder) |
| TxGNN 예측 점수 | 0.9920 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 10건 / 전체 11건) |
| 허가증 수 | 11건 (유효 10건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Doxazosin Mesylate 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “양성 전립선 비대증(BPH) 빈뇨, 야간뇨, 약뇨, 배뇨지연 및 불완전 배뇨와 같은 양성 전립선 비대증(BPH)과 관련된 증상은 해부학적(정적) 요소와 기능적(동적) 요소의 두 가지 요소와 관련이 있다. 정적 요소는 부분적으로 전립선 기질 내 평활근 세포의 증식에 의해 유발되는 전립선 크기의 증가와 관련이 있다. […] 정상 인간 피험자를 대상으로 한 연구에서 독사조신은 페닐레프린(알파 1 작용제)의 승압 효과 및 노르에피네프린의 수축기 승압 효과에 경쟁적으로 길항하는 것으로 나타났다.” 영어 원문: "Benign Prostatic Hyperplasia (BPH) The symptoms associated with benign prostatic hyperplasia (BPH), such as urinary frequency, nocturia, weak stream, hesitancy, and incomplete emptying are related to two components, anatomical (static) and functional (dynamic). The static component is related to an increase in prostate size caused, in part, by a proliferation of smooth muscle cells in the prostatic stroma. […] Studies in normal human subjects have shown that doxazosin competitively antagonized the pressor effects of phenylephrine (an alpha 1 agonist) and the systolic pressor effect of norepinephrine." ([DailyMed: Cardura (doxazosin) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5e1f5e49-2da1-43ab-9795-228a8bcc5a82), 버전 2023-10-15; 확인일 2026-12-19). 일반적인 약물 계열 지식에 따르면 Doxazosin은 선택적 알파-1 아드레날린 수용체 길항제입니다. 알파-1 차단은 뇌혈관 긴장도와 교감신경 신호를 조절할 수 있으며, 두 요소 모두 편두통 병태생리에 관여하는 것으로 가정됩니다.

다만 이 기전적 연결은 큐레이션된 데이터가 아니라 계열 약리학에 근거한 추정입니다. 높은 예측 점수는 계산 모델의 결과이며 임상적 근거가 아닙니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [9074296](https://pubmed.ncbi.nlm.nih.gov/9074296/) | 1997 | Review | Headache | 일반 신경과 환자 10명에게 terazosin 또는 doxazosin을 투여한 결과, 1명을 제외하고 편두통 빈도 또는 중증도가 감소함. 다만 5명은 부작용으로 중단했고 심각한 이상반응은 보고되지 않음 |

이 문헌은 통제된 시험이 아니라 개인 경험을 바탕으로 한 소규모 보고이므로 근거 강도가 낮습니다. 편두통과 관련된 등록 임상시험은 현재 없습니다.

<!-- review:begin kr-lt-20261225-doxazosin_mesylate-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Doxazosin Mesylate을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00922506](https://clinicaltrials.gov/study/NCT00922506) | Combination Treatment With Doxazosin Plus TolterodineSR 2 mg Versus 4mg in Men With an Overactive Bladder (OAB) and Benign Prostatic Hyperplasia (BPH) | Phase 4 | Completed | 83 | Samsung Medical Center | 2009-05 – 2014-06 |
| [NCT00730418](https://clinicaltrials.gov/study/NCT00730418) | Effects of Chronic Use of Doxazosin in Men With Benign Prostatic Hyperplasia | N/A | Completed | 25 | Samsung Medical Center | 2007-01 – 2010-03 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-doxazosin_mesylate-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200000932 | 카딜정2밀리그램(독사조신메실산염) | 백색의 장방형 정제. | (주)바이넥스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200000932/EE) | 유효 |
| 200402566 | 카조라정2mg(독사조신메실산염) | 백색의 장방형 정제 | 미래바이오제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200402566/EE) | 유효 |
| 200402698 | 독시카민정(독사조신메실산염) | 백색의 장방형 정제 | (주)한국파비스제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200402698/EE) | 유효 |
| 200402842 | 위더스독사조신메실산염정2밀리그램 | 내수용 : 백색의 장방형 정제 수출용 : 흰색의 장방형 정제 | 위더스제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200402842/EE) | 유효 |
| 200404719 | 제뉴원독사조신메실산염정2밀리그램 | 흰색의 장방형 정제 | 주식회사제뉴원사이언스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200404719/EE) | 유효 |

위 표는 허가 11건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-doxazosin_mesylate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Doxazosin Mesylate의 자료에는 허가 11건이 있고, 그중 10건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M252421]독사조신메실산염 | 10 |
| 업체 | 비아트리스코리아(주) | 1 |
| 업체 | (주)한국파비스제약 | 1 |
| 업체 | 경동제약(주) | 1 |
| 업체 | 미래바이오제약(주) | 1 |
| 업체 | 주식회사제뉴원사이언스 | 1 |
| 업체 | 그 밖에 5종 | 5 |
| 제형 구성 | 단일제 | 10 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 10건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-doxazosin_mesylate-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
편두통에 대한 직접적인 임상시험이 없고, 유일한 문헌도 소규모 경험 보고 수준이어서 근거 수준은 L5로 판단됩니다. 높은 모델 점수만으로는 진행 근거가 부족합니다.

**진행하려면 필요한 것:**
- 편두통 예방 효과를 평가하는 대조 임상시험 또는 체계적 문헌고찰
- 상세한 약물 작용 기전(MOA) 데이터 확보
- 허가사항의 경고, 금기, 약물 상호작용 정보 확인 (편두통 환자에서의 저혈압·기립성 어지러움 등 부작용 부담 평가 포함)
- 한국 허가 적응증 원문(식약처 허가 문서) 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Cardura (doxazosin) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5e1f5e49-2da1-43ab-9795-228a8bcc5a82) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 10건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

