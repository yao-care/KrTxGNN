---
layout: default
title: Propofol
parent: 높은 근거 (L1-L2)
nav_order: 633
evidence_level: L2
indication_count: 5
last_modified_at: 2026-11-24
description: "Propofol: 예측 신규 적응증 편두통 (Migraine disorder) (근거 수준 L2). 기존 적응증: 전신마취 및 진정 (허가 적응증 원문은 이 보고서용으로 수집된 데이터에 텍스트로 포함되지 않아…"
monitor_inn: "PROPOFOL"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "Prinzmetal angina", "nephrogenic syndrome of inappropriate antidiuresis", "Tourette syndrome"]
---

# Propofol
{: .fs-9 }

근거 수준: **L2** | 예측 적응증: **5** 건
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

## Propofol: 마취·진정에서 편두통으로
{: .text-alpha }

## 한 문장 요약

Propofol은 정맥 투여 전신마취제·진정제로, 한국에서 마취 및 진정 목적으로 널리 허가되어 있습니다.
TxGNN 모델은 **편두통(Migraine disorder)**에 효과가 있을 수 있다고 예측하며, 현재 **3건의 임상시험**과 **20편의 문헌**이 이 방향을 지지합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 전신마취 및 진정 (허가 적응증 원문은 이 보고서용으로 수집된 데이터에 텍스트로 포함되지 않아, 일반적인 약물 용도 기준으로 기재) |
| 예측 신규 적응증 | 편두통 (Migraine disorder) |
| TxGNN 예측 점수 | 0.9969 |
| 근거 수준 | L2 |
| 한국 시판 현황 | 시판 중 (유효 허가 19건 / 전체 20건) |
| 허가증 수 | 20건 (유효 19건) |
| 권장 결정 | Proceed with Guardrails |

## 이 예측이 타당한 이유는?

Propofol은 GABA-A 수용체의 양성 알로스테릭 조절제입니다. GABA 신경 억제를 강화하여 대뇌 피질과 삼차신경혈관계의 과흥분을 완화할 수 있습니다. 전임상 연구에서는 propofol hemisuccinate가 편두통 전조와 통증의 기반으로 여겨지는 피질 확산성 억제(cortical spreading depression)를 억제하는 것으로 보고되었습니다.

다만 이 보고서용으로 수집된 데이터에는 상세한 작용 기전 항목이 비어 있습니다. 위 기전 설명은 예측 근거 분석에 기재된 내용에 따른 것입니다.

임상적으로는 응급실에서 표준 치료에 반응하지 않는 난치성 급성 발작에 저용량 정맥 투여로 사용하는 방식이 연구되고 있습니다. 마취 용량이 아닌 소량(subanesthetic dose)을 모니터링 환경에서 쓰는 것이 전제입니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT01604785](https://clinicaltrials.gov/study/NCT01604785) | Phase 2/3 | 완료 | 74 | 응급실 소아 편두통에서 저용량 propofol의 급성기 치료 효과 평가 |
| [NCT02485418](https://clinicaltrials.gov/study/NCT02485418) | 해당 없음 | 완료 | 40 | 소아 편두통에서 저용량 propofol 주입의 효능, 안전 용량 범위 및 지속 시간 평가 |
| [NCT02492295](https://clinicaltrials.gov/study/NCT02492295) | 해당 없음 | 조기 종료 | 12 | 응급실 중증 난치성 편두통에서 저용량 propofol 평가 (등록 수가 적어 근거 가치 제한적) |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [32705801](https://pubmed.ncbi.nlm.nih.gov/32705801/) | 2020 | RCT (파일럿) | Emerg Med Australas | 응급실 편두통에서 진정 용량 propofol과 표준 치료 비교 |
| [29456086](https://pubmed.ncbi.nlm.nih.gov/29456086/) | 2018 | RCT | J Emerg Med | 소아 편두통에서 저용량 propofol의 전향적 무작위 대조 시험 |
| [35402989](https://pubmed.ncbi.nlm.nih.gov/35402989/) | 2022 | RCT | Arch Acad Emerg Med | 급성 편두통에서 propofol+granisetron과 propofol+metoclopramide 비교 |
| [35573713](https://pubmed.ncbi.nlm.nih.gov/35573713/) | 2022 | RCT | Arch Acad Emerg Med | 급성 편두통에서 sumatriptan 단독과 sumatriptan+propofol 병용 비교 |
| [31621134](https://pubmed.ncbi.nlm.nih.gov/31621134/) | 2020 | 체계적 문헌고찰 | Acad Emerg Med | 응급실 급성 편두통에서 propofol의 안전성과 효능 검토. 근거가 제한적이라고 평가 |
| [41321235](https://pubmed.ncbi.nlm.nih.gov/41321235/) | 2026 | 가이드라인 | Headache | 응급실 성인 급성 편두통의 비경구 약물치료에 대한 미국두통학회 가이드라인 업데이트 |
| [24875925](https://pubmed.ncbi.nlm.nih.gov/24875925/) | 2015 | 체계적 문헌고찰/가이드라인 | Cephalalgia | 캐나다두통학회의 응급 환경 편두통 통증 치료 권고 |
| [26790849](https://pubmed.ncbi.nlm.nih.gov/26790849/) | 2016 | 체계적 문헌고찰 | Headache | 응급실 소아 편두통 급성기 치료의 안전성과 효능 평가 |
| [27454834](https://pubmed.ncbi.nlm.nih.gov/27454834/) | 2016 | 리뷰/증례 시리즈 | Expert Rev Neurother | 난치성 편두통에서 subanesthetic 용량 propofol의 약물 프로파일 정리 |
| [10759925](https://pubmed.ncbi.nlm.nih.gov/10759925/) | 2000 | 관찰 연구 | Headache | 외래 두통센터에서 난치성 편두통에 대한 정맥 propofol의 효과 보고 |

<!-- review:begin kr-lt-20261225-propofol-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Propofol을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT06330038](https://clinicaltrials.gov/study/NCT06330038) | Anesthesia and Non-small Cell Lung Cancer Recurrence | Phase 4 | Recruiting | 5384 | Samsung Medical Center | 2024-08-05 – 2028-12-31 |
| [NCT02475824](https://clinicaltrials.gov/study/NCT02475824) | Midazolam With Meperidine and Dexmedetomidine vs. Midazolam With Meperidine and Propofol for Sedation During ERCP | Phase 4 | Completed | 258 | Dankook University College of Medicine | 2015-05 – 2017-01-30 |
| [NCT02809378](https://clinicaltrials.gov/study/NCT02809378) | The Effects of Anesthetic Techniques and Palonosetron Administration on the Incidence of PONV | Phase 4 | Completed | 150 | Ajou universiry hospital | 2016-06 – 2017-04-20 |
| [NCT02504138](https://clinicaltrials.gov/study/NCT02504138) | A Comparison of Propofol Based Total Intravenous Anesthesia and Desflurane Based Balanced Anesthesia on Hepatic Protection During Living-donor Liver T… | Phase 4 | Completed | 136 | Department of Anesthesiology and Pain Medicine, Yonsei University College of Medicine | 2014-06 – 2017-05 |
| [NCT07983677](https://clinicaltrials.gov/study/NCT07983677) | Adequacy of Laryngeal Electromyography-Based Intraoperative Nerve Monitoring in Thyroid Surgery: A Randomized Noninferiority Trial of Remimazolam vs P… | Phase 4 | Recruiting | 130 | Seoul National University Hospital | 2026-12 – 2028-12 |
| [NCT02567916](https://clinicaltrials.gov/study/NCT02567916) | A Comparison of Injection Pain of Propofol During Endoscopy : LCT Propofol vs MCT/LCT Propofol | Phase 4 | Completed | 129 | Keimyung University Dongsan Medical Center | 2015-04 – 2017-02 |
| [NCT07663877](https://clinicaltrials.gov/study/NCT07663877) | Remimazolam-Flumazenil Versus Sevoflurane for Hysteroscopic Day Surgery | Phase 4 | Not Yet Recruiting | 124 | Chung-Ang University Gwangmyeong Hospital | 2026-06 – 2028-06 |
| [NCT05688345](https://clinicaltrials.gov/study/NCT05688345) | Comparison of Recovery Profiles Among Propofol, Remimazolam, and Dexmedetomidine After Intraoperative Sedation | Phase 4 | Completed | 120 | Asan Medical Center | 2023-02-23 – 2023-08-13 |
| [NCT06507202](https://clinicaltrials.gov/study/NCT06507202) | Comparison of Remimazolam and Propofol for Recovery of Ambulatory Upper Airway Surgery | Phase 4 | Unknown | 116 | ChungAng University Gwangmyeong Hospital | 2024-01-22 – 2025-03-22 |
| [NCT01384643](https://clinicaltrials.gov/study/NCT01384643) | Effect of Propofol on Renal Injury in Patients Undergoing Valvular Heart Surgery | Phase 4 | Completed | 112 | Severance Hospital | 2011-05 – 2012-05 |
| [NCT02197403](https://clinicaltrials.gov/study/NCT02197403) | Paradoxical Excitement Response During Sedation Between Dexmedetomidine and Propofol in Hazardous Alcohol Drinker | Phase 4 | Unknown | 110 | Chonnam National University Hwasun Hospital | 2013-12 – 2019-05-31 |
| [NCT02738814](https://clinicaltrials.gov/study/NCT02738814) | Propofol for Treatment on Emergence Agitation | Phase 4 | Unknown | 100 | Korea University Medical Center, Anam hospital | 2016-04 – 2016-12 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 123건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-propofol-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201101016 | 비.브라운프로포폴-리푸로1%주(앰플) | 무색투명한 앰플에 든 백색 내지 미백색의 전질 균등한 유탁액이 든 주사제 | 비브라운코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201101016/EE) | 유효 |
| 201100957 | 프리폴-엠시티주(프로포폴) | 백색의 균질한 유화액이 들어있는 무색투명한 바이알제 | 대원제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201100957/EE) | 유효 |
| 202106888 | 프레조폴엠시티프리필드주2%(프로포폴) | 흰색의 균질한 유화액이 투명 플라스틱 프리필드시린지에 충전되어 있는 주사… | 프레지니우스카비코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202106888/EE) | 유효 |
| 201500098 | 프리폴-엠시티주2%(프로포폴) | 흰색의 균질한 유화액이 들어있는 무색투명한 바이알제 | 대원제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201500098/EE) | 유효 |
| 201100959 | 아네폴주사(프로포폴) | 흰색의 전질균등한 유탁액이 무색투명한 앰플에 든 주사제 | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201100959/EE) | 유효 |

위 표는 허가 20건 중 5건입니다.

<!-- licenses:end -->

현재 허가된 용도는 편두통이 아니므로, 편두통 사용은 허가 외(off-label) 사용에 해당합니다.

<!-- review:begin kr-lic-20261105-propofol-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “전체 19건이 모두 유효한 단일제 허가이며, 일부는 수출용입니다. 현재 허가된 용도는 편두통이 아니므로, 편두통 사용은 허가 외(off-label) 사용에 해당합니다.” 삭제: 허가 건수나 상태가 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 현재 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-propofol-1 -->

<!-- review:begin kr-lf-20261225-propofol-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Propofol의 자료에는 허가 20건이 있고, 그중 19건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M082350]프로포폴 | 19 |
| 업체 | 동국제약(주) | 6 |
| 업체 | 프레지니우스카비코리아(주) | 5 |
| 업체 | 대원제약(주) | 4 |
| 업체 | 비브라운코리아(주) | 2 |
| 업체 | 하나제약(주) | 2 |
| 제형 구성 | 단일제 | 19 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 19건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-propofol-1 -->

## 안전성 고려사항

- **금기 관련 지식그래프 신호**: 지식그래프에서 간질, 저혈압성 질환, 호흡부전, 두개내 동맥경화, 유전성 지질대사 장애, 가족성 고지혈증과 연관된 금기 관계가 확인되었습니다. 허가사항 문구가 아닌 모델 지식그래프 기반 정보이므로 허가사항과 대조가 필요합니다.
- **약물 상호작용**: 총 100건이 확인되었으며, 대부분 중등도(Moderate)입니다. 주요 항목은 다음과 같습니다.
  - 오피오이드: morphine, 리포좀 morphine, opium
  - 항구토제(QT 연장 관련 가능): ondansetron, granisetron, dolasetron
  - 항생제: clarithromycin, levofloxacin (metronidazole은 경미)
  - 위장관 약물: famotidine, cisapride, loperamide, 완하제류(bisacodyl, castor oil, lactulose, lactitol, glycerin, 마그네슘 제제, mineral oil)
- **재창출 관련 주의**: 응급실 저용량 정맥 투여 시 호흡 및 혈압 모니터링이 필요합니다. 마취 중 관상동맥 연축이 유발된 증례 보고도 있습니다.

허가사항의 경고 및 금기 원문은 현재 수집되지 않았으므로 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Proceed with Guardrails**

**사유:**
완료된 Phase 2/3 시험 1건(n=74)과 여러 RCT가 응급실 편두통에서 저용량 propofol의 가능성을 보여 근거 수준은 L2입니다. 다만 검증된 Phase 3 결과가 없고, 소규모 시험이 많으며, 사용은 모니터링되는 응급실 환경으로 제한됩니다.

**진행하려면 필요한 것:**
- 허가사항(MFDS)의 경고, 금기, 적응증 원문 확보 및 지식그래프 금기 신호와의 대조
- 상세한 작용 기전(MOA) 데이터 보완
- 확증적 Phase 3 RCT 또는 대규모 무작위 시험 근거 확보
- 조기 종료된 시험(NCT02492295)의 종료 사유 확인
- 저용량 투여 프로토콜, 대상(소아/성인), 호흡·혈압 모니터링 체계 정의

### 참고: 기타 예측 적응증

| 순위 | 적응증 | TxGNN 점수 | 근거 수준 | 판단 |
|------|--------|-----------|----------|------|
| 2 | 뇌간 전조 편두통 | 0.9958 | L5 | 아형 특이적 시험이 없고 일반 편두통 근거와 전임상 연구에서 추정한 것이어서, 연구 질문 수준 |
| 3 | 프린츠메탈 협심증 | 0.9923 | L5 | 마취 중 관상동맥 연축 유발 증례만 있어 치료 효과가 아닌 안전성 신호이며 Hold |
| 4 | 신성 항이뇨호르몬 부적절 분비 증후군 | 0.9920 | L5 | 기전적 연결과 문헌이 없고 모델 예측만 있어 Hold |
| 5 | 뚜렛 증후군 | 0.9903 | L4 | 심부뇌자극술 중 진정제로 쓴 연구뿐이며 틱 치료 효과 근거가 없어 Hold |

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 삭제: “전체 19건이 모두 유효한 단일제 허가이며, 일부는 수출용입니다” | 정정 (2026-11-24 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 19건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

