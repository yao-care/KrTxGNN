---
layout: default
title: Cilastatin
parent: 중등도 근거 (L3-L4)
nav_order: 212
drugbank_id: DB01597
evidence_level: L3
indication_count: 8
monitor_inn: "Cilastatin"
predicted_indications: ["staphylococcus aureus infection", "chronic rhinosinusitis", "chronic ethmoidal sinusitis", "sinusitis", "paranasal sinus neoplasm (disease)", "paratyphoid fever", "diffuse scleroderma", "salmonellosis"]
last_modified_at: 2026-11-24
description: "Cilastatin: 예측 신규 적응증 황색포도알균 감염 (근거 수준 L3). 기존 적응증: ○ 유효균종 포도구균, 연쇄구균, 대장균, 시트로박터, 클레브시엘라, 엔테로박터, 세라티아, 푸로테우스…"
---

# Cilastatin
{: .fs-9 }

근거 수준: **L3** | 예측 적응증: **8** 건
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

## Cilastatin: 이미페넴 병용 보조 성분에서 황색포도알균 감염으로
{: .text-alpha }

## 한 문장 요약

Cilastatin은 신장의 디하이드로펩티다아제-I(DHP-I)을 억제해 카바페넴계 항생제 이미페넴이 분해되지 않도록 돕는 성분입니다. TxGNN 모델은 **황색포도알균 감염(Staphylococcus aureus infection)**에 효과가 있을 수 있다고 예측하며(점수 0.9994), 현재 **1건의 임상시험**과 **약 20편의 문헌**이 관련되어 있습니다. 다만 이 근거는 대부분 이미페넴/cilastatin 복합 사용에 대한 것이며, cilastatin 단독의 효과를 직접 검증한 연구는 없습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | ○ 유효균종 포도구균, 연쇄구균, 대장균, 시트로박터, 클레브시엘라, 엔테로박터, 세라티아, 푸로테우스, 슈도모나스, 인플루엔자균, 아시네토박터, 박테로이드, 펩토구균, 펩토연쇄구균 ○ 적응증 - 기관지염, 기관지확장증(감염 시), 만성호흡기질환의 2차 감염, 폐렴, 폐농양, 농흉 -… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200201807/EE)) |
| 예측 신규 적응증 | 황색포도알균 감염 |
| TxGNN 예측 점수 | 0.9994 |
| 근거 수준 | L3 |
| 한국 시판 현황 | 시판 중 (유효 허가 10건 / 전체 13건) |
| 허가증 수 | 13건 (유효 10건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

Cilastatin 자체는 항균 활성이 없습니다. 신장 DHP-I을 억제해 이미페넴이 신장에서 분해되는 것을 막고, 그 결과 이미페넴의 체내 노출을 높이는 약동학적 보조 역할을 합니다. 상세한 작용 기전 데이터베이스 정보는 확보되지 않았으며, 위 내용은 약리학적 자료와 문헌에 근거합니다.

따라서 황색포도알균 감염에 대한 효과가 있다면 이는 cilastatin이 아니라 이미페넴에서 나옵니다. 모델의 높은 예측 점수는 cilastatin 고유의 작용보다 이미페넴/cilastatin 복합제와 해당 감염 사이의 연관성을 반영했을 가능성이 큽니다.

그래도 이 방향을 지지하는 자료는 있습니다. 1986년 코호트 연구는 MRSA와 MSSA 감염 23명에서 이미페넴/cilastatin을 평가했습니다. 또한 난치성 MRSA 감염에 이미페넴/cilastatin과 포스포마이신을 병용한 사례 해설이 있고, 다른 항생제와의 병용 시너지를 본 시험관·동물 연구도 있습니다. 이를 cilastatin 단독의 신규 적응증 근거로 해석할 수는 없습니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT01356472](https://clinicaltrials.gov/study/NCT01356472) | Phase 4 | 불명 | 60 | 인공호흡기 관련 폐렴 환자에서 MRSA에 대한 리네졸리드 단독 또는 카바페넴 병용 효과 평가. cilastatin을 별도로 시험하지 않았고, 카바페넴이 이미페넴/cilastatin인지도 불분명하며 결과는 확인되지 않음 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [3460521](https://pubmed.ncbi.nlm.nih.gov/3460521/) | 1986 | 코호트 | Antimicrob Agents Chemother | 이미페넴/cilastatin을 MRSA 11명, MSSA 12명(연조직·심내막·골 감염 등)에서 효능과 독성 평가 |
| [33020155](https://pubmed.ncbi.nlm.nih.gov/33020155/) | 2020 | 사례 해설 | Antimicrob Agents Chemother | 난치성 MRSA 감염에 이미페넴/cilastatin과 포스포마이신 병용을 사용한 개별 맞춤 치료 사례 |
| [8072190](https://pubmed.ncbi.nlm.nih.gov/8072190/) | 1994 | 임상 보고 | Jpn J Antibiot | MRSA 감염에서 아르베카신과 이미페넴/cilastatin 병용 시 최소억제농도 감소 및 임상 효과 평가 |
| [3378959](https://pubmed.ncbi.nlm.nih.gov/3378959/) | 1988 | 동물 실험 | J Antimicrob Chemother | MRSA 대동맥판 심내막염 토끼 모델에서 이미페넴-cilastatin이 반코마이신보다 우수한 효과를 보인 항목이 있음 |
| [10588305](https://pubmed.ncbi.nlm.nih.gov/10588305/) | 1999 | 시험관·동물 실험 | J Antimicrob Chemother | MRSA 균주 36개 중 34개에서 반코마이신과 이미페넴의 상승효과를 관찰 |
| [22196394](https://pubmed.ncbi.nlm.nih.gov/22196394/) | 2012 | 리뷰 | Int J Antimicrob Agents | MRSA의 병원성, 주요 임상시험, 내성의 임상적 영향 정리 |
| [36804370](https://pubmed.ncbi.nlm.nih.gov/36804370/) | 2023 | 리뷰 | Int J Antimicrob Agents | 다제내성균(MRSA 포함) 감염에서 항생제의 허가 외 사용과 공식 권고 비교 |
| [21895553](https://pubmed.ncbi.nlm.nih.gov/21895553/) | 2011 | 리뷰 | Expert Opin Pharmacother | 다제내성균에 의한 병원 내 폐렴의 항균 치료와 병용요법 검토 |
| [18649613](https://pubmed.ncbi.nlm.nih.gov/18649613/) | 2008 | 리뷰 | Am Fam Physician | 당뇨발 감염의 분류와 치료. 황색포도알균이 주요 원인균 |

<!-- review:begin kr-lt-20261225-cilastatin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Cilastatin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT03894046](https://clinicaltrials.gov/study/NCT03894046) | Study to Evaluate the Efficacy and Safety of Intravenous Sulbactam-ETX2514 in the Treatment of Patients With Infections Caused by Acinetobacter Bauman… | Phase 3 | Completed | 207 | Entasis Research Site · Entasis Research Site 1 · Entasis Research Site 2 | 2019-09-05 – 2021-07-26 |
| [NCT00707239](https://clinicaltrials.gov/study/NCT00707239) | Study Evaluating Safety and Efficacy of Tigecycline Versus Imipenem/Cilastatin Subjects With Hospital-Acquired Pneumonia | Phase 2 | Terminated | 108 | Pfizer Investigational Site | 2008-12 – 2011-06 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-cilastatin-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200201807 | 실라신주사500밀리그램 | 흰색 또는 연한노란색 가루가 바이알에 든 주사제 | (주)비씨월드제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200201807/EE) | 취하 |

위 표는 허가 13건 중 1건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-cilastatin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Cilastatin의 자료에는 허가 13건이 있고, 그중 10건이 유효하며 3건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M222879]이미페넴수화물\|[M095530]실라스타틴나트륨 | 8 |
| 주성분 (MFDS 원문) | [M222879]이미페넴수화물\|[M095530]실라스타틴나트륨\|[M252000]이미페넴수화물ㆍ실라스타틴나트륨\|[M082600]이미페넴 | 1 |
| 주성분 (MFDS 원문) | [M089971]이미페넴\|[M095530]실라스타틴나트륨 | 1 |
| 업체 | 제이더블유중외제약(주) | 2 |
| 업체 | 아주약품(주) | 2 |
| 업체 | 제일약품(주) | 1 |
| 업체 | 명문제약(주) | 1 |
| 업체 | 천우신약(주) | 1 |
| 업체 | 그 밖에 3종 | 3 |
| 제형 구성 | 복합제 | 10 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 10건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-cilastatin-1 -->

## 안전성 고려사항

- **문헌상 이상반응**: 이미페넴-cilastatin 투여 후 발진과 백혈구파괴혈관염이 발생한 증례 보고가 있습니다([PMID 9158321](https://pubmed.ncbi.nlm.nih.gov/9158321/)). 복합제 투여 사례이므로 cilastatin 단독의 위험으로 단정할 수 없습니다.

경고, 금기, 약물 상호작용에 관한 허가 문서 수준의 정보는 확인되지 않았습니다. 자세한 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
황색포도알균 감염에 대한 근거는 대부분 이미페넴/cilastatin 복합제를 다룬 오래된 관찰 연구와 증례입니다. cilastatin 자체는 항균 활성이 없어, 단독 재창출 후보로 보기 어렵습니다. 유일한 임상시험(NCT01356472)도 cilastatin을 분리해 평가하지 않았고 결과가 확인되지 않았습니다. 이 예측은 연구 질문 수준(L3)에 머뭅니다.

**진행하려면 필요한 것:**
- 허가 적응증, 경고, 금기 등 국내 허가사항 본문 확보
- 상세 작용 기전 및 약물 식별 정보 보완
- 이미페넴 단독 대비 이미페넴/cilastatin 복합의 기여도를 구분하는 비교 연구 또는 분석
- 황색포도알균 감염에서 현재 표준 치료 대비 위치를 평가하는 근거

참고로 같은 모델이 예측한 만성 비부비동염, 부비동염, 살모넬라증 등 다른 질환도 근거가 약하거나 이미페넴을 통한 간접 연관에 그칩니다. 부비동 종양, 파라티푸스열, 미만성 피부경화증은 근거가 없는 모델 예측뿐이어서 우선순위가 낮습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 10건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

