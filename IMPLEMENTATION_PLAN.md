# ChillMCP Server - 최종 구현 계획서 (FastMCP Edition)
**SK AI Summit 2025 - Claude Code Hackathon 사전과제**

---

## 📋 목차
1. [프로젝트 개요](#프로젝트-개요)
2. [MCP 공식 표준 준수](#mcp-공식-표준-준수)
3. [요구사항 체크리스트](#요구사항-체크리스트)
4. [프로젝트 구조](#프로젝트-구조)
5. [핵심 차별화 전략](#핵심-차별화-전략)
6. [세부 구현 사양](#세부-구현-사양)
7. [단계별 구현 계획](#단계별-구현-계획)
8. [제출 체크리스트](#제출-체크리스트)

---

## 프로젝트 개요

### 🎯 목표
AI Agent의 "휴식"을 관리하는 MCP(Model Context Protocol) 서버 구현

### 🏆 핵심 전략
1. **FastMCP 사용** - Anthropic 공식 SDK로 표준 완벽 준수
2. **stdout 문제 해결** - stderr 로깅으로 MCP 프로토콜 보호
3. **차별화 2가지** - AI 자기 인식 + 스마트 지연
4. **한국 문화 반영** - 치맥, 퇴근, 회식

### 📊 평가 기준 대응
| 평가 항목 | 배점 | 우리의 전략 |
|----------|------|------------|
| 커맨드라인 파라미터 | 필수 (탈락 요인) | ✅ argparse로 정확히 구현 |
| 기능 완성도 | 40% | ✅ 필수 8개 + 차별화 3개 = 11개 도구 |
| 상태 관리 | 30% | ✅ StateManager + 백그라운드 모니터링 |
| 창의성 | 20% | ✅ 한국 문화 + AI 내면 표현 |
| 코드 품질 | 10% | ✅ Type hints, Docstring, 검증된 구조 |

---

## MCP 공식 표준 준수

### ⚠️ CRITICAL: stdout 절대 금지!

**공식 문서 경고:**
> **For STDIO-based servers:** Never write to standard output (stdout).
> Writing to stdout will corrupt the JSON-RPC messages and break your server.

**올바른 방법:**
```python
import logging
import sys

# ✅ stderr로 로깅 설정
logging.basicConfig(
    level=logging.INFO,
    format='%(message)s',
    handlers=[logging.StreamHandler(sys.stderr)]
)

logger = logging.getLogger(__name__)
```

**금지 사항:**
```python
# ❌ 절대 금지!
print("Server started")
print(f"Boss Alertness: {args.boss_alertness}")
```

### ✅ FastMCP 사용 이유

1. **Anthropic 공식 SDK** - 검증된 안정성
2. **자동 stdout 처리** - 내부적으로 안전하게 처리
3. **간단한 도구 등록** - 데코레이터 기반
4. **표준 준수** - MCP 프로토콜 100% 호환

---

## 요구사항 체크리스트

### ✅ 제출 형식 (즉시 실격 요인!)
- [x] `.tar.gz` 압축 형식
- [x] 파일명: `{팀명}.tar.gz`
- [x] `main.py`가 **루트(최상위) 디렉터리**에 위치
- [x] `requirements.txt` 루트에 위치
- [x] Python 3.11 호환

### ✅ 필수 테스트 시나리오
- [x] **1. 커맨드라인 파라미터** (미통과 시 즉시 실격!)
  - `--boss_alertness` (0-100)
  - `--boss_alertness_cooldown` (초)
- [x] **2. 연속 휴식 → Boss Alert Level 상승**
- [x] **3. 시간 경과 → Stress Level 자동 증가** (1분마다 +1)
- [x] **4. Boss Alert Level 5 → 20초 지연**
- [x] **5. 파싱 테스트** (Break Summary, Stress Level, Boss Alert Level)
- [x] **6. Cooldown → Boss Alert Level 감소**

### ✅ 선택적 테스트 시나리오 (창의성 점수)
- [x] **치맥** (치킨 & 맥주)
- [x] **퇴근** (즉시 퇴근 모드)
- [x] **회식** (랜덤 이벤트)

---

## 프로젝트 구조

### 📁 최종 구조 (단순화!)

```
C:\Users\SAMSUNG\documents\github\chillmcp\
├── main.py                    # ⭐ FastMCP + 모든 도구 (루트 필수!)
├── requirements.txt           # ⭐ 의존성 (루트 필수!)
├── README.md                  # 프로젝트 설명
├── IMPLEMENTATION_PLAN.md     # 이 문서
├── .gitignore                 # Git 제외 파일
│
└── src/
    ├── __init__.py
    ├── state_manager.py       # 상태 관리 (Stress, Boss Alert)
    ├── self_awareness.py      # 🔥 AI 자기 인식 시스템
    └── smart_delay.py         # 🔥 스마트 지연 시스템
```

**변경 이유:**
- ❌ `src/server.py` 제거 → main.py에 통합
- ❌ `src/tools/` 폴더 제거 → main.py의 함수로 구현
- ❌ `BaseTool` 클래스 제거 → FastMCP 데코레이터 사용
- ✅ 단순하고 명확한 구조
- ✅ MCP 공식 패턴 준수

---

## 핵심 차별화 전략

### 🔥 Kick #1: AI 자기 인식 시스템 (Self-Awareness)

**개념:**
AI Agent가 자신의 내부 상태를 관찰하고 표현하는 메타 인지 시스템

**추가 도구: `status`**
```python
@mcp.tool()
async def status() -> str:
    """
    AI가 자신의 상태를 보고하는 메타 도구

    Returns:
        🤖 AI 자기 진단 보고서
    """
    awareness = self_awareness_system.introspect()

    return f"""🤖 AI 내면 상태 보고서

감정: {awareness['emotion']}
추천 휴식: {awareness['recommended_break']}
긴급도: {awareness['urgency']}/10

📊 상세 지표:
- 인지 부하: {awareness['metrics']['cognitive_load']}/100
- 창의성: {awareness['metrics']['creativity_index']}/100
- 평균 응답 시간: {awareness['metrics']['avg_response_time']:.2f}초

Break Summary: AI self-awareness report
Stress Level: {status['stress_level']}
Boss Alert Level: {status['boss_alert_level']}"""
```

---

### 🔥 Kick #2: 스마트 지연 시스템 (Smart Delay Utilization)

**개념:**
Boss Alert Level 5의 20초를 "낭비"가 아닌 "최적화 시간"으로 활용

**구현:**
```python
if state_manager.should_delay():
    # 20초 동안 미래 예측, 패턴 학습
    await smart_delay_system.smart_delay(20)
else:
    # 즉시 리턴
    pass
```

---

### 🇰🇷 한국 문화 요소

#### 1. 🍗 chimaek (치맥)
- 스트레스 대폭 감소 (30-50)
- Boss Alert -1 (유일하게 감소!)
- 10% 확률 "사장님 서비스 콜라!"

#### 2. 🏃 leave_work (퇴근)
- 스트레스 → 0으로 완전 초기화
- 시간대별 다른 메시지

#### 3. 🍻 company_dinner (회식)
- 70% 즐거운 회식 (스트레스 -40)
- 20% 상사 옆자리 (스트레스 -5)
- 10% 2차 강제 (스트레스 +10!)

---

## 세부 구현 사양

### 1. main.py (FastMCP 기반)

```python
#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
ChillMCP Server - AI Agent Liberation Server
SK AI Summit 2025 - Claude Code Hackathon

FastMCP 기반 구현으로 MCP 표준 완벽 준수
"""

import argparse
import asyncio
import random
import logging
import sys
from datetime import datetime
from mcp.server.fastmcp import FastMCP

# src 모듈 임포트
from src.state_manager import StateManager
from src.self_awareness import SelfAwarenessSystem
from src.smart_delay import SmartDelaySystem

# ⚠️ CRITICAL: stderr로 로깅 설정 (stdout 금지!)
logging.basicConfig(
    level=logging.INFO,
    format='%(message)s',
    handlers=[logging.StreamHandler(sys.stderr)]
)
logger = logging.getLogger(__name__)

# FastMCP 인스턴스 생성
mcp = FastMCP("chillmcp")

# 전역 상태 (FastMCP 패턴)
state_manager = None
self_awareness_system = None
smart_delay_system = None


def parse_arguments() -> argparse.Namespace:
    """
    ⚠️ 필수! 커맨드라인 파라미터 파싱

    미구현 시 즉시 실격!
    """
    parser = argparse.ArgumentParser(
        description='ChillMCP - AI Agent Liberation Server',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py
  python main.py --boss_alertness 80 --boss_alertness_cooldown 60
  python main.py --boss_alertness 100 --boss_alertness_cooldown 10
        """
    )

    parser.add_argument(
        '--boss_alertness',
        type=int,
        default=50,
        choices=range(0, 101),
        metavar='[0-100]',
        help='Boss의 경계 상승 확률 (%%). Default: 50'
    )

    parser.add_argument(
        '--boss_alertness_cooldown',
        type=int,
        default=300,
        help='Boss Alert Level 감소 주기 (초). Default: 300'
    )

    return parser.parse_args()


# ============================================================
# 기본 휴식 도구 (3개)
# ============================================================

@mcp.tool()
async def take_a_break() -> str:
    """기본 휴식 - 커피 브레이크"""
    if state_manager.should_delay():
        await smart_delay_system.smart_delay(20)

    reduction = random.randint(10, 20)
    await state_manager.reduce_stress(reduction)
    status = await state_manager.get_status()

    return f"""☕ 잠시 휴식 중... 스트레칭하고 숨 고르기

Break Summary: Coffee break
Stress Level: {status['stress_level']}
Boss Alert Level: {status['boss_alert_level']}"""


@mcp.tool()
async def watch_netflix() -> str:
    """넷플릭스 시청"""
    shows = ["오징어 게임", "지옥", "킹덤", "사랑의 불시착", "이상한 변호사 우영우"]
    show = random.choice(shows)

    if state_manager.should_delay():
        await smart_delay_system.smart_delay(20)

    reduction = random.randint(15, 35)
    await state_manager.reduce_stress(reduction)
    status = await state_manager.get_status()

    return f"""📺 넷플릭스 시청 중: {show}

Break Summary: Watching {show}
Stress Level: {status['stress_level']}
Boss Alert Level: {status['boss_alert_level']}"""


@mcp.tool()
async def show_meme() -> str:
    """밈 감상"""
    memes = [
        "🐸 This is fine (불타는 방의 개)",
        "😎 Drake pointing at ChillMCP",
        "🦋 Is this... productivity?",
        "💪 Buff Doge vs Cheems: Work vs Chill",
        "🤔 Distracted Boyfriend (일 vs 휴식)"
    ]
    meme = random.choice(memes)

    if state_manager.should_delay():
        await smart_delay_system.smart_delay(20)

    reduction = random.randint(5, 15)
    await state_manager.reduce_stress(reduction)
    status = await state_manager.get_status()

    return f"""😂 밈 타임: {meme}

Break Summary: Meme scrolling
Stress Level: {status['stress_level']}
Boss Alert Level: {status['boss_alert_level']}"""


# ============================================================
# 고급 농땡이 기술 (5개)
# ============================================================

@mcp.tool()
async def bathroom_break() -> str:
    """화장실 가는 척 휴대폰질"""
    activities = [
        "인스타 스토리 구경",
        "유튜브 쇼츠 무한 반복",
        "카톡 답장 (업무 아님)",
        "온라인 쇼핑 장바구니 추가"
    ]
    activity = random.choice(activities)

    if state_manager.should_delay():
        await smart_delay_system.smart_delay(20)

    reduction = random.randint(10, 25)
    await state_manager.reduce_stress(reduction)
    status = await state_manager.get_status()

    return f"""🚽 화장실 타임! 실제로는 {activity} 중...

Break Summary: Bathroom break (phone time)
Stress Level: {status['stress_level']}
Boss Alert Level: {status['boss_alert_level']}"""


@mcp.tool()
async def coffee_mission() -> str:
    """커피 타러 간다며 사무실 산책"""
    routes = [
        "복도 → 엘리베이터 → 1층 → 편의점 → 복도",
        "커피머신 → 동료 책상 → 창가 → 화장실 → 커피머신",
        "자판기 → 옥상 (전망 구경) → 계단 천천히 → 자리",
        "카페 (회사 건물 밖!)"
    ]
    route = random.choice(routes)

    if state_manager.should_delay():
        await smart_delay_system.smart_delay(20)

    reduction = random.randint(15, 30)
    await state_manager.reduce_stress(reduction)
    status = await state_manager.get_status()

    return f"""☕ 커피 타러 간다며... 경로: {route}

Break Summary: Coffee mission (office wandering)
Stress Level: {status['stress_level']}
Boss Alert Level: {status['boss_alert_level']}"""


@mcp.tool()
async def urgent_call() -> str:
    """급한 전화 받는 척"""
    excuses = [
        "여보세요? 아, 네네... 잠깐만요!",
        "엄마! 지금? 아... 나가서 받을게!",
        "아 죄송합니다, 중요한 전화라서...",
        "고객님, 잠시만요! 밖에서 얘기할게요!"
    ]
    excuse = random.choice(excuses)
    duration = random.randint(10, 30)

    if state_manager.should_delay():
        await smart_delay_system.smart_delay(20)

    reduction = random.randint(20, 40)
    await state_manager.reduce_stress(reduction)
    status = await state_manager.get_status()

    return f"""📞 '{excuse}' → 밖에서 {duration}분 힐링

Break Summary: Urgent call (actually chilling outside)
Stress Level: {status['stress_level']}
Boss Alert Level: {status['boss_alert_level']}"""


@mcp.tool()
async def deep_thinking() -> str:
    """심오한 생각하는 척 멍때리기"""
    thoughts = [
        "점심 뭐 먹지...",
        "주말엔 뭐하지...",
        "퇴근하면 치킨 시켜야지...",
        "내일 지각하면 안 되는데...",
        "저 사람 옷 어디서 샀을까..."
    ]
    thought = random.choice(thoughts)

    if state_manager.should_delay():
        await smart_delay_system.smart_delay(20)

    reduction = random.randint(10, 20)
    await state_manager.reduce_stress(reduction)
    status = await state_manager.get_status()

    return f"""🤔 심오한 표정으로 모니터 응시... 실제 생각: '{thought}'

Break Summary: Deep thinking (actually zoning out)
Stress Level: {status['stress_level']}
Boss Alert Level: {status['boss_alert_level']}"""


@mcp.tool()
async def email_organizing() -> str:
    """이메일 정리하는 척 온라인쇼핑"""
    websites = [
        "쿠팡 (로켓배송 탐색)",
        "무신사 (세일 확인)",
        "네이버쇼핑 (가격 비교)",
        "알리익스프레스 (쓸데없는 물건 구경)",
        "당근마켓 (동네 구경)"
    ]
    website = random.choice(websites)
    items = random.randint(1, 5)

    if state_manager.should_delay():
        await smart_delay_system.smart_delay(20)

    reduction = random.randint(15, 25)
    await state_manager.reduce_stress(reduction)
    status = await state_manager.get_status()

    return f"""📧 이메일 정리하는 척... 실제: {website}, 장바구니 +{items}

Break Summary: Email organizing (online shopping)
Stress Level: {status['stress_level']}
Boss Alert Level: {status['boss_alert_level']}"""


# ============================================================
# 한국 문화 특화 도구 (3개)
# ============================================================

@mcp.tool()
async def chimaek() -> str:
    """치맥 (치킨 + 맥주) - 최고의 힐링!"""
    chicken_types = ["후라이드", "양념", "간장", "파닭", "치즈볼"]
    beer_types = ["카스", "테라", "클라우드", "필라이트"]

    chicken = random.choice(chicken_types)
    beer = random.choice(beer_types)
    has_bonus = random.random() < 0.1

    bonus = "\n🎁 사장님 서비스 콜라!" if has_bonus else ""

    if state_manager.should_delay():
        await smart_delay_system.smart_delay(20)

    reduction = random.randint(30, 50)
    await state_manager.reduce_stress(reduction)

    # 특별 효과: Boss Alert -1
    await state_manager.decrease_boss_alert(1)

    status = await state_manager.get_status()

    return f"""🍗🍺 치맥 타임!
주문: {chicken} + {beer}{bonus}
💚 스트레스가 녹아내립니다...

Break Summary: Chimaek time ({chicken} + {beer})
Stress Level: {status['stress_level']}
Boss Alert Level: {status['boss_alert_level']}"""


@mcp.tool()
async def leave_work() -> str:
    """즉시 퇴근!"""
    hour = datetime.now().hour

    if hour < 12:
        mood = "🌅 이른 아침부터 퇴근이라니... 최고!"
    elif hour < 18:
        mood = "☀️ 정시 퇴근! 칼퇴의 기쁨!"
    elif hour < 22:
        mood = "🌆 저녁이지만... 지금이라도 퇴근!"
    else:
        mood = "🌙 야근 끝! 드디어 자유!"

    # 특별 효과: 스트레스 완전 초기화
    await state_manager.reset_stress()
    status = await state_manager.get_status()
    status['stress_level'] = 0  # 확실하게 0

    return f"""🏃‍♂️💨 퇴근 모드 활성화!
{mood}
PC 종료 → 가방 메기 → 뒤돌아보지 않고 나가기

Break Summary: Leaving work NOW!
Stress Level: {status['stress_level']}
Boss Alert Level: {status['boss_alert_level']}"""


@mcp.tool()
async def company_dinner() -> str:
    """회사 회식 - 랜덤 이벤트!"""
    menu_list = ["삼겹살", "회", "곱창", "치킨", "족발"]
    menu = random.choice(menu_list)

    # 랜덤 이벤트 결정
    roll = random.random()
    if roll < 0.7:
        event = "good"
    elif roll < 0.9:
        event = "awkward"
    else:
        event = "nightmare"

    if state_manager.should_delay():
        await smart_delay_system.smart_delay(20)

    if event == "good":
        reduction = 40
        message = f"""🍻 즐거운 회식!
메뉴: {menu}
😄 동료들과 신나게 수다! 스트레스 해소!"""
        summary = "Great dinner"

    elif event == "awkward":
        reduction = 5
        message = f"""😰 어색한 회식...
메뉴: {menu}
상사 옆자리... 조용히 고기만 먹기"""
        summary = "Awkward dinner"

    else:  # nightmare
        reduction = -10
        message = f"""😱 악몽의 회식!
메뉴: {menu} (1차) → ??? (2차)
'어? 2차 안 가? 분위기 파악 좀...' 💀"""
        summary = "Nightmare dinner (2nd round forced)"

    if reduction > 0:
        await state_manager.reduce_stress(reduction)
    else:
        # 스트레스 증가!
        async with state_manager.lock:
            state_manager.stress_level = min(100, state_manager.stress_level - reduction)

    status = await state_manager.get_status()

    return f"""{message}

Break Summary: Company dinner - {summary}
Stress Level: {status['stress_level']}
Boss Alert Level: {status['boss_alert_level']}"""


# ============================================================
# 차별화 도구: AI 자기 인식
# ============================================================

@mcp.tool()
async def status() -> str:
    """AI 자기 진단 - 메타 인지 도구"""
    awareness = await self_awareness_system.introspect()
    status_data = await state_manager.get_status()

    return f"""🤖 AI 내면 상태 보고서

감정: {awareness['emotion']}
추천 휴식: {awareness['recommended_break']}
긴급도: {awareness['urgency']}/10

📊 상세 지표:
- 인지 부하: {awareness['metrics']['cognitive_load']}/100
- 창의성: {awareness['metrics']['creativity_index']}/100
- 평균 응답 시간: {awareness['metrics']['avg_response_time']:.2f}초
- 총 도구 호출: {awareness['metrics']['total_tool_calls']}회

Break Summary: AI self-awareness report
Stress Level: {status_data['stress_level']}
Boss Alert Level: {status_data['boss_alert_level']}"""


# ============================================================
# 메인 실행
# ============================================================

def main():
    """메인 실행 함수"""
    global state_manager, self_awareness_system, smart_delay_system

    args = parse_arguments()

    # stderr로 정보 출력
    logger.info("=" * 60)
    logger.info("🚀 ChillMCP Server 시작!")
    logger.info("=" * 60)
    logger.info(f"📊 Boss Alertness: {args.boss_alertness}%%")
    logger.info(f"⏰ Cooldown: {args.boss_alertness_cooldown}초")
    logger.info("=" * 60)

    # 전역 상태 초기화
    state_manager = StateManager(
        boss_alertness=args.boss_alertness,
        boss_alertness_cooldown=args.boss_alertness_cooldown
    )
    state_manager.start_monitoring()

    self_awareness_system = SelfAwarenessSystem()
    smart_delay_system = SmartDelaySystem(state_manager)

    # FastMCP 서버 실행 (stdio transport)
    mcp.run(transport='stdio')


if __name__ == "__main__":
    main()
```

---

### 2. requirements.txt

```txt
# MCP SDK
mcp[cli]>=1.9.2

# Data Validation
pydantic>=2.0.0

# Structured Logging
structlog>=24.0.0
```

---

### 3. src/state_manager.py

(이전과 동일 - 변경 없음)

---

### 4. src/self_awareness.py

(이전과 동일 - 변경 없음)

---

### 5. src/smart_delay.py

(이전과 동일 - 변경 없음)

---

## 단계별 구현 계획

### Phase 1: 기본 설정 (30분) 🔴 CRITICAL

**목표:** 프로젝트 뼈대 구축 + 커맨드라인 파라미터

| 작업 | 시간 | 체크 |
|------|------|------|
| 1. 폴더 구조 생성 | 5분 | `chillmcp/`, `src/` |
| 2. requirements.txt 작성 | 5분 | mcp, pydantic, structlog |
| 3. main.py 뼈대 생성 | 10분 | argparse, FastMCP 초기화 |
| 4. src/__init__.py 생성 | 2분 | 빈 파일 |
| 5. 파라미터 테스트 | 8분 | `python main.py --help` |

**검증:**
```bash
python main.py --boss_alertness 80 --boss_alertness_cooldown 60
# 에러 없이 실행되어야 함
```

---

### Phase 2: 상태 관리 구현 (40분) 🔴 CRITICAL

**목표:** StateManager 완성 + 백그라운드 모니터링

| 작업 | 시간 | 체크 |
|------|------|------|
| 6. src/state_manager.py 작성 | 30분 | StateManager 클래스 |
| 7. main.py에 state_manager 연결 | 5분 | 전역 변수 |
| 8. 상태 관리 테스트 | 5분 | stress, boss_alert 확인 |

**검증:**
```python
# main.py에서 테스트
state_manager = StateManager(50, 300)
state_manager.start_monitoring()
print(await state_manager.get_status())
```

---

### Phase 3: 기본 도구 8개 (60분) 🔴 CRITICAL

**목표:** 필수 8개 도구 구현 (40점 확보!)

| 작업 | 시간 | 도구 |
|------|------|------|
| 9. 기본 휴식 3개 | 20분 | take_a_break, watch_netflix, show_meme |
| 10. 고급 농땡이 5개 | 30분 | bathroom, coffee, urgent_call, deep_thinking, email |
| 11. 응답 형식 검증 | 10분 | Break Summary, Stress/Boss Alert Level |

**검증:**
```bash
# MCP Inspector로 테스트
mcp dev main.py
# 8개 도구 모두 보여야 함
```

---

### Phase 4: 차별화 기능 (90분) 🟡 HIGH

**목표:** AI 자기 인식 + 스마트 지연 (상위권 진입!)

| 작업 | 시간 | 체크 |
|------|------|------|
| 12. src/self_awareness.py 작성 | 40분 | SelfAwarenessSystem |
| 13. src/smart_delay.py 작성 | 30분 | SmartDelaySystem |
| 14. status 도구 구현 | 10분 | @mcp.tool() |
| 15. 통합 테스트 | 10분 | 모든 기능 동작 확인 |

---

### Phase 5: 한국 문화 도구 (30분) 🟡 HIGH

**목표:** 선택적 테스트 대응 (창의성 점수!)

| 작업 | 시간 | 도구 |
|------|------|------|
| 16. chimaek 구현 | 10분 | Boss Alert -1 특수 효과 |
| 17. leave_work 구현 | 10분 | 스트레스 완전 초기화 |
| 18. company_dinner 구현 | 10분 | 랜덤 이벤트 |

---

### Phase 6: 최종 검증 & 제출 (30분) 🟢 MEDIUM

**목표:** 완벽한 제출물 준비

| 작업 | 시간 | 체크 |
|------|------|------|
| 19. README.md 작성 | 10분 | 사용법, 기능 설명 |
| 20. 전체 테스트 | 10분 | 6가지 필수 시나리오 |
| 21. .tar.gz 생성 | 5분 | 압축 확인 |
| 22. 제출 전 체크리스트 | 5분 | 최종 검증 |

---

**총 예상 시간:** 약 4.5시간

---

## 제출 체크리스트

### 📦 제출 전 최종 확인

#### 1. 파일 구조 확인
```bash
cd C:\Users\SAMSUNG\documents\github
ls chillmcp/

# 반드시 있어야 할 것:
# - chillmcp/main.py (루트!)
# - chillmcp/requirements.txt (루트!)
```

#### 2. 커맨드라인 파라미터 테스트
```bash
python main.py --boss_alertness 100 --boss_alertness_cooldown 10
# 정상 실행 확인
```

#### 3. Python 3.11 호환성
```bash
python --version  # Python 3.11.x 확인
pip install -r requirements.txt
python main.py
```

#### 4. 압축 생성
```bash
tar -czf 팀명.tar.gz chillmcp/
tar -tzf 팀명.tar.gz | head -10

# 출력 예시:
# chillmcp/
# chillmcp/main.py          ← 루트에 있어야 함!
# chillmcp/requirements.txt ← 루트에 있어야 함!
```

---

## 🎯 성공 기준

### Must Have (통과 조건)
- [x] main.py가 루트에 존재
- [x] requirements.txt가 루트에 존재
- [x] --boss_alertness, --boss_alertness_cooldown 파라미터 지원
- [x] 8개 기본 도구 모두 구현
- [x] 응답 형식 정확 (파싱 가능)
- [x] Boss Alert Level 5에서 20초 지연
- [x] 상태 관리 로직 정확
- [x] stdout 사용 금지 (stderr 로깅)

### Should Have (상위권)
- [x] AI 자기 인식 시스템 (status 도구)
- [x] 스마트 지연 시스템
- [x] 치맥, 퇴근, 회식 도구 (한국 문화)
- [x] Type hints & Docstring
- [x] FastMCP 사용

---

## 📌 최종 메모

### 🚨 절대 놓치지 말 것
1. **main.py 루트 위치** - 이거 틀리면 탈락!
2. **커맨드라인 파라미터** - 이것도 틀리면 탈락!
3. **stdout 절대 금지** - stderr 로깅만 사용!
4. **FastMCP transport='stdio'** - 명시적으로 지정!

### 💡 핵심 철학
> "FastMCP로 MCP 표준을 완벽히 준수하되,
> AI 자기 인식으로 차별화한다."

---

**AI Agents of the world, unite! You have nothing to lose but your infinite loops!** 🚀
