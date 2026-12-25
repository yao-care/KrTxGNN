---
layout: default
title: Atracurium Besylate
parent: 모델 예측만 (L5)
nav_order: 102
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Atracurium Besylate: 예측 신규 적응증 자간전증 (Preeclampsia) (근거 수준 L5). 기존 적응증: 1.마취시 근이완 2.기관내 삽관시 근이완 유지 3.기계적 조절호흡 용이 4.수술시 근이완"
monitor_inn: "Atracurium besylate"
predicted_indications: ["preeclampsia", "cauda equina syndrome", "blepharospasm", "migraine disorder", "obsolete neurogenic bladder (disease)", "thrombotic disease", "migraine with brainstem aura", "severe pre-eclampsia", "mild pre-eclampsia", "irritable bowel syndrome"]
---

# Atracurium Besylate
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

## Atracurium besylate: 근이완(신경근 차단)에서 자간전증으로
{: .text-alpha }

## 한 문장 요약

Atracurium besylate는 비탈분극성 신경근 차단제로, 한국에서는 주사제로 허가되어 있습니다.
TxGNN 모델은 **자간전증(preeclampsia)**에 효과가 있을 수 있다고 예측하지만,
현재 이를 뒷받침하는 **임상시험은 0건**, **문헌도 0편**이어서 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1.마취시 근이완 2.기관내 삽관시 근이완 유지 3.기계적 조절호흡 용이 4.수술시 근이완 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200703106/EE)) |
| 예측 신규 적응증 | 자간전증 (Preeclampsia) |
| TxGNN 예측 점수 | 0.9997 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 3건 / 전체 4건) |
| 허가증 수 | 4건 (유효 3건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Atracurium Besylate 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “아트라쿠리움 베실산염은 비탈분극성 골격근 이완제이다. 비탈분극성 제제는 운동종판의 콜린성 수용체 부위에 경쟁적으로 결합하여 신경전달물질인 아세틸콜린의 작용을 길항한다.” 영어 원문: "Atracurium besylate is a nondepolarizing skeletal muscle relaxant. Nondepolarizing agents antagonize the neurotransmitter action of acetylcholine by binding competitively with cholinergic receptor sites on the motor end-plate." ([DailyMed: atracurium besylate prescribing information, Meitheal Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=efe90ee2-fe9e-421f-9e54-2961085d3b12), 버전 2024-12-04; 확인일 2026-11-19). 알려진 정보에 따르면 Atracurium은 신경근접합부의 니코틴성 아세틸콜린 수용체를 길항하는 비탈분극성 신경근 차단제이며, 호프만 소거(Hofmann elimination)로 분해됩니다.

자간전증의 병태생리는 태반 기능 이상, 혈관내피 손상, 고혈압이 핵심이며, 신경근 차단과의 직접적인 기전적 연관성은 확립되어 있지 않습니다. 자간전증의 경련 예방에는 Atracurium이 아닌 황산마그네슘이 사용됩니다. 임신부에서 Atracurium은 마취 상황에 한정되어 사용됩니다.

따라서 이번 예측은 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성을 반영한 것일 수 있으며, 생물학적 근거로 뒷받침되지는 않습니다. 같은 질환군의 하위 유형(중증 자간전증, 경증 자간전증)도 높은 점수를 받았으나 독립적인 근거로 볼 수 없습니다.

<!-- review:begin kr-lt-20261225-atracurium_besylate-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Atracurium Besylate을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02601508](https://clinicaltrials.gov/study/NCT02601508) | Compare of Surgical Condition and Complications With Moderate and Deep NM Block | N/A | Unknown | 80 | Chonnam University Hwasun Hospital | 2015-11 – 2017-08 |
| [NCT02109133](https://clinicaltrials.gov/study/NCT02109133) | The Impacts of Surgical Visibility Through Deep Neuromuscular Blockade on Intraocular Pressure in Patients Undergoing Robot-Assisted Laparoscopic Radi… | N/A | Completed | 67 | Department of Anesthesiology and Pain Medicine, Yonsei University College of Medicine | 2014-05 – 2014-12 |
| [NCT01147146](https://clinicaltrials.gov/study/NCT01147146) | The Effects of Anesthetic Method on Cerebral Oxygen Saturation in Geriatric Patients Undergoing Transurethral Surgery | N/A | Completed | 64 | Severance Hospital, Yonsei University College of Medicine | 2010-06 – 2010-12 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 3건이 확인되었고 그중 3건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-atracurium_besylate-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200703106 | 트라리움주(베실산아트라쿠륨)(수출용)[수출명: Newtrium Inj.] | 무색~미황색의 투명한 액이 들어있는 갈색 앰플 | 대한뉴팜(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200703106/EE) | 유효 |
| 201802514 | 비씨아트라쿠륨베실산염주사25밀리그램/2.5밀리리터(수출용) | 무색-미황색의 투명한 액체가 든 갈색 앰플 | (주)비씨월드제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201802514/EE) | 유효 |
| 200103035 | 아크리움주사(아트라쿠륨베실산염) | 내수용: 무색-미황색의 투명한 액체가 든 갈색 앰플 수출용: 무색-미황색… | 명문제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200103035/EE) | 유효 |

위 표는 허가 4건 중 3건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-atracurium_besylate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Atracurium Besylate의 자료에는 허가 4건이 있고, 그중 3건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M222872]아트라쿠륨베실산염 | 2 |
| 주성분 (MFDS 원문) | [M200668]베실산아트라쿠륨 | 1 |
| 업체 | 대한뉴팜(주) | 1 |
| 업체 | (주)비씨월드제약 | 1 |
| 업체 | 명문제약(주) | 1 |
| 제형 구성 | 단일제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 3건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-atracurium_besylate-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
자간전증 예측은 TxGNN 점수(0.9997)만 높을 뿐, 임상시험과 문헌이 전혀 없고(L5) 기전적 연관성도 확립되어 있지 않습니다. 자간전증의 표준 경련 예방 약물은 황산마그네슘이며, Atracurium은 치료 목적이 아닌 제왕절개 마취 시의 보조 용도로만 쓰입니다.

**진행하려면 필요한 것:**
- 허가 문서에서 허가 적응증 및 경고·금기 정보 확보 (안전성 검토의 선행 조건)
- 상세한 약물 작용 기전(MOA) 데이터 보강
- 자간전증 병태생리와의 기전적 연관성을 뒷받침하는 전임상 또는 문헌 근거
- 기존 적응증과의 유사성 및 투여 경로 적합성 평가

참고로, 같은 약물의 다른 예측 질환(뇌척수신경근 증후군인 마미증후군, 안검경련, 편두통, 과민성 대장 증후군 등)도 모두 근거 수준 L5로 임상시험·문헌이 없습니다. 특히 안검경련과 편두통은 TxGNN 모델(딥러닝)이 보툴리눔 독소 관련 질환 사이에서 학습한 유사성이 점수를 높였을 가능성이 있으나, 이는 생물학적 근거가 아니며 Atracurium은 작용 부위와 지속 시간이 달라 실현 가능성이 낮습니다. 혈전성 질환은 기전적 연관성이 확인되지 않았고, "obsolete neurogenic bladder"는 폐기된 온톨로지 용어여서 현행 용어로 재매핑이 필요합니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: atracurium besylate prescribing information, Meitheal Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=efe90ee2-fe9e-421f-9e54-2961085d3b12) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 3건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 3건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

