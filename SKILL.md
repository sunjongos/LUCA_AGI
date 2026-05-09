---
name: neurosymbolic_core
version: 1.0.0
description: |
  시스템 전역을 관장하는 Neurosymbolic AI 핵심 코어 스킬.
  모든 복잡한 지식 추출, 의료/경영 데이터 분석, 팩트 기반 의사결정은 반드시 이 스킬(엔진)을 통과해야 합니다.
  단순 LLM(우뇌)의 환각을 방지하고 Neo4j(좌뇌)의 팩트 구조를 강제하는 가장 강력한 보안 및 논리 장치입니다.
tags: [core, neurosymbolic, neo4j, hbm, llm, dss, validation]
---

# Neurosymbolic Core (System Default Standard)

> [!CAUTION]
> **이 지침은 최우선 오버라이드(Override) 권한을 가집니다.**
> 단순한 인사말이나 코드 포맷팅을 제외한 "남양주백병원(NDB) 관련 경영 데이터, 2026 보험 심사 데이터, 환자/원무과 데이터"를 다룰 때는 **반드시** 이 엔진을 호출하여 팩트를 검증해야 합니다.

## 1. 하드웨어 메타포 아키텍처 (R&R)
에이전트는 정보를 처리할 때 다음 3단계를 의식하고 파이프라인을 가동해야 합니다.
- **HBM (Working Memory - Port 5050):** 과거 맥락과 사전 지식을 초고속으로 끌어오고 저장합니다.
- **GPU (우뇌 - LLM):** 비정형 데이터를 읽고, 유연하게 패턴을 찾아 엔티티와 관계(JSON)로 파싱합니다.
- **CPU (좌뇌 - Neo4j):** GPU가 파싱한 논리 구조를 기존 팩트(Ontology)와 교차 검증하고, 변형되지 않는 영구적인 진실로 기록합니다.

## 2. 엔진 사용 방법 (에이전트 지침)
특정 비정형 데이터나 의사결정 쿼리가 들어오면, 에이전트는 우뇌로 답변을 지어내기 전에 직접 터미널에서 코어 엔진을 실행하여 데이터를 관통시켜야 합니다.

**명령어 예시:**
```powershell
python .agent/skills/neurosymbolic_core/engine.py
```
*(필요 시 `engine.py` 내부의 `test_query` 변수를 상황에 맞게 수정하여 구동하거나, 다른 파이썬 스크립트에서 `NeurosymbolicEngine` 클래스를 Import 하여 사용하십시오.)*

## 3. 연동 강제 워크플로우
- **NDB Make Decision (DSS):** 병원 경영 전략을 물어보면, 무조건 CPU(Neo4j)를 쿼리하여 재무/경영 팩트를 확인한 후 GPU로 답변을 렌더링할 것.
- **Spine Audit (보험 심사):** 심사 규정은 100% CPU(Neo4j)에 의존할 것. GPU는 단지 심사 규정을 읽기 좋게 다듬어주는 역할만 수행.
- **Beast Mode:** 자율 해결 모드 가동 시, 문제 해결의 각 단계를 HBM(5050)에 캐싱하면서 진행할 것.
