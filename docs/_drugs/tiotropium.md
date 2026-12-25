---
layout: default
title: Tiotropium
parent: 모델 예측만 (L5)
nav_order: 739
evidence_level: L5
indication_count: 4
monitor_inn: "tiotropium"
predicted_indications: ["respiratory malformation", "Rienhoff syndrome", "hyperlucent lung", "tracheal stenosis"]
last_modified_at: 2026-11-24
description: "Tiotropium: 예측 신규 적응증 호흡기 기형 (근거 수준 L5). 기존 적응증: 기관지확장제로서 성인의 만성폐쇄성폐질환의 증상 완화를 위한 유지요법제"
---

# Tiotropium
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **4** 건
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

## Tiotropium: 허가 적응증 확인 불가에서 호흡기 기형(Respiratory Malformation)으로
{: .text-alpha }

## 한 문장 요약

Tiotropium은 장기 지속형 무스카린 길항제(LAMA)로 흡입제 형태로 한국에서 허가되어 있으나, 이번 자료에는 허가 적응증 본문이 담겨 있지 않고 허가문서 링크만 있습니다.
TxGNN 모델은 **호흡기 기형(Respiratory Malformation)**에 효과가 있을 수 있다고 예측하지만, 이 질환 자체를 직접 연구한 임상시험이나 문헌은 확인되지 않았습니다.
연결된 임상시험 3건은 모두 낭포성 섬유증 환자 대상이고, 문헌 5편은 COPD 등 다른 질환 관련이어서 근거 수준은 **L5(모델 예측 단계)**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 기관지확장제로서 성인의 만성폐쇄성폐질환의 증상 완화를 위한 유지요법제 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201506154/EE)) |
| 예측 신규 적응증 | 호흡기 기형 |
| TxGNN 예측 점수 | 0.9995 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 3건 / 전체 3건) |
| 허가증 수 | 3건 (유효 3건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Tiotropium 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “Tiotropium은 장시간 작용 항무스카린제로, 흔히 항콜린제로 불린다. 이 약은 무스카린 수용체 아형인 M 1부터 M 5까지에 대해 유사한 친화도를 가진다. 기도에서는 평활근의 M 3 -수용체를 억제함으로써 약리학적 효과를 나타내어 기관지 확장을 일으킨다.” 영어 원문: "Tiotropium is a long-acting, antimuscarinic agent, which is often referred to as an anticholinergic. It has similar affinity to the subtypes of muscarinic receptors, M 1 to M 5. In the airways, it exhibits pharmacological effects through inhibition of M 3 -receptors at the smooth muscle leading to bronchodilation." ([DailyMed: Spiriva Handihaler (tiotropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=820839ef-e53d-47e8-a3b9-d911ff92e6a9), 버전 2025-11-10; 확인일 2026-11-19). 일반적으로 알려진 바로는 tiotropium은 기관지 평활근의 M3 무스카린 수용체를 차단해 기관지를 확장시키는 LAMA 계열 약물입니다. 이 점에서 기도 폐쇄가 동반된 질환에서 증상 완화를 기대해 볼 수 있습니다.

다만 이는 간접적인 추정입니다. 호흡기 기형은 구조적 이상이며, 기관지 확장이 기형 자체에 도움이 된다는 근거는 없습니다. 0.9995라는 높은 TxGNN 점수는 모델의 계산 결과일 뿐 임상적 근거가 아닙니다. 연결된 시험과 문헌은 낭포성 섬유증이나 COPD 같은 폐쇄성 기도질환을 다루며, 선천성 호흡기 기형을 다룬 연구는 아닙니다.

## 임상시험 근거

아래 시험은 모두 낭포성 섬유증 환자 대상으로, 호흡기 기형을 직접 연구한 시험은 아닙니다.

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT01179347](https://clinicaltrials.gov/study/NCT01179347) | Phase 3 | 완료 | 464 | 낭포성 섬유증 환자에서 tiotropium 5 mcg(Respimat) 12주 효능·안전성 위약 대조 시험 |
| [NCT00737100](https://clinicaltrials.gov/study/NCT00737100) | Phase 2 | 완료 | 510 | 낭포성 섬유증 환자에서 tiotropium 2.5/5 mcg 12주 폐기능 효과 및 용량 선택 |
| [NCT02172534](https://clinicaltrials.gov/study/NCT02172534) | Phase 1 | 완료 | 113 | 소아·청소년·성인 낭포성 섬유증 환자에서 단회·반복 투여 안전성, 내약성, 약동학 |

## 문헌 근거

아래 문헌은 대부분 COPD 등 다른 질환을 다루며, 호흡기 기형에 대한 직접 근거로 보기 어렵습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [31522031](https://pubmed.ncbi.nlm.nih.gov/31522031/) | 2019 | RCT (생리학적, COPD) | Respiratory Medicine | COPD에서 tiotropium/olodaterol에 의한 폐 과팽창 감소가 운동 시 심순환 반응에 미치는 영향 |
| [26229457](https://pubmed.ncbi.nlm.nih.gov/26229457/) | 2015 | Review | Int J Chron Obstruct Pulmon Dis | COPD에서 indacaterol-glycopyrronium 이중 기관지 확장 요법의 역할 |
| [22608352](https://pubmed.ncbi.nlm.nih.gov/22608352/) | 2012 | Cohort | Respiratory Medicine | COPD 환자의 비강 섬모 운동이 감소함 |
| [40850565](https://pubmed.ncbi.nlm.nih.gov/40850565/) | 2025 | 전임상/기전 | Chemico-biological Interactions | 유기인계 신경작용제에 노출된 마우스의 환기 기능 장애 기전 |
| [33787023](https://pubmed.ncbi.nlm.nih.gov/33787023/) | 2021 | Case report | Rev Fac Cienc Med (Córdoba) | 누두흉이 있는 젊은 환자의 COVID-19 감염 |

<!-- review:begin kr-lt-20261225-tiotropium-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Tiotropium을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01397890](https://clinicaltrials.gov/study/NCT01397890) | Efficacy and Tolerability of Symbicort as an add-on Treatment to Spiriva Compare With Spiriva Alone in Patients With Severe Chronic Obstructive Pulmon… | Phase 4 | Completed | 793 | Research Site | 2011-07 – 2013-06 |
| [NCT00864812](https://clinicaltrials.gov/study/NCT00864812) | Clinical Outcomes of Tiotropium Plus Fluticasone Propionate/Salmeterol Compared With Tiotropium for Chronic Obstructive Pulmonary Disease (COPD) in Ko… | Phase 4 | Completed | 509 | Soonchunhyang University Bucheon Hospital · Inje university Pusan Paik hospital · Chonbuk national university hospital 외 29곳 | 2009-03 – 2010-03 |
| [NCT02566031](https://clinicaltrials.gov/study/NCT02566031) | A Randomized, Multicenter, Open-label, Parallel-group, 12-week Study to Assess the Efficacy and Safety of Switching From Tiotropium to QVA149 (Indacat… | Phase 4 | Completed | 379 | Novartis Investigative Site | 2013-03-23 – 2018-06-04 |
| [NCT01126437](https://clinicaltrials.gov/study/NCT01126437) | Comparison of Tiotropium in the HandiHaler Versus the Respimat in Chronic Obstructive Pulmonary Disease | Phase 3 | Completed | 17183 | 205.452.82008 Boehringer Ingelheim Investigational Site · 205.452.82002 Boehringer Ingelheim Investigational Site · 205.452.82012 Boehringer Ingelheim Investigational Site 외 17곳 | 2010-05 – 2013-05 |
| [NCT02296138](https://clinicaltrials.gov/study/NCT02296138) | Comparing the Efficacy of Tiotropium + Olodaterol (5/5 µg) Fixed Dose Combination (FDC) Over Tiotropium 5µg in Reducing Moderate to Severe Exacerbatio… | Phase 3 | Completed | 7903 | 1237.19.82004 Boehringer Ingelheim Investigational Site · 1237.19.82009 Boehringer Ingelheim Investigational Site · 1237.19.82006 Boehringer Ingelheim Investigational Site 외 7곳 | 2015-01-13 – 2017-03-29 |
| [NCT00387088](https://clinicaltrials.gov/study/NCT00387088) | Tiotropium / Respimat One Year Study in COPD. | Phase 3 | Completed | 3991 | 205.372.82010 Boehringer Ingelheim Investigational Site · 205.372.82005 Boehringer Ingelheim Investigational Site · 205.372.82009 Boehringer Ingelheim Investigational Site 외 7곳 | 2006-09 |
| [NCT01431274](https://clinicaltrials.gov/study/NCT01431274) | Tiotropium+Olodaterol Fixed Dose Combination (FDC) Versus Tiotropium and Olodaterol in Chronic Obstructive Pulmonary Disease (COPD) | Phase 3 | Completed | 2624 | 1237.5.82004 Boehringer Ingelheim Investigational Site · 1237.5.82008 Boehringer Ingelheim Investigational Site · 1237.5.82001 Boehringer Ingelheim Investigational Site 외 5곳 | 2011-09 – 2013-09 |
| [NCT00463567](https://clinicaltrials.gov/study/NCT00463567) | 26 Week Efficacy, Safety and Tolerability Study of Indacaterol in Patients With Chronic Obstructive Pulmonary Disease (COPD) | Phase 2/3 | Completed | 2059 | Novartis Investigator Site · Novartis | 2007-04 – 2008-08 |
| [NCT01610037](https://clinicaltrials.gov/study/NCT01610037) | Comparison of Long-term Safety of the Combination Product QVA149A Against Placebo and Standard of Care Treatment in Chronic Obstructive Pulmonary Dise… | Phase 3 | Completed | 1215 | Novartis Investigative Site | 2012-10 – 2015-02 |
| [NCT00929110](https://clinicaltrials.gov/study/NCT00929110) | 1-year Study to Assess the Efficacy, Safety, and Tolerability of Glycopyrronium Bromide (NVA237) in Chronic Obstructive Pulmonary Disease (COPD) | Phase 3 | Completed | 1066 | Novartis Investigative Site | 2009-06 – 2011-04 |
| [NCT02207829](https://clinicaltrials.gov/study/NCT02207829) | A 12-week Study to Evaluate the Efficacy and Safety of Umeclidinium Compared With Tiotropium in Subjects With Chronic Obstructive Pulmonary Disease | Phase 3 | Completed | 1017 | GSK Investigational Site | 2014-09-01 – 2015-06-15 |
| [NCT01316913](https://clinicaltrials.gov/study/NCT01316913) | 24-week Trial Comparing GSK573719/GW642444 With GSK573719 and With Tiotropium in Chronic Obstructive Pulmonary Disease | Phase 3 | Completed | 872 | GSK Investigational Site | 2011-03 – 2012-04 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 23건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-tiotropium-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201506154 | 바헬바레스피맷 | 4.5mL 카트리지가 들어 있는 알루미늄 실린더에 든 무색 투명한 액제… | 한국베링거인겔하임(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201506154/EE) | 유효 |
| 200811444 | 스피리바레스피맷(티오트로퓸브롬화물수화물) | 4.5mL 카트리지가 들어 있는 알루미늄 실린더에 든 무색투명한 액제 (… | 한국베링거인겔하임(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200811444/EE) | 유효 |
| 200209849 | 스피리바흡입용캡슐(티오트로퓸브롬화물수화물) | 흰색 가루가 든 연한 녹색의 흡입용 캡슐(흡입용기인 핸디핼러가 첨부될 수… | 한국베링거인겔하임(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200209849/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-tiotropium-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Tiotropium의 자료에는 허가 3건이 있고, 그중 3건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M260630]티오트로퓸브롬화물수화물 | 2 |
| 주성분 (MFDS 원문) | [M260630]티오트로퓸브롬화물수화물\|[M262661]올로다테롤염산염 | 1 |
| 업체 | 한국베링거인겔하임(주) | 3 |
| 제형 구성 | 단일제 | 2 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 3건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-tiotropium-1 -->

## 안전성 고려사항

- **지식그래프상 금기 관계**: 지식그래프에 기록된 금기 관계는 양성 전립선 비대증, 신기능 장애, 협우각 녹내장(폐쇄각 녹내장), 방광 경부 폐색입니다. 허가 문서 본문이 아니라 지식그래프 기록이므로 허가사항 확인이 필요합니다.
- **약물 상호작용**: 총 430건이 조회되었습니다. 주요 항목은 다음과 같습니다.
  - 중등도: 다른 항콜린제인 hyoscyamine, atropine, glycopyrronium, clidinium, dicyclomine, trospium, scopolamine, propantheline, methscopolamine, mepenzolate 등. 또한 eluxadoline, prucalopride, 흡입 인슐린.
  - 경미: cimetidine.
  - 등급 불명: calcitriol, pantoprazole, glimepiride, mesalazine, doxycycline.

허가사항의 경고 및 주의사항은 이번 자료에서 확인되지 않았으므로 허가문서를 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
호흡기 기형을 직접 연구한 임상시험이나 문헌이 없고, 근거는 TxGNN 모델 예측뿐이어서 L5입니다. 연결된 시험은 낭포성 섬유증, 문헌은 주로 COPD를 다루며 기전적 연결도 간접적입니다. 같은 모델이 제시한 Rienhoff 증후군, 과투과성 폐, 기관 협착 예측도 임상시험과 문헌이 없어 L5입니다.

**진행하려면 필요한 것:**
- 허가문서에서 허가 적응증, 경고, 금기 본문 확보 (허가사항 확인이 선행되어야 안전성 검토 가능)
- 작용 기전(MOA) 데이터 보완
- 호흡기 기형 환자를 대상으로 한 직접적인 임상 또는 관찰 연구 근거 확인
- 호흡기 기형 중 기도 반응성이 동반된 하위군이 있는지 정의하고 기관지 확장제 반응성 평가
- 한국 시판 현황(취소 여부 포함) 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Spiriva Handihaler (tiotropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=820839ef-e53d-47e8-a3b9-d911ff92e6a9) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 3건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

