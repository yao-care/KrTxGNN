---
layout: default
title: Ranitidine Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 805
evidence_level: L5
indication_count: 6
drugbank_id: DB00863
monitor_inn: "Ranitidine"
predicted_indications: ["peptic ulcer perforation", "duodenal obstruction", "gastroduodenitis", "Smouldering systemic mastocytosis", "abnormality of glucagon secretion", "lymphoadenopathic mastocytosis with eosinophilia"]
last_modified_at: 2026-12-19
description: "Ranitidine Hydrochloride: 예측 신규 적응증 소화성 궤양 천공 (peptic ulcer perforation) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Ranitidine Hydrochloride
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **6** 건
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

## Ranitidine Hydrochloride: 소화성 궤양 천공 (peptic ulcer perforation)
{: .text-alpha }

## 한 문장 요약

Ranitidine Hydrochloride는 히스타민 H2 수용체를 차단해 위산 분비를 줄이는 약물입니다.
TxGNN 모델은 **소화성 궤양 천공(peptic ulcer perforation)**에 효과가 있을 수 있다고 예측하지만, 이 질환 자체를 직접 다룬 임상시험은 없고 **20편의 문헌**은 대부분 일반 소화성 궤양 치료, 재발 방지, NSAID 유발 위십이지장 손상을 다룹니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201800217/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201604940/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201901270/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201403286/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201604915/EE);  |
| 예측 신규 적응증 | 소화성 궤양 천공 (peptic ulcer perforation) |
| TxGNN 예측 점수 | 0.9988 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 16건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되지 않았습니다. 알려진 정보에 따르면 Ranitidine은 H2 수용체 길항제로 위산 분비를 억제합니다. 이는 궤양 치유와 재발 방지에 도움이 되므로, 궤양 합병증인 천공의 위험을 낮추는 데 생물학적으로 그럴듯한 근거가 됩니다.

다만 제시된 문헌은 단순 소화성 궤양의 치유, 유지요법, NSAID 관련 위십이지장 손상을 다룹니다. 이미 발생한 천공을 Ranitidine이 치료한다는 근거는 아닙니다. 천공은 수술적 봉합, 수액 소생, 항생제로 관리하는 응급 상황이며, Ranitidine의 역할은 치료 자체가 아니라 보조적이거나 예방적인 수준에 그칠 것으로 보입니다.

또한 Ranitidine은 NDMA 불순물 우려로 여러 지역에서 널리 유통되지 않습니다. 따라서 실제 적용 가능성이 낮아질 수 있어 시판 상태를 확인해야 합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [2927479](https://pubmed.ncbi.nlm.nih.gov/2927479/) | 1989 | 무작위 시험 | N Engl J Med | 천공성 소화성 궤양에서 비수술적 치료와 응급 수술을 비교한 무작위 시험 |
| [9094865](https://pubmed.ncbi.nlm.nih.gov/9094865/) | 1996 | 이중맹검 무작위 대조 시험 | Trop Gastroenterol | 천공성 십이지장 궤양 단순 봉합 후 H2 차단제의 역할 평가 |
| [11488789](https://pubmed.ncbi.nlm.nih.gov/11488789/) | 2001 | 후향 및 전향 무작위 대조 연구 | Br J Surg | 천공성 십이지장 궤양 봉합 후 H. pylori 제균이 궤양 재발에 미치는 효과 |
| [7861219](https://pubmed.ncbi.nlm.nih.gov/7861219/) | 1995 | 이중맹검 위약대조 무작위 시험 | J Neurosurg | 고위험 신경외과 환자에서 Ranitidine의 수술 후 위십이지장 합병증(출혈·천공) 예방 효과 |
| [7901267](https://pubmed.ncbi.nlm.nih.gov/7901267/) | 1993 | 메타분석 | J Clin Gastroenterol | NSAID 유발 위십이지장 손상 예방 시험의 메타분석 |
| [8364140](https://pubmed.ncbi.nlm.nih.gov/8364140/) | 1993 | 리뷰 | Aliment Pharmacol Ther | H2 수용체 길항제 지속 요법이 궤양 재발을 줄인다는 임상시험 검토 |
| [8103373](https://pubmed.ncbi.nlm.nih.gov/8103373/) | 1993 | 리뷰 | Aliment Pharmacol Ther | H2 수용체 길항제 장기 지속 치료 10년 경험 |
| [8346951](https://pubmed.ncbi.nlm.nih.gov/8346951/) | 1993 | 임상 연구 | Arch Dis Child | 덱사메타손을 투여받는 미숙아에서 정맥 Ranitidine의 위내 pH 영향 |
| [8781800](https://pubmed.ncbi.nlm.nih.gov/8781800/) | 1996 | 증례 보고 | Endoscopy | 위궤양이 심장으로 천공된 매우 드문 사례 |
| [8165479](https://pubmed.ncbi.nlm.nih.gov/8165479/) | 1994 | 증례 보고 | Surg Endosc | 위장문합술 후 거대 변연 궤양과 천공 등의 합병증 |

<!-- review:begin kr-lt-20261225-ranitidine_hydrochloride-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Ranitidine Hydrochloride을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02733640](https://clinicaltrials.gov/study/NCT02733640) | Does Pantoprazole Reduce the Anti-platelet Effect of Clopidogrel? | N/A | Completed | 42 | Seoul National University Bundang Hospital | 2012-10 – 2015-05 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-ranitidine_hydrochloride-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199001281 | 알사논정(염산라니티딘)(수출용) | 1.미황색의 원형 필름 코팅정제 2.주황색의 원형 필름 코팅정제 | 한국유니온제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199001281/EE) | 유효 |
| 199501747 | 바이티딘정(염산라니티딘)(수출용)(수출명: RANIATEX Tabs. 300mg) | 흰색의 원형 필름코팅정제 | (주)테라젠이텍스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199501747/EE) | 유효 |
| 199502831 | 코러스염산라니티딘정300밀리그람(수출용)(수출명 : TANODINE TAB.) | 흰색의 장방형 필름 코팅정제 | 한국코러스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199502831/EE) | 유효 |
| 200301973 | 라비크라정(수출용) | 연녹색의 원형 필름코팅정제 | (주)씨엠지제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200301973/EE) | 유효 |
| 200401637 | 알사논정300밀리그람(염산라니티딘)(수출용) | 1.미황색의 원형 필름코팅정 2.주황색의 타원형 필름코팅정 | 한국유니온제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200401637/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

허가 목록은 최소 20건 중 일부일 수 있습니다. 위 표는 단일 성분 제제 중 유효한 허가만 나열했으며, 상당수가 수출용입니다.

<!-- review:begin kr-lf-20261225-ranitidine_hydrochloride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Ranitidine Hydrochloride의 자료에는 허가 20건이 있고, 그중 16건이 유효하며 4건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M223077]수크랄페이트수화물\|[M251061]비스무트시트르산염칼륨\|[M222983]라니티딘염산염 | 8 |
| 주성분 (MFDS 원문) | [M080549]염산라니티딘 | 4 |
| 주성분 (MFDS 원문) | [M222983]라니티딘염산염 | 2 |
| 주성분 (MFDS 원문) | [M080549]염산라니티딘\|[M223077]수크랄페이트수화물\|[M080503]구연산비스마스칼륨 | 1 |
| 주성분 (MFDS 원문) | [M223077]수크랄페이트수화물\|[M222983]라니티딘염산염\|[M080503]구연산비스마스칼륨 | 1 |
| 업체 | 한국유니온제약(주) | 2 |
| 업체 | 케이엠에스제약(주) | 1 |
| 업체 | (주)다산제약 | 1 |
| 업체 | (주)화이트생명과학 | 1 |
| 업체 | 대우제약(주) | 1 |
| 업체 | 그 밖에 10종 | 10 |
| 제형 구성 | 복합제 | 10 |
| 제형 구성 | 단일제 | 6 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 16건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-ranitidine_hydrochloride-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 소화성 궤양 천공을 직접 다룬 임상시험 등록이 없고, 문헌도 대부분 일반 궤양 치료·재발 방지·합병증 예방에 관한 간접 근거여서 근거 수준은 L5입니다.
- 천공은 수술적 처치가 중심이므로 Ranitidine의 기대 역할은 보조적·예방적 수준에 그칩니다. NDMA 불순물 문제로 실제 사용 가능성도 제한적입니다.

**진행하려면 필요한 것:**
- 천공 환자(수술 후 관리 포함)에서 Ranitidine의 효과를 직접 평가한 연구 근거
- 허가사항의 경고·금기 및 작용 기전 데이터 확보
- NDMA 불순물 관련 안전성 평가와 현재 시판·공급 상태 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 16건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

