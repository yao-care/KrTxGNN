---
layout: default
title: Budesonide
parent: 모델 예측만 (L5)
nav_order: 163
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Budesonide: 예측 신규 적응증 아토피 피부염 (Atopic Eczema) (근거 수준 L5). 기존 적응증: 허가 적응증 원문 텍스트는 확인되지 않음 (허가증은 7건이며, 비강 분무제와 흡입제로 시판 중)"
monitor_inn: "BUDESONIDE"
predicted_indications: ["atopic eczema", "bronchitis", "dermatitis, atopic", "polyp of vocal cord", "polyp of middle ear", "epulis", "fibroepithelial polyp", "uterine polyp", "polyp of frontal sinus", "polyp of external auditory canal"]
---

# Budesonide
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **10** 건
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

## Budesonide: 알레르기·기도 염증 질환에서 아토피 피부염으로
{: .text-alpha }

## 한 문장 요약

Budesonide는 한국에서 비강 분무제와 흡입제 형태로 허가된 글루코코르티코이드 계열 약물입니다. TxGNN 모델은 **아토피 피부염(atopic eczema)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 **임상시험은 0건**이며, 직접 관련된 문헌도 전임상 제형 연구 1편에 그칩니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 허가 적응증 원문 텍스트는 확인되지 않음 (허가증은 7건이며, 비강 분무제와 흡입제로 시판 중) |
| 예측 신규 적응증 | 아토피 피부염 (Atopic Eczema) |
| TxGNN 예측 점수 | 0.9996 |
| 근거 수준 | L5 (전임상·기전 수준) |
| 한국 시판 현황 | 시판 중 (유효 허가 7건 / 전체 9건) |
| 허가증 수 | 9건 (유효 7건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Budesonide 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “부데소니드는 강력한 글루코코르티코이드 활성과 약한 미네랄코르티코이드 활성을 나타내는 항염증 코르티코스테로이드이다. 표준 시험관 내 모델 및 동물 모델에서 부데소니드는 코르티솔에 비해 글루코코르티코이드 수용체에 대한 친화성이 약 200배 높고, 국소 항염증 효력이 1000배 높다(랫드 크로톤유 귀 부종 분석).” 영어 원문: "Budesonide is an anti-inflammatory corticosteroid that exhibits potent glucocorticoid activity and weak mineralocorticoid activity. In standard in vitro and animal models, budesonide has approximately a 200-fold higher affinity for the glucocorticoid receptor and a 1000-fold higher topical anti-inflammatory potency than cortisol (rat croton oil ear edema assay)." ([DailyMed: Budesonide Inhalation Suspension (budesonide) prescribing information, Cipla USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c52c5382-1400-44b9-95be-a30e1cf706da), 버전 2026-06-10; 확인일 2026-11-19). 알려진 정보에 따르면 budesonide는 강력한 글루코코르티코이드로, Th2 사이토카인과 호산구·비만세포 활성을 억제하는 광범위한 항염증·면역억제 작용을 가집니다. 이 약은 한국에서 비염, 천식·COPD 등 점막 염증 질환에 사용됩니다.

아토피 피부염도 Th2 중심의 알레르기성 염증 질환이므로, 기전상으로는 적용 가능성이 있습니다. 다만 국소 코르티코스테로이드는 이미 이 질환의 표준 치료로 확립되어 있고, budesonide 고유의 임상 근거는 없습니다. 높은 TxGNN 점수는 모델 예측일 뿐 임상적 검증이 아닙니다.

참고로 TxGNN 모델(딥러닝)의 예측 목록에는 "dermatitis, atopic"(순위 3, 점수 0.9981)이 같은 질환의 동의어로 별도 등재되어 있으며, 근거가 중복 집계되지 않도록 하나로 합쳐 해석했습니다. 이 점수는 TxGNN 모델(딥러닝)에서 나온 것으로, 모델이 관련 질환 사이에서 학습한 유사성을 반영할 수 있으며 생물학적 근거는 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

아토피 피부염과 직접 관련된 budesonide 문헌은 제한적이며, 대부분 접촉 감작이나 안전성에 관한 것입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [38275852](https://pubmed.ncbi.nlm.nih.gov/38275852/) | 2024 | 전임상 제형 연구 | Gels | pH 감응형 나노입자 하이드로겔로 budesonide를 소아 아토피 피부염 국소 치료용으로 제형화 |
| [9496795](https://pubmed.ncbi.nlm.nih.gov/9496795/) | 1998 | 임상 연구 (비교군 없음) | Pediatric Dermatology | 아토피 피부염 소아 14명에서 국소 budesonide의 단기 성장 영향을 knemometry로 평가 |
| [8864369](https://pubmed.ncbi.nlm.nih.gov/8864369/) | 1996 | 임상 연구 | Dermatology | 국소 스테로이드 치료를 받는 아토피 피부염 소아의 IGF 축, 뼈·콜라겐 대사 변화 평가 (안전성 관점) |
| [16428071](https://pubmed.ncbi.nlm.nih.gov/16428071/) | 2006 | 기초 연구 | Int Immunopharmacol | Budesonide는 tacrolimus와 달리 정상 인간 각질세포의 면역 기능에 영향을 줌 |
| [33931866](https://pubmed.ncbi.nlm.nih.gov/33931866/) | 2021 | 관찰 연구 | Contact Dermatitis | 이탈리아 첨포검사에서 budesonide 알레르기 감소 추세 확인 |
| [14616123](https://pubmed.ncbi.nlm.nih.gov/14616123/) | 2003 | Review | Allergy | 코르티코스테로이드는 지연형 접촉 알레르기를 자주, 즉시형 알레르기를 드물게 유발 |
| [21062310](https://pubmed.ncbi.nlm.nih.gov/21062310/) | 2010 | 동물(개) RCT | J Vet Pharmacol Ther | 0.025% budesonide 컨디셔너가 개 아토피 피부염의 병변과 소양증 개선 (사람 대상 아님) |

<!-- review:begin kr-lt-20261225-budesonide-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Budesonide을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01397890](https://clinicaltrials.gov/study/NCT01397890) | Efficacy and Tolerability of Symbicort as an add-on Treatment to Spiriva Compare With Spiriva Alone in Patients With Severe Chronic Obstructive Pulmon… | Phase 4 | Completed | 793 | Research Site | 2011-07 – 2013-06 |
| [NCT01340118](https://clinicaltrials.gov/study/NCT01340118) | Improvement of FeNO and FEF25-75 After Inhaled Corticosteroid Treatment of Asthma | Phase 4 | Completed | 93 | Chungbuk National University Hospital | 2010-05 – 2010-07 |
| [NCT01444430](https://clinicaltrials.gov/study/NCT01444430) | A 6 Month Safety Study Comparing Symbicort With Inhaled Corticosteroid Only in Asthmatic Adults and Adolescents | Phase 3 | Completed | 12460 | Research Site | 2011-12 – 2015-10 |
| [NCT02224157](https://clinicaltrials.gov/study/NCT02224157) | A Clinical Study to Evaluate Symbicort Turbuhaler Used 'as Needed' in Adults and Adolescents With Asthma | Phase 3 | Completed | 4215 | Research Site | 2014-11-28 – 2017-08-16 |
| [NCT02149199](https://clinicaltrials.gov/study/NCT02149199) | A Clinical Study to Evaluate Symbicort Turbuhaler Used 'as Needed' in Adults and Adolescents With Asthma. | Phase 3 | Completed | 3850 | Research Site | 2014-07-07 – 2017-08-02 |
| [NCT02345161](https://clinicaltrials.gov/study/NCT02345161) | A Comparison Study Between the Fixed Dose Triple Combination of Fluticasone Furoate/ Umeclidinium/ Vilanterol Trifenatate (FF/UMEC/VI) With Budesonide… | Phase 3 | Completed | 1811 | GSK Investigational Site | 2015-01-23 – 2016-04-07 |
| [NCT01069289](https://clinicaltrials.gov/study/NCT01069289) | Efficacy and Safety Study of Symbicort® Turbuhaler® Versus Oxis® Turbuhaler® in Chronic Obstructive Pulmonary Disease (COPD) Patients | Phase 3 | Completed | 1293 | Research Site | 2010-01 – 2011-03 |
| [NCT03197818](https://clinicaltrials.gov/study/NCT03197818) | Active Controlled Trial of CHF5993 Pressurized Metered-dose Inhaler ( pMDI) vs Symbicort®Turbuhaler® in Patients With Chronic Obstructive Pulmonary Di… | Phase 3 | Completed | 708 | Chiesi Clinical Trial Site 410003 · Chiesi Clinical Trial Site 410012 · Chiesi Clinical Trial Site 410001 외 11곳 | 2016-12-14 – 2020-05-26 |
| [NCT06067828](https://clinicaltrials.gov/study/NCT06067828) | A Study to Evaluate the Effect of Budesonide, Glycopyrronium, Formoterol Fumarate (BGF) Metered Dose Inhaler (MDI), Budesonide and Formoterol Fumarate… | Phase 3 | Completed | 171 | Research Site | 2023-10-24 – 2026-01-22 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 9건이 확인되었고 그중 9건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-budesonide-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199402213 | 데소나비액(부데소니드) | 균일한 회백색의 점조성 현탁액이 충진된 분무제 | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199402213/EE) | 유효 |
| 199600908 | 나리타점비액(부데소니드) | 일정량씩 분무되는 용기에 든 균일한 회백색의 점조성 현탁액이 충진된 분무… | 삼천당제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199600908/EE) | 유효 |
| 201601544 | 듀오레스피스피로맥스160/4.5마이크로그램(부데소니드, 포르모테롤푸마르산염수화물) | 정량분무되는 용기에 든 흰색 또는 미백색의 건조 분말흡입기 | (주)한독테바 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201601544/EE) | 유효 |
| 201601545 | 듀오레스피스피로맥스320/9마이크로그램(부데소니드, 포르모테롤푸마르산염수화물) | 정량분무되는 용기에 든 흰색 또는 미백색의 건조 분말흡입기 | (주)한독테바 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201601545/EE) | 유효 |
| 202200262 | 심비코트라피헬러흡입제80/2.25마이크로그램 | 분무 후에는 흰색 가루만 남고 기화되며 육안으로는 다른 물질을 확인할 수… | 한국아스트라제네카(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202200262/EE) | 유효 |

위 표는 허가 9건 중 5건입니다.

<!-- licenses:end -->

이 밖에 수출용 허가 2건(영일부데소니드액, 대원부데소니드비액)이 있습니다. 현재 한국에 피부 외용제형 허가는 확인되지 않습니다.

<!-- review:begin kr-lf-20261225-budesonide-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Budesonide의 자료에는 허가 9건이 있고, 그중 7건이 유효하며 2건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M084482]부데소니드 | 4 |
| 주성분 (MFDS 원문) | [M223288]포르모테롤푸마르산염수화물\|[M084482]부데소니드 | 2 |
| 주성분 (MFDS 원문) | [M257129]포르모테롤푸마르산염수화물\|[M084482]부데소니드 | 1 |
| 업체 | (주)한독테바 | 2 |
| 업체 | 한림제약(주) | 1 |
| 업체 | 삼천당제약(주) | 1 |
| 업체 | 영일제약(주) | 1 |
| 업체 | 한국아스트라제네카(주) | 1 |
| 업체 | 그 밖에 1종 | 1 |
| 제형 구성 | 단일제 | 4 |
| 제형 구성 | 복합제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 7건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-budesonide-1 -->

## 안전성 고려사항

- **약물 상호작용**: 상호작용 조회 결과 총 100건이 확인되었습니다. 주요(Major) 등급으로는 adalimumab, fosamprenavir가 있습니다. 중등도(Moderate) 등급에는 nifedipine, ibuprofen, ketorolac, fluvoxamine, ethinylestradiol, isotretinoin, aldesleukin, alemtuzumab 등이 포함됩니다. formoterol과 salbutamol은 경미(Minor) 등급입니다.
- **지식그래프 기반 금기 질환** (허가 문서가 아닌 예측 모델 데이터 기준): 고혈압, 간질, 간질환, 담낭질환, 고혈당, 홍역, 울혈성 심부전, 단순헤르페스 각막염, 뇌하수체 기능저하 관련 질환 등이 포함됩니다.
- **피부 적용 시 고려사항**: 코르티코스테로이드 접촉 감작, 소아에서의 성장 억제와 부신 억제 가능성이 문헌에서 보고되었습니다.

상세한 경고·금기는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
아토피 피부염에 대한 budesonide 임상시험이 없고 직접 근거는 전임상 제형 연구뿐입니다. 국소 스테로이드가 이미 표준 치료로 확립되어 있어 budesonide만의 추가 가치도 불분명합니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기·적응증) 확보: 현재 허가 문서 내용이 확인되지 않아 안전성 1차 검토를 진행할 수 없음
- 작용 기전(MOA) 데이터 확보 (DrugBank 등)
- 한국 시판 제형이 비강·흡입제이므로 피부 외용제형 개발 가능성 검토
- 기존 국소 스테로이드 대비 budesonide의 차별성을 보여주는 비교 임상 근거

## 참고: 기타 예측 적응증

- **기관지염 (점수 0.9981, 근거 수준 L2, 연구 질문 단계)**: 기관지염 관련 임상시험 10건이 검색되었으나 다수가 연관성이 낮습니다. 의미 있는 시험은 budesonide/formoterol의 이식 후 세기관지염(Phase 2, 각 32명) 등이며, 소규모·비통제 설계, 복합제, 질환 실체가 서로 다르다는 한계가 있습니다. 호산구성 기관지염에서 흡입 budesonide의 효과를 보고한 문헌(PMID 10780759)이 있으나, COPD 메타분석에서는 폐렴 위험 등 안전성 문제가 제기되었습니다. 아토피 피부염보다 근거가 강하므로 적응증을 정밀하게 정의한 후속 평가를 권장합니다.
- **비강·부비동 폴립 관련 예측 (중이 용종, 전두동 용종)**: 만성 부비동염 비용종 연구에서 간접적 근거만 있으며 해당 부위에 특이적인 자료는 없습니다.
- **성대 용종, 상피종(epulis), 섬유상피성 용종, 자궁 용종, 외이도 용종**: 모델 예측만 있고 지지 근거가 없습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Budesonide Inhalation Suspension (budesonide) prescribing information, Cipla USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c52c5382-1400-44b9-95be-a30e1cf706da) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 7건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 9건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

