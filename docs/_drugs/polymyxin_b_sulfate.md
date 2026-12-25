---
layout: default
title: Polymyxin B Sulfate
parent: 모델 예측만 (L5)
nav_order: 758
evidence_level: L5
indication_count: 2
drugbank_id: DB00781
monitor_inn: "Polymyxin B"
predicted_indications: ["bronchitis", "laryngotracheitis"]
last_modified_at: 2026-12-19
description: "Polymyxin B Sulfate: 예측 신규 적응증 기관지염 (bronchitis) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Polymyxin B Sulfate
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

## Polymyxin B Sulfate: 기관지염 (bronchitis)
{: .text-alpha }

## 한 문장 요약

Polymyxin B Sulfate는 그람음성균의 외막을 파괴하는 폴리펩타이드 계열 항생제입니다.
TxGNN 모델은 **기관지염(bronchitis)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 검증한 임상시험은 없고 문헌 12편은 대부분 간접적인 자료입니다.
따라서 현재 근거 수준은 **L5(모델 예측 수준)**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199700846/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201501026/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199500503/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201109156/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199403245/EE);  |
| 예측 신규 적응증 | 기관지염 (bronchitis) |
| TxGNN 예측 점수 | 0.9987 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Polymyxin B Sulfate 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “폴리믹신 B 황산염은 Proteus 군을 제외한 거의 모든 그람음성 간균에 대해 살균 작용을 가진다. 폴리믹신은 세균 세포막의 투과성을 증가시켜 세포 사멸을 초래한다. 모든 그람양성균, 진균 및 그람음성 구균은 폴리믹신 B에 내성이 있다. 이 약물에 대해 FDA가 인정한 감수성 시험 기준 및 관련 시험 방법과 품질 관리 기준에 관한 구체적인 정보는 다음을 참조하라: https://www.fda.gov/STIC.” 영어 원문: "Polymyxin B sulfate has a bactericidal action against almost all gram-negative bacilli except the Proteus group. Polymyxins increase the permeability of the bacterial cell membrane leading to death of the cell. All gram-positive bacteria, fungi, and gram-negative cocci are resistant to polymyxin B. For specific information regarding susceptibility test criteria and associated test methods and quality control standards recognized by FDA for this drug, please see: https://www.fda.gov/STIC." ([DailyMed: Polymyxin B (polymyxin b sulfate) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=18daf0d1-b6f5-46f4-ab2f-01a594f3959c), 버전 2022-04-28; 확인일 2026-12-19). 일반적인 약리 지식에 따르면, Polymyxin B는 양이온성 폴리펩타이드 항생제로 그람음성균 외막의 지질다당류(LPS)에 결합해 막을 손상시킵니다. 이 때문에 다제내성 그람음성균(녹농균, 아시네토박터 바우마니 등)에 의한 세균성 기관지염·기관기관지염에서 구제 요법으로 쓰일 수 있다는 가설적 연결고리가 있습니다. 주로 흡입 제형이나 병용 요법으로 사용된 사례입니다.

반면 비감염성 만성 기관지염에서는 Polymyxin B가 치료제가 아니라 비특이적 기관지 유발시험 물질로 주로 보고되었습니다. 비만세포에서 히스타민을 유리시켜 기관지 수축을 일으키기 때문에, 치료 효과를 기대하기 어렵고 안전성 우려도 있습니다.

TxGNN 점수(0.9987)는 컴퓨터 예측값일 뿐이며, 임상시험 자료로 뒷받침되지 않습니다. 또한 이번 평가에는 허가 적응증과 작용 기전 데이터가 확보되지 않아, 위 설명은 제공된 기록이 아닌 일반 약리 지식에 근거합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

기관지염을 직접 치료 대상으로 평가한 무작위 대조시험은 없습니다. 아래는 관련성이 높은 순으로 선별한 문헌입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [23124906](https://pubmed.ncbi.nlm.nih.gov/23124906/) | 2013 | 코호트 | Infection | 녹농균·아시네토박터 바우마니에 의한 인공호흡기 관련 폐렴 및 기관기관지염에서 Polymyxin B와 다른 항균제의 효능 비교 |
| [17350201](https://pubmed.ncbi.nlm.nih.gov/17350201/) | 2007 | 코호트 | Diagn Microbiol Infect Dis | 다제내성 그람음성균 호흡기 감염 19명에서 흡입 Polymyxin B를 구제 요법(폐렴) 및 초기 요법(기관기관지염)으로 사용 |
| [4373513](https://pubmed.ncbi.nlm.nih.gov/4373513/) | 1974 | 임상 보고 | J Kans Med Soc | 녹농균 기관기관지염에서 전신 겐타마이신과 Polymyxin B 에어로졸 병용 사용 |
| [4319158](https://pubmed.ncbi.nlm.nih.gov/4319158/) | 1970 | 전임상/실험 | Chest | 만성 기관지염에서 기관지내 Polymyxin B의 실험적 관찰 |
| [231152](https://pubmed.ncbi.nlm.nih.gov/231152/) | 1979 | 임상 생리 연구 | Lung | 천식 및 만성 폐쇄성 기관지염 환자에서 흡입 Polymyxin B에 대한 기관지 반응성 |
| [2984629](https://pubmed.ncbi.nlm.nih.gov/2984629/) | 1985 | 임상 생리 연구 | Orv Hetil | 기관지천식·만성 기관지염에서 Polymyxin B 유발 비특이적 기관지 유발시험 |
| [4322737](https://pubmed.ncbi.nlm.nih.gov/4322737/) | 1971 | 안전성 보고 | Ann Intern Med | Polymyxin B 흡입의 위험성 경고 |
| [8054833](https://pubmed.ncbi.nlm.nih.gov/8054833/) | 1994 | 전임상(동물) | Clin Auton Res | Polymyxin B를 비강 투여해 만든 호산구성 기관지염 기니피그 모델(도구 약물로 사용) |
| [28441858](https://pubmed.ncbi.nlm.nih.gov/28441858/) | 2017 | 전임상(동물) | Zhonghua Yi Xue Za Zhi | Polymyxin B로 호산구성 기관지염 마우스 모델 구축 |
| [11359434](https://pubmed.ncbi.nlm.nih.gov/11359434/) | 2001 | 전임상(동물) | Clin Exp Allergy | Polymyxin B로 유도한 기도 호산구 축적이 기니피그 기관지 반응성을 낮춤 |

<!-- review:begin kr-lt-20261225-polymyxin_b_sulfate-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Polymyxin B Sulfate을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT07788144](https://clinicaltrials.gov/study/NCT07788144) | EAA-Guided AN69-oXiris and PMX-HP Therapy in Septic Patients | N/A | Enrolling By Invitation | 50 | Division of Trauma and Surgical Critical Care, Department of Surgery, Seoul St. Mary's Hospital, Seoul, Seocho-gu, Banpo-dong banpodaero 222 | 2026-08-11 – 2028-12-31 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-polymyxin_b_sulfate-1 -->

## 한국 시판 정보

한국에는 Polymyxin B를 포함한 **복합제** 허가만 확인됩니다(단일 성분 허가는 확인되지 않음). 이 목록은 일부이며, 허가 적응증은 공개된 텍스트가 있는 항목만 요약했습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198200006 | 폴리바마이신연고(수출용) | 흰색 또는 엷은 황색의 연고제 | 신풍제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198200006/EE) | 유효 |
| 198200102 | 바네포연고 | 백색-미황색의 연고제이다 | 대한약품공업(주) | — | 유효 |
| 198200799 | 바스포연고 | 백색~담갈색의 연고제이다. | (주)녹십자 | — | 유효 |
| 199403244 | 맥시트롤안연고 | 흰색 내지 밝은 노란색의 연고제 | 한국노바티스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199403244/EE) | 유효 |
| 199403245 | 맥시트롤점안액 | 백색 내지 미황색의 현탁액이 불투명한 흰색 플라스틱 용기에 든 점안제 | 한국노바티스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199403245/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-polymyxin_b_sulfate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Polymyxin B Sulfate의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040080]덱사메타손\|[M202893]네오마이신황산염\|[M233313]폴리믹신B황산염 | 4 |
| 주성분 (MFDS 원문) | [M020020]니스타틴\|[M202893]네오마이신황산염\|[M233313]폴리믹신B황산염 | 4 |
| 주성분 (MFDS 원문) | [M020054]바시트라신\|[M202893]네오마이신황산염\|[M233313]폴리믹신B황산염 | 3 |
| 주성분 (MFDS 원문) | [M202893]네오마이신황산염\|[M083538]바시트라신아연\|[M233313]폴리믹신B황산염 | 2 |
| 주성분 (MFDS 원문) | [M246661]프라목신염산염\|[M202893]네오마이신황산염\|[M233313]폴리믹신B황산염 | 2 |
| 주성분 (MFDS 원문) | [M246661]프라목신염산염\|[M202893]네오마이신황산염\|[M083538]바시트라신아연\|[M233313]폴리믹신B황산염 | 2 |
| 주성분 (MFDS 원문) | 그 밖에 3종 | 3 |
| 업체 | 주식회사제뉴원사이언스 | 3 |
| 업체 | 태극제약(주) | 3 |
| 업체 | 삼일제약(주) | 2 |
| 업체 | 한국노바티스(주) | 2 |
| 업체 | (주)동구바이오제약 | 1 |
| 업체 | 그 밖에 9종 | 9 |
| 제형 구성 | 복합제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-polymyxin_b_sulfate-1 -->

## 안전성 고려사항

- **문헌상 안전성 신호**: 흡입 Polymyxin B는 기관지 수축을 유발할 수 있다는 보고가 있습니다(1971년 안전성 보고, 기관지 유발시험 연구). 기관지염·천식 등 기도 질환 환자에게 흡입 투여할 때 특히 유의해야 합니다.

그 외 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 기관지염을 직접 치료 대상으로 평가한 임상시험이 없고, 문헌은 다제내성 그람음성균 감염에 대한 소규모 후향 자료와 기관지 유발시험·동물 모델에 그칩니다.
- 비감염성 기관지염에서는 오히려 기관지 수축을 유발할 수 있어 안전성 우려가 있습니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기·상호작용) 확보 및 분석
- 작용 기전(MOA) 데이터 보완
- 다제내성 그람음성균 세균성 기관지염·기관기관지염에 한정한 전향적 임상 근거
- 흡입 투여 시 기관지 수축 위험에 대한 안전성 평가 계획

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Polymyxin B (polymyxin b sulfate) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=18daf0d1-b6f5-46f4-ab2f-01a594f3959c) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

